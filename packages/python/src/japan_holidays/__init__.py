"""Japanese public holidays from the Cabinet Office CSV."""
import json
from datetime import date, datetime
from importlib.resources import files
from typing import Literal, NamedTuple, Optional, Union, overload

__all__ = ["Holiday", "is_holiday", "get_holiday", "get_holidays", "get_holidays_for_month"]


class Holiday(NamedTuple):
    """An official holiday with its Gregorian date and Japanese era display."""

    date: date
    name: str
    japanese_era_date: str


def _japanese_era_date(day: date) -> str:
    era, offset = "昭和", 1925
    if day >= date(2019, 5, 1):
        era, offset = "令和", 2018
    elif day >= date(1989, 1, 8):
        era, offset = "平成", 1988
    year = day.year - offset
    era_year = "元" if year == 1 else str(year)
    return f"{era}{era_year}年{day.month}月{day.day}日"


_DATA = json.loads(files(__package__).joinpath("holidays.json").read_text(encoding="utf-8"))
_START_YEAR = _DATA["start_year"]
_END_YEAR = _DATA["end_year"]
_BY_DATE: dict[date, Holiday] = {}
_BY_YEAR: dict[int, list[Holiday]] = {}
for _row in _DATA["holidays"]:
    _day = date.fromisoformat(_row["date"])
    _holiday = Holiday(_day, _row["name"], _japanese_era_date(_day))
    _BY_DATE[_day] = _holiday
    _BY_YEAR.setdefault(_day.year, []).append(_holiday)
del _DATA, _row, _day, _holiday


def _is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _check_year(year: int) -> None:
    if not _is_int(year):
        raise TypeError("Expected an integer year")
    if not 1 <= year <= 9999:
        raise ValueError("Expected a Gregorian year from 1 to 9999")
    if not _START_YEAR <= year <= _END_YEAR:
        raise ValueError(f"Year {year} is outside holiday coverage ({_START_YEAR}–{_END_YEAR})")


@overload
def get_holiday(day: date, /) -> Optional[Holiday]: ...


@overload
def get_holiday(year: int, month: int, day: int, /) -> Optional[Holiday]: ...


def get_holiday(
    day_or_year: Union[date, int], month: Optional[int] = None, day: Optional[int] = None, /
) -> Optional[Holiday]:
    """Return a holiday object, or None for an ordinary day.

    Pass a datetime.date, or the integer year, month and day.
    """
    if _is_int(day_or_year) and _is_int(month) and _is_int(day):
        try:
            value = date(day_or_year, month, day)  # type: ignore[arg-type]
        except ValueError:
            raise ValueError("Invalid Gregorian date") from None
    elif (
        isinstance(day_or_year, date) and not isinstance(day_or_year, datetime)
        and month is None and day is None
    ):
        value = day_or_year
    else:
        raise TypeError("Expected a datetime.date or integer year, month and day")
    _check_year(value.year)
    return _BY_DATE.get(value)


def is_holiday(day: date, /) -> bool:
    """Return whether the date is listed in the source data."""
    if not isinstance(day, date) or isinstance(day, datetime):
        raise TypeError("Expected a datetime.date")
    return get_holiday(day) is not None


def get_holidays(year: int, order: Literal["asc", "desc"] = "asc") -> tuple[Holiday, ...]:
    """Return holidays for a covered year in the requested date order."""
    _check_year(year)
    if not isinstance(order, str):
        raise TypeError("Expected asc or desc")
    if order not in ("asc", "desc"):
        raise ValueError("Expected asc or desc")
    holidays = _BY_YEAR[year]
    if order == "desc":
        return tuple(reversed(holidays))
    return tuple(holidays)


def get_holidays_for_month(
    year: int, month: int, order: Literal["asc", "desc"] = "asc"
) -> tuple[Holiday, ...]:
    """Return the month's holidays in the requested date order."""
    if not _is_int(month):
        raise TypeError("Expected an integer month")
    if not 1 <= month <= 12:
        raise ValueError("Expected a month from 1 to 12")
    return tuple(holiday for holiday in get_holidays(year, order) if holiday.date.month == month)
