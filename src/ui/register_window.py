import tkinter as tk
from src.services.auth_service import AuthService

class RegisterWindow:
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

        self.message_label = tk.Label(self.window, text="", font=("Inter", 10, "bold"), bg="#ECECEC", fg="#B70000")
        self.message_label.pack(pady=10)

        tk.Label(self.window, text="Crear Cuenta", font=("Inter", 24, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=10)

        tk.Label(self.window, text="Nombre de usuario", font=("Inter", 16, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=5)
        self.username_entry = tk.Entry(self.window, font=("Arial", 12), width=30)
        self.username_entry.pack(pady=5)

        tk.Label(self.window, text="Contraseña", font=("Inter", 16, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=5)
        self.password_entry = tk.Entry(self.window, show='*', font=("Arial", 12), width=30)
        self.password_entry.pack(pady=5)

        tk.Label(self.window, text="Repetir Contraseña", font=("Inter", 16, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=5)
        self.confirm_entry = tk.Entry(self.window, show='*', font=("Arial", 12), width=30)
        self.confirm_entry.pack(pady=10)

        tk.Button(self.window, text="Registrarme", font=("Inter", 18, "bold", "italic"),
                  bg="#15D1C5", fg="#000000", bd=0.25, activebackground="#00cccc",
                  width=12, height=1, command=self._do_register).pack(pady=5)

        tk.Label(self.window, text="", bg="#ECECEC").pack()

        tk.Button(self.window, text="Regresar", font=("Inter", 18, "bold", "italic"),
                  bg="#1B8A91", fg="#000000", bd=0.25, activebackground="#00cccc",
                  width=12, height=1, command=self._go_back).pack(pady=5)

    def _create_header(self):
        frame = tk.Frame(self.window, bg="#1B8A91", height=60)
        frame.pack(fill="x")
        tk.Label(frame, text="", font=("Inter", 24, "bold"), bg="#1B8A91", fg="#FFFFFF").pack(side="left", padx=55)
        tk.Label(frame, text="Will", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#26B1A1").pack(side="left", padx=0, pady=5)
        tk.Label(frame, text="Ro", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#E3E3E3").pack(side="left", padx=0, pady=5)

    def _do_register(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        confirm = self.confirm_entry.get()
        success, msg = AuthService.register_user(username, password, confirm)
        if success:
            self.message_label.config(text=msg, fg="#00B733")
            # Optionally clear fields or redirect to login
        else:
            self.message_label.config(text=msg, fg="#B70000")

    def _go_back(self):
        self.window.destroy()
        self.controller.show_main()