import tkinter as tk
from tkinter import messagebox
from database import Database
from config import LOGIN_WIDTH, LOGIN_HEIGHT, APP_TITLE


class LoginGUI:
    def __init__(self, root, on_login_success):
        self.root = root
        self.on_login_success = on_login_success
        self.db = Database()
        self.show_password_var = tk.BooleanVar(value=False)
        self.mode = "login"  # or "register"

        self.root.title(f"{APP_TITLE} — Login")
        self.root.geometry(f"{LOGIN_WIDTH}x{LOGIN_HEIGHT}")
        self.root.resizable(False, False)

        self._center_window()
        self._build_ui()

    def _center_window(self):
        self.root.update_idletasks()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw - LOGIN_WIDTH) // 2
        y = (sh - LOGIN_HEIGHT) // 2
        self.root.geometry(f"{LOGIN_WIDTH}x{LOGIN_HEIGHT}+{x}+{y}")

    def _build_ui(self):
        self.frame = tk.Frame(self.root, bg="#f5f7fa")
        self.frame.pack(fill="both", expand=True)

        # Title
        tk.Label(
            self.frame,
            text="📒 Contact Manager",
            font=("Arial", 20, "bold"),
            bg="#f5f7fa",
            fg="#222222"
        ).pack(pady=(40, 5))

        # Mode subtitle
        self.subtitle_label = tk.Label(
            self.frame,
            text="Sign in to your account",
            font=("Arial", 11),
            bg="#f5f7fa",
            fg="#666666"
        )
        self.subtitle_label.pack(pady=(0, 25))

        # Form container
        form = tk.Frame(self.frame, bg="#f5f7fa")
        form.pack(padx=50, fill="x")

        # Username
        tk.Label(form, text="Username", font=("Arial", 10, "bold"),
                 bg="#f5f7fa", fg="#333333", anchor="w").pack(fill="x")
        self.username_entry = tk.Entry(form, font=("Arial", 11),
                                       relief="solid", bd=1)
        self.username_entry.pack(fill="x", ipady=6, pady=(3, 12))

        # Password
        tk.Label(form, text="Password", font=("Arial", 10, "bold"),
                 bg="#f5f7fa", fg="#333333", anchor="w").pack(fill="x")

        pass_frame = tk.Frame(form, bg="#f5f7fa")
        pass_frame.pack(fill="x", pady=(3, 4))

        self.password_entry = tk.Entry(pass_frame, font=("Arial", 11),
                                        relief="solid", bd=1, show="•")
        self.password_entry.pack(side="left", fill="x", expand=True, ipady=6)

        self.toggle_btn = tk.Button(
            pass_frame, text="👁",
            font=("Arial", 10),
            relief="flat",
            bg="#f5f7fa",
            cursor="hand2",
            command=self._toggle_password
        )
        self.toggle_btn.pack(side="left", padx=(4, 0))

        # Confirm password (only for register)
        self.confirm_label = tk.Label(form, text="Confirm Password",
                                       font=("Arial", 10, "bold"),
                                       bg="#f5f7fa", fg="#333333", anchor="w")
        self.confirm_entry = tk.Entry(form, font=("Arial", 11),
                                       relief="solid", bd=1, show="•")

        # Main action button
        self.action_btn = tk.Button(
            form,
            text="Login",
            font=("Arial", 11, "bold"),
            bg="#4a90e2",
            fg="white",
            relief="flat",
            cursor="hand2",
            pady=8,
            command=self._handle_action
        )
        self.action_btn.pack(fill="x", pady=(18, 8))

        # Switch mode link
        switch_frame = tk.Frame(self.frame, bg="#f5f7fa")
        switch_frame.pack(pady=4)

        self.switch_label = tk.Label(
            switch_frame,
            text="Don't have an account?",
            font=("Arial", 10),
            bg="#f5f7fa",
            fg="#666666"
        )
        self.switch_label.pack(side="left")

        self.switch_btn = tk.Button(
            switch_frame,
            text="Register",
            font=("Arial", 10, "bold"),
            bg="#f5f7fa",
            fg="#4a90e2",
            relief="flat",
            cursor="hand2",
            command=self._switch_mode
        )
        self.switch_btn.pack(side="left")

        # Bind Enter key
        self.root.bind("<Return>", lambda e: self._handle_action())

    def _toggle_password(self):
        if self.password_entry.cget("show") == "•":
            self.password_entry.config(show="")
            self.confirm_entry.config(show="")
        else:
            self.password_entry.config(show="•")
            self.confirm_entry.config(show="•")

    def _switch_mode(self):
        if self.mode == "login":
            self.mode = "register"
            self.subtitle_label.config(text="Create a new account")
            self.action_btn.config(text="Register")
            self.switch_label.config(text="Already have an account?")
            self.switch_btn.config(text="Login")
            self.confirm_label.pack(fill="x", before=self.action_btn)
            self.confirm_entry.pack(fill="x", ipady=6, pady=(3, 4),
                                    before=self.action_btn)
            self.root.geometry(f"{LOGIN_WIDTH}x{LOGIN_HEIGHT + 60}")
        else:
            self.mode = "login"
            self.subtitle_label.config(text="Sign in to your account")
            self.action_btn.config(text="Login")
            self.switch_label.config(text="Don't have an account?")
            self.switch_btn.config(text="Register")
            self.confirm_label.pack_forget()
            self.confirm_entry.pack_forget()
            self.root.geometry(f"{LOGIN_WIDTH}x{LOGIN_HEIGHT}")

    def _handle_action(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror("Error", "Please fill in all fields.")
            return

        if self.mode == "login":
            user = self.db.login_user(username, password)
            if user:
                self.on_login_success(user)
            else:
                messagebox.showerror("Login Failed",
                                     "Invalid username or password.")

        else:
            confirm = self.confirm_entry.get()
            if password != confirm:
                messagebox.showerror("Error", "Passwords do not match.")
                return
            success, message = self.db.register_user(username, password)
            if success:
                messagebox.showinfo("Success", message +
                                    "\nYou can now log in.")
                self._switch_mode()
                self.username_entry.delete(0, tk.END)
                self.password_entry.delete(0, tk.END)
                self.username_entry.insert(0, username)
            else:
                messagebox.showerror("Registration Failed", message)
