from src.database.connection import get_connection
from src.models.user import User

class UserRepository:
    @staticmethod
    def get_by_username(username: str):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, usuario, contrasena FROM Usuarios WHERE usuario = ?", (username,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return User(row[0], row[1], row[2])
        return None

    @staticmethod
    def get_by_id(user_id: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, usuario, contrasena FROM Usuarios WHERE id = ?", (user_id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return User(row[0], row[1], row[2])
        return None

    @staticmethod
    def get_by_credentials(username: str, password: str):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, usuario, contrasena FROM Usuarios WHERE usuario = ? AND contrasena = ?",
                       (username, password))
        row = cursor.fetchone()
        conn.close()
        if row:
            return User(row[0], row[1], row[2])
        return None

    @staticmethod
    def create(username: str, password: str) -> bool:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO Usuarios (usuario, contrasena) VALUES (?, ?)", (username, password))
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            conn.close()

    @staticmethod
    def update(user_id: int, new_username: str, new_password: str) -> bool:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("UPDATE Usuarios SET usuario = ?, contrasena = ? WHERE id = ?",
                           (new_username, new_password, user_id))
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            conn.close()

    @staticmethod
    def delete(user_id: int) -> bool:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM Usuarios WHERE id = ?", (user_id,))
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            conn.close()

    @staticmethod
    def username_exists(username: str, exclude_user_id: int = None) -> bool:
        conn = get_connection()
        cursor = conn.cursor()
        if exclude_user_id is None:
            cursor.execute("SELECT COUNT(*) FROM Usuarios WHERE usuario = ?", (username,))
        else:
            cursor.execute("SELECT COUNT(*) FROM Usuarios WHERE usuario = ? AND id != ?", (username, exclude_user_id))
        count = cursor.fetchone()[0]
        conn.close()
        return count > 0