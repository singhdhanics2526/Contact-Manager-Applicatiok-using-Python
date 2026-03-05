from tkinter import messagebox
import re

def validate_name(name: str) -> bool:
    return len(name.strip()) > 0

def validate_email(email: str) -> bool:
    if not email.strip():
        return True
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

def validate_phone(phone: str) -> bool:
    if not phone.strip():
        return True
    phone_clean = phone.replace("-", "").replace(" ", "").replace("(", "").replace(")", "")
    return phone_clean.isdigit() and len(phone_clean) >= 7

def show_error(title, message):
    messagebox.showerror(title, message)

def show_success(title, message):
    messagebox.showinfo(title, message)

def confirm_delete():
    return messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this contact?")
