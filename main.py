import tkinter as tk
from src.ui.login_window import LoginWindow
from src.ui.register_window import RegisterWindow
from src.ui.menu_window import MenuWindow
from src.ui.detection_window import DetectionWindow
from src.ui.history_window import HistoryWindow
from src.ui.settings_window import SettingsWindow
from src.ui.update_user_window import UpdateUserWindow
from src.ui.delete_user_window import DeleteUserWindow

class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("WillRo App")
        self.root.geometry("340x620")
        self.root.resizable(False, False)
        self.root.configure(bg="#ECECEC")
        self.root.protocol("WM_DELETE_WINDOW", self.quit_app)

        self.current_user_id = None
        self._build_main_window()

    def _build_main_window(self):
        # Main menu (initial)
        for widget in self.root.winfo_children():
            widget.destroy()

        # Header
        header = tk.Frame(self.root, bg="#1B8A91", height=60)
        header.pack(fill="x")
        tk.Label(header, text="", font=("Inter", 24, "bold"), bg="#1B8A91", fg="#FFFFFF").pack(side="left", padx=55)
        tk.Label(header, text="Will", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#26B1A1").pack(side="left", padx=0, pady=5)
        tk.Label(header, text="Ro", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#E3E3E3").pack(side="left", padx=0, pady=5)

        tk.Label(self.root, text="¡Bienvenido!", font=("Inter", 28, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=20)
        tk.Label(self.root, text="", bg="#ECECEC").pack()

        btn_frame = tk.Frame(self.root, bg="#1B8A91", height=80)
        btn_frame.pack()
        tk.Button(btn_frame, text="Iniciar Sesión", font=("Inter", 18, "bold", "italic"),
                  bg="#15D1C5", fg="#000000", bd=0.25, activebackground="#00cccc",
                  width=12, height=1, command=self.show_login).pack(pady=5)

        tk.Label(self.root, text="", bg="#ECECEC").pack()

        btn_frame2 = tk.Frame(self.root, bg="#1B8A91", height=80)
        btn_frame2.pack()
        tk.Button(btn_frame2, text="Registrarse", font=("Inter", 18, "bold", "italic"),
                  bg="#15D1C5", fg="#000000", bd=0.25, activebackground="#00cccc",
                  width=12, height=1, command=self.show_register).pack(pady=5)

    def show_main(self):
        self._build_main_window()
        self.root.deiconify()

    def show_login(self):
        self.root.withdraw()
        LoginWindow(self.root, self)

    def show_register(self):
        self.root.withdraw()
        RegisterWindow(self.root, self)

    def show_menu(self):
        self.root.withdraw()
        MenuWindow(self.root, self)

    def show_detection(self):
        self.root.withdraw()
        DetectionWindow(self.root, self)

    def show_history(self):
        self.root.withdraw()
        HistoryWindow(self.root, self)

    def show_settings(self):
        self.root.withdraw()
        SettingsWindow(self.root, self)

    def show_update_user(self):
        self.root.withdraw()
        UpdateUserWindow(self.root, self)

    def show_delete_user(self):
        self.root.withdraw()
        DeleteUserWindow(self.root, self)

    def set_current_user(self, user_id):
        self.current_user_id = user_id

    def get_current_user(self):
        return self.current_user_id

    def logout(self):
        self.current_user_id = None
        self.show_main()

    def quit_app(self):
        self.root.quit()
        self.root.destroy()

if __name__ == "__main__":
    app = App()
    app.root.mainloop()