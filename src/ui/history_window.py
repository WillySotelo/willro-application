import tkinter as tk
from tkinter import ttk
import subprocess
import threading
import winreg
from src.database.detection_repository import DetectionRepository

class HistoryWindow:
    def __init__(self, parent, controller):
        self.parent = parent
        self.controller = controller
        self.window = tk.Toplevel(parent)
        self.window.title("WillRo App")
        self.window.geometry("340x620")
        self.window.resizable(False, False)
        self.window.configure(bg="#ECECEC")
        self.window.protocol("WM_DELETE_WINDOW", self.controller.quit_app)

        self._create_header()

        tk.Label(self.window, text="Historial de detecciones", font=("Inter", 20, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=10)

        tk.Button(self.window, text="Regresar", font=("Inter", 12, "bold", "italic"),
                  bg="#1B8A91", fg="#000000", bd=0.25, activebackground="#00cccc",
                  width=27, height=2, command=self._go_back).pack(pady=5)

        # Treeview
        columns = ("Fecha", "Hora", "Amenaza", "UrlResult", "Recomendacion_1", "Recomendacion_2", "Recomendacion_3")
        frame = tk.Frame(self.window)
        frame.pack(fill=tk.BOTH, expand=True)

        self.tree = ttk.Treeview(frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
        self.tree.column("Fecha", width=85, stretch=tk.NO)
        self.tree.column("Hora", width=75, stretch=tk.NO)
        self.tree.column("Amenaza", width=90, stretch=tk.NO)
        self.tree.column("UrlResult", width=140, stretch=tk.NO)
        self.tree.column("Recomendacion_1", width=140, stretch=tk.NO)
        self.tree.column("Recomendacion_2", width=140, stretch=tk.NO)
        self.tree.column("Recomendacion_3", width=140, stretch=tk.YES)

        scroll_h = ttk.Scrollbar(frame, orient="horizontal", command=self.tree.xview)
        scroll_h.pack(side=tk.TOP, fill=tk.X)
        self.tree.configure(xscrollcommand=scroll_h.set)
        self.tree.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        # Bind double-click to open URL (col 3)
        self.tree.bind("<Double-1>", self._open_url)

        # Load data
        self._load_data()

    def _create_header(self):
        frame = tk.Frame(self.window, bg="#1B8A91", height=60)
        frame.pack(fill="x")
        tk.Label(frame, text="", font=("Inter", 24, "bold"), bg="#1B8A91", fg="#FFFFFF").pack(side="left", padx=55)
        tk.Label(frame, text="Will", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#26B1A1").pack(side="left", padx=0, pady=5)
        tk.Label(frame, text="Ro", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#E3E3E3").pack(side="left", padx=0, pady=5)

    def _load_data(self):
        user_id = self.controller.get_current_user()
        rows = DetectionRepository.get_detections_by_user(user_id)
        for row in rows:
            self.tree.insert("", tk.END, values=row)

    def _open_url(self, event):
        item = self.tree.selection()
        if not item:
            return
        values = self.tree.item(item, "values")
        if len(values) > 3:
            url = values[3]  # UrlResult column
            if url.startswith("http"):
                threading.Thread(target=self._open_chrome, args=(url,)).start()

    def _open_chrome(self, url):
        chrome_path = self._get_chrome_path()
        if chrome_path:
            try:
                subprocess.run([chrome_path, url], check=True)
            except Exception as e:
                print("Error opening Chrome:", e)

    def _get_chrome_path(self):
        try:
            registry_path = r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe"
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, registry_path) as key:
                chrome_path, _ = winreg.QueryValueEx(key, None)
                return chrome_path
        except FileNotFoundError:
            return None

    def _go_back(self):
        self.window.destroy()
        self.controller.show_menu()