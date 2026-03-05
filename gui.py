import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from models import Contact
from config import CATEGORIES, APP_TITLE, APP_WIDTH, APP_HEIGHT


class ContactManagerGUI:
    def __init__(self, root, user: dict, on_logout):
        self.root = root
        self.user = user          # {"id": ..., "username": ...}
        self.on_logout = on_logout
        self.root.title(f"{APP_TITLE} — {user['username']}")
        self.root.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")

        self.db = Database()
        self.selected_id = None

        self.container = tk.Frame(self.root)
        self.container.pack(fill="both", expand=True)

        self.main_page = tk.Frame(self.container)
        self.search_page = tk.Frame(self.container)

        self.main_page.pack(fill="both", expand=True)

        self.create_main_page()
        self.create_search_page()
        self.load_contacts()

    # =========================
    # MAIN PAGE
    # =========================
    def create_main_page(self):

        # Top bar with user info and logout
        topbar = tk.Frame(self.main_page, bg="#4a90e2")
        topbar.pack(fill="x")

        tk.Label(
            topbar,
            text=f"👤 Logged in as: {self.user['username']}",
            bg="#4a90e2",
            fg="white",
            font=("Arial", 10),
            padx=10, pady=6
        ).pack(side="left")

        tk.Button(
            topbar,
            text="Logout",
            bg="#d9534f",
            fg="white",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=10,
            cursor="hand2",
            command=self._logout
        ).pack(side="right", padx=8, pady=4)

        # Form
        form = tk.Frame(self.main_page)
        form.pack(pady=10)

        tk.Label(form, text="Name").grid(row=0, column=0, sticky="e", padx=5)
        tk.Label(form, text="Phone").grid(row=1, column=0, sticky="e", padx=5)
        tk.Label(form, text="Email").grid(row=2, column=0, sticky="e", padx=5)
        tk.Label(form, text="Address").grid(row=3, column=0, sticky="e", padx=5)
        tk.Label(form, text="Category").grid(row=4, column=0, sticky="e", padx=5)

        self.name_entry = tk.Entry(form, width=30)
        self.phone_entry = tk.Entry(form, width=30)
        self.email_entry = tk.Entry(form, width=30)
        self.address_entry = tk.Entry(form, width=30)
        self.category_box = ttk.Combobox(form, values=CATEGORIES, width=28)

        self.name_entry.grid(row=0, column=1, pady=3)
        self.phone_entry.grid(row=1, column=1, pady=3)
        self.email_entry.grid(row=2, column=1, pady=3)
        self.address_entry.grid(row=3, column=1, pady=3)
        self.category_box.grid(row=4, column=1, pady=3)

        btn_frame = tk.Frame(form)
        btn_frame.grid(row=5, column=0, columnspan=3, pady=8)

        tk.Button(btn_frame, text="Add", width=10,
                  command=self.add_contact).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Update", width=10,
                  command=self.update_contact).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Delete", width=10,
                  command=self.delete_contact).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Clear", width=10,
                  command=self.clear_form).pack(side="left", padx=5)

        # Search bar
        search_frame = tk.Frame(self.main_page)
        search_frame.pack(pady=5)

        self.search_entry = tk.Entry(search_frame, width=40)
        self.search_entry.pack(side="left", padx=5)

        tk.Button(search_frame, text="Search",
                  command=self.show_search_page).pack(side="left")

        # Contact list
        self.tree = ttk.Treeview(
            self.main_page,
            columns=("ID", "Name", "Phone", "Email", "Category", "Address"),
            show="headings",
            displaycolumns=("ID", "Name", "Phone", "Email", "Category")
        )

        col_widths = {"ID": 40, "Name": 180, "Phone": 120,
                      "Email": 200, "Category": 100}
        for col, w in col_widths.items():
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w)

        scrollbar = ttk.Scrollbar(self.main_page, orient="vertical",
                                   command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    # =========================
    # SEARCH PAGE
    # =========================
    def create_search_page(self):
        tk.Label(self.search_page, text="Search Results",
                 font=("Arial", 16)).pack(pady=10)

        self.search_tree = ttk.Treeview(
            self.search_page,
            columns=("ID", "Name", "Phone", "Email", "Category"),
            show="headings"
        )

        col_widths = {"ID": 40, "Name": 180, "Phone": 120,
                      "Email": 200, "Category": 100}
        for col, w in col_widths.items():
            self.search_tree.heading(col, text=col)
            self.search_tree.column(col, width=w)

        self.search_tree.pack(fill="both", expand=True)

        self.no_result_label = tk.Label(self.search_page,
                                         text="No contact found.",
                                         fg="red", font=("Arial", 12))

        tk.Button(self.search_page, text="⬅ Back",
                  command=self.show_main_page).pack(pady=10)

    # =========================
    # PAGE SWITCHING
    # =========================
    def show_search_page(self):
        query = self.search_entry.get().strip()
        if not query:
            messagebox.showwarning("Warning", "Enter something to search!")
            return

        results = self.db.search(query, self.user["id"])

        for row in self.search_tree.get_children():
            self.search_tree.delete(row)

        if not results:
            self.no_result_label.pack()
        else:
            self.no_result_label.pack_forget()
            for contact in results:
                self.search_tree.insert("", "end", values=contact[:5])

        self.main_page.pack_forget()
        self.search_page.pack(fill="both", expand=True)

    def show_main_page(self):
        self.search_page.pack_forget()
        self.main_page.pack(fill="both", expand=True)

    # =========================
    # CRUD OPERATIONS
    # =========================
    def load_contacts(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        contacts = self.db.read_all(self.user["id"])

        if not contacts:
            return

        for contact in contacts:
            self.tree.insert("", "end", values=contact[:5])

    def add_contact(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showerror("Error", "Name is required!")
            return

        contact = Contact(
            name,
            self.phone_entry.get().strip(),
            self.email_entry.get().strip(),
            self.address_entry.get().strip(),
            self.category_box.get().strip()
        )

        self.db.create(contact, self.user["id"])
        self.load_contacts()
        self.clear_form()
        messagebox.showinfo("Success", "Contact added successfully!")

    def update_contact(self):
        if not self.selected_id:
            messagebox.showwarning("Warning", "No contact selected!")
            return

        name = self.name_entry.get().strip()
        if not name:
            messagebox.showerror("Error", "Name cannot be empty!")
            return

        contact = Contact(
            name,
            self.phone_entry.get().strip(),
            self.email_entry.get().strip(),
            self.address_entry.get().strip(),
            self.category_box.get().strip()
        )

        self.db.update(self.selected_id, contact, self.user["id"])
        self.load_contacts()
        self.clear_form()
        messagebox.showinfo("Updated", "Contact updated successfully!")

    def delete_contact(self):
        if not self.selected_id:
            messagebox.showwarning("Warning", "No contact selected!")
            return

        confirm = messagebox.askyesno("Confirm Delete",
                                       "Are you sure you want to delete this contact?")
        if not confirm:
            return

        self.db.delete(self.selected_id, self.user["id"])
        self.selected_id = None
        self.load_contacts()
        self.clear_form()
        messagebox.showinfo("Deleted", "Contact deleted successfully!")

    def clear_form(self):
        self.selected_id = None
        for entry in [self.name_entry, self.phone_entry,
                      self.email_entry, self.address_entry]:
            entry.delete(0, tk.END)
        self.category_box.set("")

    def on_select(self, event):
        selected = self.tree.focus()
        values = self.tree.item(selected, "values")

        if values:
            self.selected_id = values[0]
            self.name_entry.delete(0, tk.END)
            self.name_entry.insert(0, values[1])
            self.phone_entry.delete(0, tk.END)
            self.phone_entry.insert(0, values[2])
            self.email_entry.delete(0, tk.END)
            self.email_entry.insert(0, values[3])
            self.category_box.set(values[4] if len(values) > 4 else "")
            self.address_entry.delete(0, tk.END)
            self.address_entry.insert(0, values[5] if len(values) > 5 else "")

    # =========================
    # LOGOUT
    # =========================
    def _logout(self):
        confirm = messagebox.askyesno("Logout", "Are you sure you want to logout?")
        if confirm:
            self.on_logout()
