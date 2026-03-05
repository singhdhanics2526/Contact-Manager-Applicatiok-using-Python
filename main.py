import tkinter as tk
from login import LoginGUI
from gui import ContactManagerGUI


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.current_frame = None
        self.show_login()
        self.root.mainloop()

    def show_login(self):
        """Clear window and show login screen."""
        self._clear_window()
        self.login_gui = LoginGUI(self.root, on_login_success=self.show_main_app)

    def show_main_app(self, user: dict):
        """Clear window and show contact manager for logged-in user."""
        self._clear_window()
        self.contact_gui = ContactManagerGUI(
            self.root,
            user=user,
            on_logout=self.show_login
        )

    def _clear_window(self):
        """Destroy all widgets in the root window."""
        for widget in self.root.winfo_children():
            widget.destroy()
        # Unbind any leftover key bindings
        self.root.unbind("<Return>")


if __name__ == "__main__":
    App()
