from datetime import datetime

class Contact:
    def __init__(self, name, phone, email, address, category,
                 created_at=None, updated_at=None):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address
        self.category = category
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()

    def to_tuple(self):
        return (
            self.name,
            self.phone,
            self.email,
            self.address,
            self.category,
            self.created_at,
            self.updated_at
        )
