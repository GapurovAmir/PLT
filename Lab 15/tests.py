import os
import tempfile
import unittest

from main import (add_contact, delete_contact, is_valid_phone, load_contacts,
                  save_contacts, search_contacts, update_contact)


class TestContacts(unittest.TestCase):
    # Сценарий 1 (граничный): пустой справочник
    def test_empty_directory(self):
        contacts = []
        self.assertEqual(search_contacts(contacts, "Аня"), [])
        with self.assertRaises(ValueError):
            delete_contact(contacts, "Аня")

    # Сценарий 2 (обычный): одна запись — добавить, найти, изменить, удалить
    def test_one_record(self):
        contacts = []
        add_contact(contacts, "Аня", "+7 701 123-45-67")
        self.assertEqual(len(contacts), 1)
        self.assertEqual(search_contacts(contacts, "ан")[0]["name"], "Аня")
        update_contact(contacts, "аня", "87011234568")
        self.assertEqual(contacts[0]["phone"], "87011234568")
        delete_contact(contacts, "Аня")
        self.assertEqual(contacts, [])

    # Сценарий 3 (ошибочный): повтор имени
    def test_duplicate_name(self):
        contacts = []
        add_contact(contacts, "Аня", "1234567")
        with self.assertRaises(ValueError):
            add_contact(contacts, "аня", "7654321")
        self.assertEqual(len(contacts), 1)

    # Дополнительно: формат телефона
    def test_phone_format(self):
        self.assertTrue(is_valid_phone("+7 (701) 123-45-67"))
        self.assertFalse(is_valid_phone("abc"))
        self.assertFalse(is_valid_phone("123"))
        with self.assertRaises(ValueError):
            add_contact([], "Боря", "12-ab")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            add_contact([], "   ", "1234567")

    # Дополнительно: сохранение и загрузка файла
    def test_save_and_load(self):
        contacts = []
        add_contact(contacts, "Аня", "1234567")
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "test.json")
            save_contacts(contacts, path)
            self.assertEqual(load_contacts(path), contacts)

    def test_load_missing_file(self):
        self.assertEqual(load_contacts("no_such_file.json"), [])


if __name__ == "__main__":
    unittest.main()
