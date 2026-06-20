import torch
import cv2
import numpy as np
import pathlib
from PIL import Image
from datetime import datetime
import os
import io
from src.config.settings import MODEL_PATH, CAPTURES_DIR, RESULTS_DIR
from src.services.screenshot_service import ScreenshotService
from src.services.storage_service import StorageService
from src.database.detection_repository import DetectionRepository

class DetectionService:
    def __init__(self):
        self.model = None
        self.storage = StorageService()
        self._load_model()

    def _load_model(self):
        # Fix for Windows PosixPath
        temp = pathlib.PosixPath
        pathlib.PosixPath = pathlib.WindowsPath
        self.model = torch.hub.load('ultralytics/yolov5', 'custom', path=MODEL_PATH, force_reload=True)
        pathlib.PosixPath = temp  # restore

    def capture_and_analyze(self) -> dict:
        """
        Perform full detection flow:
        - Capture Chrome window
        - Run YOLO detection
        - Compute percentages
        - Generate recommendations
        - Save images locally and to cloud
        - Store detection record in DB
        Returns a dict with results.
        """
        # 1. Capture
        success, msg = ScreenshotService.capture_chrome_window()
        if not success:
            return {'success': False, 'message': msg}

        # 2. Analyze
        analysis_result = self._analyze_image(os.path.join(CAPTURES_DIR, 'captura_chrome.png'))
        if not analysis_result['success']:
            return analysis_result

        # 3. Prepare data for storage
        now = datetime.now()
        date_str = now.strftime("%d-%m-%Y")
        time_str = now.strftime("%H-%M-%S")
        phishing_pct = analysis_result['phishing_percentage']
        threat = 'Phishing' if phishing_pct > 0 else 'No Phishing'
        recs = self._generate_recommendations(phishing_pct)

        # 4. Upload images to Azure
        # Load captured image and result image
        captured_img = Image.open(os.path.join(CAPTURES_DIR, 'captura_chrome.png'))
        result_img = Image.open(os.path.join(RESULTS_DIR, 'deteccion_resultado.png'))  # already saved in _analyze_image

        # Build blob names with user_id (we need it from outside, so pass user_id)
        # We'll defer storing until we have user_id; we'll store detection record later.
        # So we return the data and let the caller handle storage with user_id.

        return {
            'success': True,
            'date': date_str,
            'time': time_str,
            'threat': threat,
            'phishing_percentage': phishing_pct,
            'no_phishing_percentage': 100 - phishing_pct,
            'recommendations': recs,
            'captured_image': captured_img,
            'result_image': result_img,
            'capture_path': os.path.join(CAPTURES_DIR, 'captura_chrome.png'),
            'result_path': os.path.join(RESULTS_DIR, 'deteccion_resultado.png')
        }

    def _analyze_image(self, image_path: str) -> dict:
        # Load image
        image = cv2.imread(image_path)
        # Run detection
        results = self.model(image)
        detections = results.pandas().xyxy[0]
        total = len(detections)
        if total == 0:
            return {'success': False, 'message': 'No se encontró una página web'}

        phishing_count = detections[detections['name'] == 'Phishing'].shape[0]
        no_phishing_count = detections[detections['name'] == 'No Phishing'].shape[0]
        phishing_pct = (phishing_count / total) * 100
        no_phishing_pct = (no_phishing_count / total) * 100

        # Save result image
        result_img = np.squeeze(results.render())
        os.makedirs(RESULTS_DIR, exist_ok=True)
        output_path = os.path.join(RESULTS_DIR, 'deteccion_resultado.png')
        cv2.imwrite(output_path, result_img)

        return {
            'success': True,
            'phishing_percentage': phishing_pct,
            'no_phishing_percentage': no_phishing_pct
        }

    def _generate_recommendations(self, phishing_pct: float) -> list:
        if phishing_pct == 0:
            return ["-Continue navegando pero con cuidado, siga realizando otras detecciones de ser necesario"]
        else:
            return [
                "-Cerrar las cuentas relacionadas a esa página web",
                "-Revisar si la página interactúa con otra",
                "-Revisar si se ha descargado algún archivo"
            ]

    def store_detection(self, user_id: int, detection_data: dict) -> bool:
        """
        Upload images to Azure and insert record in DB.
        detection_data must contain: date, time, threat, captured_image, result_image, recommendations.
        """
        # Upload images
        capture_blob_name = f"{user_id}_Captura_{detection_data['date']}_{detection_data['time']}.png"
        result_blob_name = f"{user_id}_Resultado_{detection_data['date']}_{detection_data['time']}.png"

        try:
            url_capture = self.storage.upload_pil_image(detection_data['captured_image'], capture_blob_name)
            url_result = self.storage.upload_pil_image(detection_data['result_image'], result_blob_name)
        except Exception as e:
            print(f"Error uploading images: {e}")
            return False

        # Insert into DB
        recs = detection_data['recommendations']
        rec1 = recs[0] if len(recs) > 0 else ""
        rec2 = recs[1] if len(recs) > 1 else ""
        rec3 = recs[2] if len(recs) > 2 else ""

        success = DetectionRepository.insert_detection(
            user_id=user_id,
            date=detection_data['date'],
            time=detection_data['time'],
            threat=detection_data['threat'],
            url_capture=url_capture,
            url_result=url_result,
            rec1=rec1,
            rec2=rec2,
            rec3=rec3
        )
        return success