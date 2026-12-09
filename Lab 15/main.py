"""Мини-справочник контактов (лабораторная работа № 15, вариант 8).

Консольное приложение: добавление, поиск, изменение и удаление контактов.
Данные хранятся в файле contacts.json (список словарей {"name", "phone"}).
"""

import json
import os
import re

DATA_FILE = "contacts.json"
PHONE_PATTERN = re.compile(r"^\+?[\d\s\-()]+$")


# ---------- Загрузка и сохранение ----------

def load_contacts(path=DATA_FILE):
    """Загружает контакты из JSON. Если файла нет — возвращает пустой список."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        raise ValueError("Файл данных повреждён: неверный формат JSON")
    if not isinstance(data, list):
        raise ValueError("Файл данных повреждён: ожидался список")
    return data


def save_contacts(contacts, path=DATA_FILE):
    """Сохраняет контакты в JSON-файл."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(contacts, file, ensure_ascii=False, indent=2)


# ---------- Проверка данных ----------

def is_valid_phone(phone):
    """Простой формат: цифры, пробелы, дефисы, скобки, необязательный '+';
    всего от 7 до 15 цифр."""
    if not PHONE_PATTERN.match(phone):
        return False
    digits = sum(ch.isdigit() for ch in phone)
    return 7 <= digits <= 15


def find_index(contacts, name):
    """Возвращает индекс контакта с точным именем (без учёта регистра) или -1."""
    target = name.strip().lower()
    for i, contact in enumerate(contacts):
        if contact["name"].lower() == target:
            return i
    return -1


# ---------- Операции над справочником ----------

def add_contact(contacts, name, phone):
    name, phone = name.strip(), phone.strip()
    if not name:
        raise ValueError("Имя не может быть пустым")
    if not is_valid_phone(phone):
        raise ValueError("Неверный формат телефона (нужно 7–15 цифр)")
    if find_index(contacts, name) != -1:
        raise ValueError(f"Контакт «{name}» уже существует")
    contacts.append({"name": name, "phone": phone})


def search_contacts(contacts, query):
    """Поиск по части имени без учёта регистра."""
    query = query.strip().lower()
    return [c for c in contacts if query in c["name"].lower()]


def update_contact(contacts, name, new_phone):
    new_phone = new_phone.strip()
    index = find_index(contacts, name)
    if index == -1:
        raise ValueError(f"Контакт «{name}» не найден")
    if not is_valid_phone(new_phone):
        raise ValueError("Неверный формат телефона (нужно 7–15 цифр)")
    contacts[index]["phone"] = new_phone


def delete_contact(contacts, name):
    index = find_index(contacts, name)
    if index == -1:
        raise ValueError(f"Контакт «{name}» не найден")
    del contacts[index]


# ---------- Вывод и интерфейс ----------

def print_contacts(contacts):
    if not contacts:
        print("Справочник пуст.")
        return
    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. {contact['name']} — {contact['phone']}")


def print_menu():
    print("\n=== Мини-справочник контактов ===")
    print("1. Показать все контакты")
    print("2. Добавить контакт")
    print("3. Найти контакт")
    print("4. Изменить телефон")
    print("5. Удалить контакт")
    print("0. Выход")


def main():
    try:
        contacts = load_contacts()
    except ValueError as error:
        print("Ошибка:", error)
        contacts = []

    while True:
        print_menu()
        choice = input("Выберите пункт: ").strip()
        try:
            if choice == "1":
                print_contacts(contacts)
            elif choice == "2":
                name = input("Имя: ")
                phone = input("Телефон: ")
                add_contact(contacts, name, phone)
                save_contacts(contacts)
                print("Контакт добавлен.")
            elif choice == "3":
                found = search_contacts(contacts, input("Часть имени: "))
                if found:
                    print_contacts(found)
                else:
                    print("Ничего не найдено.")
            elif choice == "4":
                name = input("Имя контакта: ")
                phone = input("Новый телефон: ")
                update_contact(contacts, name, phone)
                save_contacts(contacts)
                print("Телефон изменён.")
            elif choice == "5":
                delete_contact(contacts, input("Имя контакта: "))
                save_contacts(contacts)
                print("Контакт удалён.")
            elif choice == "0":
                print("До свидания!")
                break
            else:
                print("Неизвестный пункт меню, введите число от 0 до 5.")
        except ValueError as error:
            print("Ошибка:", error)


if __name__ == "__main__":
    main()
