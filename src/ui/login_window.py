import tkinter as tk
from tkinter import messagebox
from src.services.auth_service import AuthService

class LoginWindow:
    def __init__(self, parent, controller):
        self.parent = parent
        self.controller = controller  # main App instance
        self.window = tk.Toplevel(parent)
        self.window.title("WillRo App")
        self.window.geometry("340x620")
        self.window.resizable(False, False)
        self.window.configure(bg="#ECECEC")
        self.window.protocol("WM_DELETE_WINDOW", self.controller.quit_app)

        # Header
        self._create_header()

        # Content
        self.message_label = tk.Label(self.window, text="", font=("Inter", 12, "bold"), bg="#ECECEC", fg="#B70000")
        self.message_label.pack(pady=10)

        tk.Label(self.window, text="Inicio de Sesión", font=("Inter", 24, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=10)

        tk.Label(self.window, text="Nombre de usuario", font=("Inter", 16, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=5)
        self.username_entry = tk.Entry(self.window, font=("Arial", 12), width=30)
        self.username_entry.pack(pady=5)

        tk.Label(self.window, text="Contraseña", font=("Inter", 16, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=5)
        self.password_entry = tk.Entry(self.window, show='*', font=("Arial", 12), width=30)
        self.password_entry.pack(pady=10)

        tk.Button(self.window, text="Iniciar Sesión", font=("Inter", 18, "bold", "italic"),
                  bg="#15D1C5", fg="#000000", bd=0.25, activebackground="#00cccc",
                  width=12, height=1, command=self._do_login).pack(pady=5)

        tk.Label(self.window, text="", bg="#ECECEC").pack()  # spacer

        tk.Button(self.window, text="Regresar", font=("Inter", 18, "bold", "italic"),
                  bg="#1B8A91", fg="#000000", bd=0.25, activebackground="#00cccc",
                  width=12, height=1, command=self._go_back).pack(pady=5)

    def _create_header(self):
        frame = tk.Frame(self.window, bg="#1B8A91", height=60)
        frame.pack(fill="x")
        tk.Label(frame, text="", font=("Inter", 24, "bold"), bg="#1B8A91", fg="#FFFFFF").pack(side="left", padx=55)
        tk.Label(frame, text="Will", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#26B1A1").pack(side="left", padx=0, pady=5)
        tk.Label(frame, text="Ro", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#E3E3E3").pack(side="left", padx=0, pady=5)

    def _do_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        success, user_id, msg = AuthService.login_user(username, password)
        if success:
            self.controller.set_current_user(user_id)
            self.window.destroy()
            self.controller.show_menu()
        else:
            self.message_label.config(text=msg, fg="#B70000")

    def _go_back(self):
        self.window.destroy()
        self.controller.show_main()