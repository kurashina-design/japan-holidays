# Japan Holidays

Japanese public holiday lookups for Python 3.9+ using bundled Cabinet Office data.

```python
from datetime import date

from japan_holidays import get_holiday, get_holidays, get_holidays_for_month, is_holiday

for holiday in get_holidays(2026):
    print(holiday.date, holiday.name, holiday.japanese_era_date)
get_holidays(2026, order="desc")

for holiday in get_holidays_for_month(2026, 5):
    print(holiday.date, holiday.name, holiday.japanese_era_date)
get_holidays_for_month(2026, 5, order="desc")

holiday = get_holiday(2026, 11, 23)
if holiday is not None:
    print(holiday.name, holiday.date, holiday.japanese_era_date)
get_holiday(2026, 11, 24)  # None
is_holiday(date(2026, 11, 23))  # True
```

Year and month listings default to ascending date order and accept order="desc".
Daily lookups return a Holiday object. A covered day without a holiday returns None.
`get_holiday` takes a `datetime.date` or the integer year, month, and day as
positional arguments. Arguments of the wrong type, such as a string or a
`datetime`, raise TypeError. Invalid dates, months, orders, and uncovered years
raise ValueError.

Holiday objects contain `name`, `date` (datetime.date), and `japanese_era_date`
(for example, 令和8年1月1日). Use `holiday.date.isoformat()` for JSON dates.
Era year one is displayed as 元年.

See the [documentation](https://japan-holidays.kurashina.jp/) and the
[source repository](https://github.com/kurashina-design/japan-holidays), and
the included `NOTICE` for the data source and terms.
