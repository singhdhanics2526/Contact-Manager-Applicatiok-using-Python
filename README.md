# Contact-Manager-Application-using-Python
This is a contact Manager application which uses Tkinter and sqlite3

Features:
User Authentication — Register and log in with securely hashed passwords (SHA-256 with salt)
Per-User Contacts — Each user's contacts are stored and isolated in their own account
Full CRUD — Add, view, update, and delete contacts
Search — Search contacts by name, phone, or email
Categories — Organize contacts as Personal, Business, Family, Friends, or Other
Clean GUI — Built with Tkinter, featuring a login screen and a main contact manager view.

Project Structure:
main.py- App entry point; manages screen transitionsgui.pyMain contact manager UI (CRUD, search, list)

login.py- Login and registration UI

database.py- SQLite database access and all queries

models.py- Contact data model

utils.py- Input validation and message box helpers

config.py- App-wide constants (window sizes, categories, themes)

Usage:
Register a new account or log in with existing credentials
Fill in contact details (Name is required; Phone, Email, Address, and Category are optional)
Use Add to save a new contact, Update to edit a selected one, or Delete to remove it
Use the Search bar to filter contacts by name, phone, or email
Click Logout to return to the login screen

Security Notes:
Passwords are never stored in plain text — each is salted and hashed with SHA-256
All database queries use parameterized statements to prevent SQL injection
Contacts are scoped to the authenticated user via user_id foreign key enforcement
