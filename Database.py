import sqlite3


class Database:

    def __init__(self):
        self.connection = sqlite3.connect('Contacts.db')

    def get_info_from_phone(self, phone):
        cursor = self.connection.cursor()
        cursor.execute(''' SELECT first_name , last_name , age
                        FROM Contacts
                        WHERE phone = ?''', (phone,))
        results = cursor.fetchall()
        return results

    def check_phone_exists(self, phone):
        results = self.get_info_from_phone(phone)
        return len(results) > 0

    def add_contact(self, first_name, last_name, phone, age=None):
        if self.check_phone_exists(phone):
            return False
        cursor = self.connection.cursor()
        cursor.execute(''' INSERT INTO Contacts (first_name, last_name, phone, age)
                        VALUES (?, ?, ?, ?)''', (first_name, last_name, phone, age))
        self.connection.commit()
        return True

    def update_contact(self, phone, first_name, last_name, age=None):
        if not self.check_phone_exists(phone):
            return False
        cursor = self.connection.cursor()
        cursor.execute(''' UPDATE Contacts
                        SET first_name = ?, last_name = ?, age = ?
                        WHERE phone = ?''', (first_name, last_name, age, phone))
        self.connection.commit()
        return True

    def close(self):
        self.connection.close()


if __name__ == '__main__':
    db = Database()
    r = db.get_info_from_phone('050123456')
    print(r)
    db.close()