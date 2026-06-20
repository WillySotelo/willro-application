import tkinter as tk
from PIL import Image, ImageTk
from src.services.auth_service import AuthService

class MenuWindow:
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

        tk.Label(self.window, text="Menu", font=("Inter", 24, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=10)

        self.username_label = tk.Label(self.window, text="", font=("Inter", 12, "bold", "italic"), bg="#EBEBEB", fg="#000000")
        self.username_label.pack(pady=10)
        self._load_username()

        tk.Label(self.window, text="¿En qué puedo ayudarte?", font=("Inter", 12, "bold", "italic"), bg="#EBEBEB", fg="#000000").pack(pady=10)

        tk.Button(self.window, text="Detección de contenido malicioso", font=("Inter", 12, "bold", "italic"),
                  bg="#15D1C5", fg="#000000", bd=0.25, activebackground="#00cccc",
                  width=27, height=2, command=self._go_to_detection).pack(pady=5)

        tk.Label(self.window, text="", bg="#ECECEC").pack()

        tk.Button(self.window, text="Historial de detecciones", font=("Inter", 12, "bold", "italic"),
                  bg="#15D1C5", fg="#000000", bd=0.25, activebackground="#00cccc",
                  width=27, height=2, command=self._go_to_history).pack(pady=5)

        # Settings icon
        img = Image.open('img/settings.png').resize((50, 50))
        icon = ImageTk.PhotoImage(img)
        btn_settings = tk.Button(self.window, image=icon, command=self._go_to_settings)
        btn_settings.image = icon
        btn_settings.pack(pady=20)

        tk.Button(self.window, text="Cerrar Sesión", font=("Inter", 12, "bold", "italic"),
                  bg="#1B8A91", fg="#000000", bd=0.25, activebackground="#00cccc",
                  width=27, height=2, command=self._logout).pack(pady=5)

    def _create_header(self):
        frame = tk.Frame(self.window, bg="#1B8A91", height=60)
        frame.pack(fill="x")
        tk.Label(frame, text="", font=("Inter", 24, "bold"), bg="#1B8A91", fg="#FFFFFF").pack(side="left", padx=55)
        tk.Label(frame, text="Will", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#26B1A1").pack(side="left", padx=0, pady=5)
        tk.Label(frame, text="Ro", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#E3E3E3").pack(side="left", padx=0, pady=5)

    def _load_username(self):
        user_id = self.controller.get_current_user()
        user = AuthService.get_user_by_id(user_id)
        if user:
            self.username_label.config(text=f"Hola de nuevo, {user.username}")

    def _go_to_detection(self):
        self.window.destroy()
        self.controller.show_detection()

    def _go_to_history(self):
        self.window.destroy()
        self.controller.show_history()

    def _go_to_settings(self):
        self.window.destroy()
        self.controller.show_settings()

    def _logout(self):
        self.window.destroy()
        self.controller.logout()