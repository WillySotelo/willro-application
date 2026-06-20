import tkinter as tk
from PIL import Image, ImageTk
import math
import os
from src.services.detection_service import DetectionService
from src.services.screenshot_service import ScreenshotService
from src.config.settings import CAPTURES_DIR, RESULTS_DIR

class DetectionWindow:
    def __init__(self, parent, controller):
        self.parent = parent
        self.controller = controller
        self.detection_service = DetectionService()
        self.window = tk.Toplevel(parent)
        self.window.title("WillRo App")
        self.window.geometry("340x620")
        self.window.resizable(False, False)
        self.window.configure(bg="#ECECEC")
        self.window.protocol("WM_DELETE_WINDOW", self.controller.quit_app)

        self._create_header()

        # Phase 1 content initially
        self.phase = 1
        self._build_phase_1()

    def _create_header(self):
        self.header_frame = tk.Frame(self.window, bg="#1B8A91", height=60)
        self.header_frame.pack(fill="x")
        tk.Label(self.header_frame, text="", font=("Inter", 24, "bold"), bg="#1B8A91", fg="#FFFFFF").pack(side="left", padx=55)
        tk.Label(self.header_frame, text="Will", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#26B1A1").pack(side="left", padx=0, pady=5)
        tk.Label(self.header_frame, text="Ro", font=("Inter", 24, "bold", "italic"), bg="#1B8A91", fg="#E3E3E3").pack(side="left", padx=0, pady=5)

    def _clear_content(self):
        for widget in self.window.winfo_children():
            if widget != self.header_frame:
                widget.destroy()

    def _build_phase_1(self):
        self._clear_content()
        tk.Label(self.window, text="Detección de contenido malicioso", font=("Inter", 20, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=10)
        tk.Label(self.window, text="Fase 1:", font=("Inter", 14, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=4)
        tk.Label(self.window, text="Captura de contenido de pantalla", font=("Inter", 14, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=2)

        # RPA icon
        img = Image.open('img/rpa.png').resize((50, 50))
        icon = ImageTk.PhotoImage(img)
        label_icon = tk.Label(self.window, image=icon)
        label_icon.image = icon
        label_icon.pack(pady=20)

        self.phase_msg = tk.Label(self.window, text="", font=("Inter", 8, "bold"), bg="#ECECEC", fg="#ECECEC")
        self.phase_msg.pack()

        tk.Label(self.window, text="Ejecutando...", font=("Inter", 16, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=2)

        # Schedule actions
        self.window.after(1000, self._phase_1_step2)

    def _phase_1_step2(self):
        ScreenshotService.minimize_app()
        self.window.after(500, self._phase_1_step3)

    def _phase_1_step3(self):
        # Actually capture
        success, msg = ScreenshotService.capture_chrome_window()
        if not success:
            self.phase_msg.config(text=msg, fg="#B70000")
            # Still go to phase 2? Maybe show error and go back.
            self.window.after(2000, self._go_back)
            return
        self.window.after(500, self._phase_1_step4)

    def _phase_1_step4(self):
        ScreenshotService.bring_app_to_front()
        self.window.after(1000, self._go_to_phase_2)

    def _go_to_phase_2(self):
        self.phase = 2
        self._build_phase_2()

    def _build_phase_2(self):
        self._clear_content()
        tk.Label(self.window, text="Detección de contenido malicioso", font=("Inter", 20, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=10)
        tk.Label(self.window, text="Fase 2:", font=("Inter", 14, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=4)
        tk.Label(self.window, text="Análisis de la captura de contenido", font=("Inter", 14, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=2)

        # Show captured image
        try:
            img = Image.open(os.path.join(CAPTURES_DIR, 'captura_chrome.png')).resize((340, 200))
            photo = ImageTk.PhotoImage(img)
            label_img = tk.Label(self.window, image=photo)
            label_img.image = photo
            label_img.pack(pady=20)
        except:
            pass

        self.phase_msg = tk.Label(self.window, text="", font=("Inter", 8, "bold"), bg="#ECECEC", fg="#ECECEC")
        self.phase_msg.pack()

        tk.Label(self.window, text="Analizando...", font=("Inter", 16, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=2)

        # Start analysis
        self.window.after(1000, self._run_analysis)

    def _run_analysis(self):
        self.detection_data = self.detection_service.capture_and_analyze()
        if not self.detection_data['success']:
            self.phase_msg.config(text=self.detection_data['message'], fg="#B70000")
            self.window.after(2000, self._go_back)
            return
        # Go to phase 3
        self.window.after(500, self._go_to_phase_3)

    def _go_to_phase_3(self):
        self.phase = 3
        self._build_phase_3()

    def _build_phase_3(self):
        self._clear_content()
        tk.Label(self.window, text="Detección de contenido malicioso", font=("Inter", 20, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=10)
        tk.Label(self.window, text="Fase 3:", font=("Inter", 14, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=1)
        tk.Label(self.window, text="Resultados", font=("Inter", 14, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=1)

        # Show result image
        try:
            img = Image.open(os.path.join(RESULTS_DIR, 'deteccion_resultado.png')).resize((340, 200))
            photo = ImageTk.PhotoImage(img)
            label_img = tk.Label(self.window, image=photo)
            label_img.image = photo
            label_img.pack(pady=5)
        except:
            pass

        if 'phishing_percentage' in self.detection_data:
            # Draw pie chart
            canvas = tk.Canvas(self.window, width=220, height=100, bg="white")
            canvas.pack()
            self._draw_pie_chart(canvas, self.detection_data['phishing_percentage'],
                                 self.detection_data['no_phishing_percentage'])

            tk.Button(self.window, text="Continuar", font=("Inter", 12, "bold", "italic"),
                      bg="#15D1C5", fg="#000000", bd=0.25, activebackground="#00cccc",
                      width=27, height=1, command=self._go_to_phase_4).pack(pady=5)
        else:
            # No web page found
            tk.Label(self.window, text="No se encontró una página web", font=("Inter", 12, "bold", "italic"),
                     bg="#ECECEC", fg="#B70000").pack(pady=5)
            tk.Button(self.window, text="Regresar", font=("Inter", 12, "bold", "italic"),
                      bg="#1B8A91", fg="#000000", bd=0.25, activebackground="#00cccc",
                      width=27, height=1, command=self._go_back).pack(pady=5)

    def _draw_pie_chart(self, canvas, phishing_pct, no_phishing_pct):
        valores = [phishing_pct, no_phishing_pct]
        etiquetas = ["P", "NP"]
        colores = ["red", "blue"]
        total = sum(valores)
        if total == 0:
            return
        if phishing_pct == 0:
            angulos = [0, 359.9]
            porcentajes = ["0%", "100%"]
        elif no_phishing_pct == 0:
            angulos = [359.9, 0]
            porcentajes = ["100%", "0%"]
        else:
            angulos = [360 * v / total for v in valores]
            porcentajes = [f"{round(100 * v / total)}%" for v in valores]

        x_centro, y_centro = 52, 52
        radio = 45
        inicio = 0
        for i, angulo in enumerate(angulos):
            if angulo > 0:
                canvas.create_arc(
                    (x_centro - radio, y_centro - radio, x_centro + radio, y_centro + radio),
                    start=inicio, extent=angulo, fill=colores[i]
                )
                if angulo == 359.9:
                    x, y = x_centro, y_centro
                else:
                    angulo_medio = math.radians(inicio + angulo / 2)
                    x = x_centro + 0.6 * radio * math.cos(angulo_medio)
                    y = y_centro - 0.6 * radio * math.sin(angulo_medio)
                canvas.create_text(x, y, text=f"{etiquetas[i]} {porcentajes[i]}",
                                   fill="white", font=("Arial", 7, "bold"))
            inicio += angulo

        # Legend
        leyenda_x, leyenda_y = 110, 37
        espacio = 20
        for i in range(2):
            canvas.create_rectangle(
                leyenda_x, leyenda_y + i * espacio,
                leyenda_x + 10, leyenda_y + 10 + i * espacio,
                fill=colores[i]
            )
            canvas.create_text(
                leyenda_x + 20, leyenda_y + 5 + i * espacio,
                text="Phishing" if i == 0 else "No Phishing",
                anchor="w", font=("Arial", 10)
            )

    def _go_to_phase_4(self):
        self.phase = 4
        self._build_phase_4()

    def _build_phase_4(self):
        self._clear_content()
        tk.Label(self.window, text="Detección de contenido malicioso", font=("Inter", 20, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=10)
        tk.Label(self.window, text="Fase 4:", font=("Inter", 14, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=1)
        tk.Label(self.window, text="Recomendaciones", font=("Inter", 14, "bold", "italic"), bg="#ECECEC", fg="#000000").pack(pady=1)

        recs = self.detection_data.get('recommendations', [])
        for rec in recs:
            tk.Label(self.window, text=rec, font=("Inter", 12, "bold", "italic"),
                     bg="#ECECEC", fg="#000000", wraplength=280).pack(pady=2)

        tk.Button(self.window, text="Regresar y guardar", font=("Inter", 12, "bold", "italic"),
                  bg="#1B8A91", fg="#000000", bd=0.25, activebackground="#00cccc",
                  width=27, height=1, command=self._save_and_go_back).pack(pady=5)

    def _save_and_go_back(self):
        # Store detection in DB using current user
        user_id = self.controller.get_current_user()
        if user_id:
            self.detection_service.store_detection(user_id, self.detection_data)
        self._go_back()

    def _go_back(self):
        self.window.destroy()
        self.controller.show_menu()