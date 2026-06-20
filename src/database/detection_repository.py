from src.database.connection import get_connection
from src.models.detection import Detection

class DetectionRepository:
    @staticmethod
    def insert_detection(user_id: int, date: str, time: str, threat: str,
                         url_capture: str, url_result: str,
                         rec1: str, rec2: str, rec3: str) -> bool:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO detecciones 
                (id_usuario, fecha, hora, amenaza, url_captura, url_resultado,
                 recomendaciones_1, recomendaciones_2, recomendaciones_3)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (user_id, date, time, threat, url_capture, url_result, rec1, rec2, rec3))
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            conn.close()

    @staticmethod
    def get_detections_by_user(user_id: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT fecha, hora, amenaza, url_resultado,
                   recomendaciones_1, recomendaciones_2, recomendaciones_3
            FROM detecciones
            WHERE id_usuario = ?
            ORDER BY fecha DESC, hora DESC
        """, (user_id,))
        rows = cursor.fetchall()
        conn.close()
        # Return as list of tuples for UI display
        return [list(row) for row in rows]