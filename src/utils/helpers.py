import winreg

def get_chrome_path():
    """
    Return the path to Google Chrome executable from registry.
    """
    try:
        registry_path = r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe"
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, registry_path) as key:
            chrome_path, _ = winreg.QueryValueEx(key, None)
            return chrome_path
    except FileNotFoundError:
        return None