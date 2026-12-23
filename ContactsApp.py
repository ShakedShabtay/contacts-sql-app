from PySide6.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QGridLayout)
from PySide6.QtCore import Qt
from Database import Database
from About import About


class ContactsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.about_window = About()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Contacts Manager")
        self.resize(460, 320)

        self.title_label = QLabel("Contacts Database")
        self.title_label.setObjectName("title")

        self.phone_input = QLineEdit()
        self.first_name_input = QLineEdit()
        self.last_name_input = QLineEdit()
        self.age_input = QLineEdit()

        self.load_btn = QPushButton("Load")
        self.load_btn.clicked.connect(self.load_contact)

        form_layout = QGridLayout()
        form_layout.addWidget(QLabel("Phone:"), 0, 0)
        form_layout.addWidget(self.phone_input, 0, 1)
        form_layout.addWidget(self.load_btn, 0, 2)

        form_layout.addWidget(QLabel("First Name:"), 1, 0)
        form_layout.addWidget(self.first_name_input, 1, 1, 1, 2)

        form_layout.addWidget(QLabel("Last Name:"), 2, 0)
        form_layout.addWidget(self.last_name_input, 2, 1, 1, 2)

        form_layout.addWidget(QLabel("Age (Optional):"), 3, 0)
        form_layout.addWidget(self.age_input, 3, 1, 1, 2)

        self.add_btn = QPushButton("Add Contact")
        self.add_btn.clicked.connect(self.add_contact)

        self.update_btn = QPushButton("Update Contact")
        self.update_btn.clicked.connect(self.update_contact)

        self.clear_btn = QPushButton("Clear")
        self.clear_btn.setObjectName("clear_btn")
        self.clear_btn.clicked.connect(self.clear_fields)

        self.about_btn = QPushButton("About")
        self.about_btn.setObjectName("about_btn")
        self.about_btn.clicked.connect(self.open_about)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.add_btn)
        buttons_layout.addWidget(self.update_btn)
        buttons_layout.addWidget(self.clear_btn)

        self.status_label = QLabel("")
        self.status_label.setObjectName("status_label")

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.title_label, alignment=Qt.AlignCenter)
        main_layout.addSpacing(10)
        main_layout.addLayout(form_layout)
        main_layout.addSpacing(15)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.status_label, alignment=Qt.AlignCenter)
        main_layout.addStretch()
        main_layout.addWidget(self.about_btn, alignment=Qt.AlignRight)

        self.setLayout(main_layout)

    def parse_age(self):
        age_text = self.age_input.text().strip()
        if age_text == "":
            return None, True
        if age_text.isdigit():
            return int(age_text), True
        return None, False

    def load_contact(self):
        phone = self.phone_input.text().strip()
        if phone == "":
            self.status_label.setText("Please enter a phone number.")
            return

        results = self.db.get_info_from_phone(phone)
        if len(results) == 0:
            self.first_name_input.clear()
            self.last_name_input.clear()
            self.age_input.clear()
            self.status_label.setText("Contact not found.")
            return

        first_name, last_name, age = results[0]
        self.first_name_input.setText(first_name or "")
        self.last_name_input.setText(last_name or "")
        if age is not None:
            self.age_input.setText(str(age))
        else:
            self.age_input.clear()
        self.status_label.setText("Contact loaded.")

    def add_contact(self):
        phone = self.phone_input.text().strip()
        first_name = self.first_name_input.text().strip()
        last_name = self.last_name_input.text().strip()

        if phone == "" or first_name == "" or last_name == "":
            self.status_label.setText("Please fill in phone, first name, and last name.")
            return

        age, valid_age = self.parse_age()
        if not valid_age:
            self.status_label.setText("Age must be a valid number.")
            return

        added = self.db.add_contact(first_name, last_name, phone, age)
        if added:
            self.status_label.setText("Contact added successfully.")
        else:
            self.status_label.setText("A contact with this phone number already exists.")

    def update_contact(self):
        phone = self.phone_input.text().strip()
        first_name = self.first_name_input.text().strip()
        last_name = self.last_name_input.text().strip()

        if phone == "" or first_name == "" or last_name == "":
            self.status_label.setText("Please fill in phone, first name, and last name.")
            return

        age, valid_age = self.parse_age()
        if not valid_age:
            self.status_label.setText("Age must be a valid number.")
            return

        updated = self.db.update_contact(phone, first_name, last_name, age)
        if updated:
            self.status_label.setText("Contact updated successfully.")
        else:
            self.status_label.setText("Contact not found. Cannot update.")

    def clear_fields(self):
        self.phone_input.clear()
        self.first_name_input.clear()
        self.last_name_input.clear()
        self.age_input.clear()
        self.status_label.setText("")

    def open_about(self):
        self.about_window.show()

    def closeEvent(self, event):
        self.db.close()
        self.about_window.close()


if __name__ == "__main__":
    app = QApplication()

    with open("style.qss", "r") as f:
        app.setStyleSheet(f.read())

    window = ContactsWindow()
    window.show()
    app.exec()