import pygetwindow
import pyautogui
import os
from src.config.settings import CAPTURES_DIR

class ScreenshotService:
    @staticmethod
    def capture_chrome_window() -> (bool, str):
        """
        Capture the active Google Chrome window and save it to CAPTURES_DIR.
        Returns (success, message_or_path).
        """
        windows = pygetwindow.getWindowsWithTitle('Google Chrome')
        if not windows:
            return False, "¡No se encontró una pantalla de Google Chrome abierta!"

        chrome_window = windows[0]
        if not chrome_window.isActive:
            chrome_window.activate()

        x, y, width, height = chrome_window.left, chrome_window.top, chrome_window.width, chrome_window.height
        screenshot = pyautogui.screenshot(region=(x, y, width, height))

        # Create directory if needed
        os.makedirs(CAPTURES_DIR, exist_ok=True)
        file_path = os.path.join(CAPTURES_DIR, 'captura_chrome.png')
        screenshot.save(file_path)
        return True, file_path

    @staticmethod
    def bring_app_to_front():
        """Activate the main application window if it exists."""
        app_windows = pygetwindow.getWindowsWithTitle('WillRo App')
        if app_windows:
            app_window = app_windows[0]
            if not app_window.isActive:
                app_window.activate()

    @staticmethod
    def minimize_app():
        """Minimize the main application window."""
        app_windows = pygetwindow.getWindowsWithTitle('WillRo App')
        if app_windows:
            app_windows[0].minimize()