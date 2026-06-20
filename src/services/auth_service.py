from src.database.user_repository import UserRepository

class AuthService:
    @staticmethod
    def register_user(username: str, password: str, confirm_password: str) -> (bool, str):
        if not username or not password or not confirm_password:
            return False, "¡¡¡Todos los campos son obligatorios!!!"
        if password != confirm_password:
            return False, "¡¡Las contraseñas no coinciden!!!"
        if UserRepository.username_exists(username):
            return False, "El nombre de usuario ya está en uso"
        success = UserRepository.create(username, password)
        if success:
            return True, "Usuario registrado con éxito"
        else:
            return False, "Error al registrar el usuario"

    @staticmethod
    def login_user(username: str, password: str) -> (bool, int, str):
        if not username or not password:
            return False, None, "¡¡¡Todos los campos son obligatorios!!!"
        user = UserRepository.get_by_credentials(username, password)
        if user:
            return True, user.id, ""
        else:
            return False, None, "Nombre de usuario o contraseña incorrectos"

    @staticmethod
    def get_user_by_id(user_id: int):
        return UserRepository.get_by_id(user_id)

    @staticmethod
    def update_user(user_id: int, new_username: str, new_password: str, old_username: str, old_password: str) -> (bool, str):
        if not new_username or not new_password:
            return False, "¡¡¡Todos los campos son obligatorios!!!"
        if new_username == old_username and new_password == old_password:
            return False, "Nombre de usuario y contraseña son los mismos"
        if UserRepository.username_exists(new_username, exclude_user_id=user_id):
            return False, "El nombre de usuario ya está en uso"
        success = UserRepository.update(user_id, new_username, new_password)
        if success:
            return True, "Datos de usuario actualizados con éxito"
        else:
            return False, "Error al actualizar los datos"

    @staticmethod
    def delete_user(user_id: int) -> bool:
        return UserRepository.delete(user_id)