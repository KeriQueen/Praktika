import unittest
from datetime import date

from worker import Worker


class WorkerTests(unittest.TestCase):
    def test_experience_years(self):
        current_year = date.today().year
        w = Worker.from_params("Иванов И.И.", "Разработчик", 100000, current_year - 5)
        self.assertEqual(w.experience_years(current_year), 5)

    def test_surname_only(self):
        w = Worker.from_params("Кремезных Е.Н.", "Разработчик", 1, 2024)
        self.assertEqual(w.surname_only(), "Кремезных")

    def test_has_experience_more_than(self):
        current_year = date.today().year
        w = Worker.from_params("Петров П.П.", "QA", 1, current_year - 3)
        self.assertTrue(w.has_experience_more_than(2))
        self.assertFalse(w.has_experience_more_than(3))  # строго больше


if __name__ == "__main__":
    unittest.main()
