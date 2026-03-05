import os

# Database configuration
DB_NAME = "contacts.db"
DB_PATH = os.path.join(os.path.expanduser("~"), ".contact_manager")
os.makedirs(DB_PATH, exist_ok=True)
DB_FULL_PATH = os.path.join(DB_PATH, DB_NAME)

# App settings
APP_TITLE = "Contact Manager"
APP_WIDTH = 900
APP_HEIGHT = 600

# Login window settings
LOGIN_WIDTH = 400
LOGIN_HEIGHT = 480

CATEGORIES = ["Personal", "Business", "Family", "Friends", "Other"]

THEMES = {
    "light": {
        "bg": "#f5f7fa",
        "fg": "#222222",
        "button": "#4a90e2",
        "button_fg": "#ffffff",
        "entry_bg": "#ffffff",
        "list_bg": "#ffffff",
        "select_bg": "#dbe9ff"
    },
    "dark": {
        "bg": "#1e1e1e",
        "fg": "#ffffff",
        "button": "#3a7bd5",
        "button_fg": "#ffffff",
        "entry_bg": "#2d2d2d",
        "list_bg": "#2a2a2a",
        "select_bg": "#44475a"
    }
}
