from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """Клас для зберігання імені контакту (обов’язкове поле)."""
    def __init__(self, value):
        if not value or not value.strip():
            raise ValueError("Ім'я не може бути порожнім.")
        super().__init__(value.strip())


class Phone(Field):
    """Клас для зберігання номера телефону з валідацією."""
    def __init__(self, value):
        if not self.validate(value):
            raise ValueError("Номер телефону повинен містити рівно 10 цифр.")
        super().__init__(value)

    @staticmethod
    def validate(value):
        return value.isdigit() and len(value) == 10


class Record:
    """Клас для зберігання інформації про контакт (ім’я + телефони)."""
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_number):
        """Додає новий номер телефону."""
        phone = Phone(phone_number)
        self.phones.append(phone)

    def remove_phone(self, phone_number):
        """Видаляє номер телефону, якщо він існує."""
        for phone in self.phones:
            if phone.value == phone_number:
                self.phones.remove(phone)
                return True
        return False

    def edit_phone(self, old_number, new_number):
        """Редагує існуючий номер телефону."""
        for i, phone in enumerate(self.phones):
            if phone.value == old_number:
                self.phones[i] = Phone(new_number)
                return True
        return False

    def find_phone(self, phone_number):
        """Повертає об’єкт Phone, якщо знайдено."""
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None

    def __str__(self):
        phones_str = "; ".join(p.value for p in self.phones) if self.phones else "немає номерів"
        return f"Contact name: {self.name.value}, phones: {phones_str}"


class AddressBook(UserDict):
    """Клас для зберігання та управління записами."""
    def add_record(self, record):
        """Додає запис (Record) до адресної книги."""
        self.data[record.name.value] = record

    def find(self, name):
        """Повертає запис за ім’ям."""
        return self.data.get(name)

    def delete(self, name):
        """Видаляє запис за ім’ям."""
        if name in self.data:
            del self.data[name]
            return True
        return False




if __name__ == "__main__":
    # Створення нової адресної книги
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    print("=== Всі записи ===")
    for name, record in book.data.items():
        print(record)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    john.edit_phone("1234567890", "1112223333")

    print("\n=== Після редагування ===")
    print(john)

    # Пошук конкретного телефону у записі John
    found_phone = john.find_phone("5555555555")
    print(f"\nПошук телефону у John: {found_phone}")

    # Видалення запису Jane
    book.delete("Jane")
    print("\n=== Після видалення Jane ===")
    for name, record in book.data.items():
        print(record)
