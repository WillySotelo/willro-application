import tkinter as tk
from src.services.auth_service import AuthService

class DeleteUserWindow:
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

        tk.Label(self.window, text="Borrar Cuenta", font=("Inter", 24, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=10)

        tk.Label(self.window, text="¿Seguro que quiere borrar su cuenta de usuario?",
                 font=("Inter", 12, "bold"), bg="#ECECEC", fg="#000000", wraplength=280).pack(pady=30)

        tk.Button(self.window, text="Borrar Cuenta", font=("Inter", 12, "bold", "italic"),
                  bg="#15D1C5", fg="#000000", bd=0.25, activebackground="#00cccc",
                  width=27, height=2, command=self._do_delete).pack(pady=5)

        tk.Button(self.window, text="Regresar", font=("Inter", 12, "bold", "italic"),
                  bg="#1B8A91", fg="#000000", bd=0.25, activebackground="#00cccc",
                  width=27, height=2, command=self._go_back).pack(pady=5)

    def _create_header(self):
        frame = tk.Frame(self.window, bg="#1B8A91", height=60)
        frame.pack(fill="x")
        tk.Label(frame, text="", font=("Inter", 24, "bold"), bg="#1B8A91", fg="#FFFFFF").pack(side="left", padx=55)
        tk.Label(frame, text="Will", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#26B1A1").pack(side="left", padx=0, pady=5)
        tk.Label(frame, text="Ro", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#E3E3E3").pack(side="left", padx=0, pady=5)

    def _do_delete(self):
        user_id = self.controller.get_current_user()
        if AuthService.delete_user(user_id):
            self.controller.logout()
            self.window.destroy()
            self.controller.show_main()
        else:
            tk.messagebox.showerror("Error", "No se pudo eliminar la cuenta")

    def _go_back(self):
        self.window.destroy()
        self.controller.show_settings()