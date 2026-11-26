import unittest
from datetime import date, datetime
from pathlib import Path

from japan_holidays import get_holiday, get_holidays, get_holidays_for_month, is_holiday

FIXTURES = Path(__file__).resolve().parents[3] / "tests" / "fixtures"


def fixture(name):
    return [
        line.split("\t")
        for line in (FIXTURES / f"{name}.tsv").read_text(encoding="utf-8").splitlines()
    ]


def parse_date(value):
    day = date.fromisoformat(value)
    if day.isoformat() != value:
        raise ValueError("Expected canonical ISO date")
    return day


class HolidaysTest(unittest.TestCase):
    def test_shared_cases(self):
        for operation, value, expected in fixture("cases"):
            with self.subTest(operation=operation, value=value):
                if operation == "lookup":
                    day = parse_date(value)
                    holiday = get_holiday(day)
                    self.assertEqual(None if holiday is None else holiday.name, None if expected == "-" else expected)
                    self.assertEqual(None if holiday is None else holiday.date, None if expected == "-" else day)
                    self.assertEqual(get_holiday(day.year, day.month, day.day), get_holiday(day))
                    self.assertEqual(is_holiday(day), expected != "-")
                elif operation == "date-error":
                    with self.assertRaises(ValueError):
                        get_holiday(parse_date(value))
                    with self.assertRaises(ValueError):
                        is_holiday(parse_date(value))
                else:
                    self.assertEqual(operation, "year-error")
                    with self.assertRaises(ValueError):
                        get_holidays(int(value))

    def test_annual_listing(self):
        expected = [(date.fromisoformat(day), name) for day, name in fixture("annual-1955")]
        holidays = get_holidays(1955)
        self.assertIsInstance(holidays, tuple)
        self.assertEqual([(item.date, item.name) for item in holidays], expected)
        self.assertEqual(get_holidays(1955, "asc"), holidays)
        self.assertEqual(get_holidays(1955, "desc"), holidays[::-1])

    def test_monthly_listing(self):
        may = tuple(
            (date.fromisoformat(day), name)
            for day, name in fixture("annual-1955")
            if day.startswith("1955-05-")
        )
        holidays = get_holidays_for_month(1955, 5)
        self.assertEqual(tuple((item.date, item.name) for item in holidays), may)
        self.assertEqual(get_holidays_for_month(1955, 5, "asc"), holidays)
        self.assertEqual(get_holidays_for_month(1955, 5, "desc"), holidays[::-1])
        self.assertEqual(get_holidays_for_month(1955, 2), ())
        with self.assertRaises(ValueError):
            get_holidays_for_month(9999, 5)

    def test_holiday_objects_at_era_changes(self):
        for value, name, japanese_era_date in fixture("holiday-objects"):
            with self.subTest(date=value):
                day = date.fromisoformat(value)
                holiday = get_holiday(day)
                self.assertEqual(holiday.name, name)
                self.assertEqual(holiday.date, day)
                self.assertEqual(holiday.japanese_era_date, japanese_era_date)
                self.assertEqual(holiday._fields, ("date", "name", "japanese_era_date"))
                self.assertIn(holiday, get_holidays(day.year))
                self.assertIn(holiday, get_holidays_for_month(day.year, day.month))
                with self.assertRaises(AttributeError):
                    holiday.japanese_era_date = "changed"

    def test_invalid_python_types(self):
        for args in [(None,), ("2026-01-01",), (datetime(2026, 1, 1),), (2026, 11),
                     (2026, "11", 23), (True, 11, 23), (date(2026, 11, 23), 1)]:
            with self.subTest(args=args), self.assertRaises(TypeError):
                get_holiday(*args)
        for day in [None, "2026-01-01", datetime(2026, 1, 1), 2026]:
            with self.subTest(day=day), self.assertRaises(TypeError):
                is_holiday(day)
        for year in [True, "2026", 2026.5, None]:
            with self.subTest(year=year), self.assertRaises(TypeError):
                get_holidays(year)
        for month in [True, "5", 1.5]:
            with self.subTest(month=month), self.assertRaises(TypeError):
                get_holidays_for_month(1955, month)
        with self.assertRaises(TypeError):
            get_holidays(1955, 1)
        with self.assertRaises(TypeError):
            get_holiday(year=2026, month=11, day=23)

    def test_invalid_python_values(self):
        for month in [0, 13]:
            with self.assertRaises(ValueError):
                get_holidays_for_month(1955, month)
        with self.assertRaises(ValueError):
            get_holidays(1955, "other")
        with self.assertRaises(ValueError):
            get_holidays_for_month(1955, 5, "other")
        for inputs in [(2026, 2, 29), (9999, 1, 1)]:
            with self.assertRaises(ValueError):
                get_holiday(*inputs)
