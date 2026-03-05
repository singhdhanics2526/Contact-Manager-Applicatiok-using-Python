import sqlite3
import hashlib
import os
from config import DB_FULL_PATH


def hash_password(password: str) -> str:
    salt = os.urandom(16).hex()
    hashed = hashlib.sha256((salt + password).encode()).hexdigest()
    return f"{salt}:{hashed}"


def verify_password(password: str, stored: str) -> bool:
    try:
        salt, hashed = stored.split(":")
        return hashlib.sha256((salt + password).encode()).hexdigest() == hashed
    except Exception:
        return False


class Database:
    def __init__(self):
        self.db_path = DB_FULL_PATH
        self.init_db()

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def init_db(self):
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            address TEXT,
            category TEXT,
            created_at TIMESTAMP,
            updated_at TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
        """)

        conn.commit()
        conn.close()

    # USER AUTH
    def register_user(self, username: str, password: str):
        if not username.strip():
            return False, "Username cannot be empty."
        if len(password) < 4:
            return False, "Password must be at least 4 characters."
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username.strip(), hash_password(password))
            )
            conn.commit()
            return True, "Account created successfully!"
        except sqlite3.IntegrityError:
            return False, "Username already exists."
        finally:
            conn.close()

    def login_user(self, username: str, password: str):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username, password FROM users WHERE username=?",
            (username.strip(),)
        )
        row = cursor.fetchone()
        conn.close()
        if row and verify_password(password, row[2]):
            return {"id": row[0], "username": row[1]}
        return None

    # CONTACTS CRUD
    def create(self, contact, user_id: int):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO contacts (user_id, name, phone, email, address, category, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (user_id, *contact.to_tuple()))
        conn.commit()
        conn.close()

    def read_all(self, user_id: int):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, name, phone, email, category, address FROM contacts WHERE user_id=? ORDER BY name ASC",
            (user_id,)
        )
        rows = cursor.fetchall()
        conn.close()
        return rows

    def update(self, contact_id: int, contact, user_id: int):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
        UPDATE contacts
        SET name=?, phone=?, email=?, address=?, category=?, updated_at=?
        WHERE id=? AND user_id=?
        """, (
            contact.name,
            contact.phone,
            contact.email,
            contact.address,
            contact.category,
            contact.updated_at,
            contact_id,
            user_id
        ))
        conn.commit()
        conn.close()

    def delete(self, contact_id: int, user_id: int):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM contacts WHERE id=? AND user_id=?",
            (contact_id, user_id)
        )
        conn.commit()
        conn.close()

    def search(self, query: str, user_id: int):
        conn = self.get_connection()
        cursor = conn.cursor()
        pattern = f"%{query}%"
        cursor.execute("""
        SELECT id, name, phone, email, category, address
        FROM contacts
        WHERE user_id=? AND (name LIKE ? OR phone LIKE ? OR email LIKE ?)
        ORDER BY name ASC
        """, (user_id, pattern, pattern, pattern))
        rows = cursor.fetchall()
        conn.close()
        return rows
