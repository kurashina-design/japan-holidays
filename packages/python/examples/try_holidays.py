"""各変数を print() したり、日付を変更したりしてAPIを試せます。

リポジトリ直下で実行
    PYTHONPATH=packages/python/src python3 packages/python/examples/try_holidays.py
"""

from datetime import date

from japan_holidays import (
    get_holiday,
    get_holidays,
    get_holidays_for_month,
    is_holiday,
)

# 各祝日は date（日付型）、name（公式名称）、japanese_era_date（和暦文字列）を持ちます。
year = 2026
year_holidays = get_holidays(year)
year_holidays_ascending = get_holidays(year, order="asc")
year_holidays_descending = get_holidays(year, order="desc")

# 月別一覧。祝日がない月は空のタプルになります。
month = 5
month_holidays = get_holidays_for_month(year, month)
month_holidays_ascending = get_holidays_for_month(year, month, order="asc")
month_holidays_descending = get_holidays_for_month(year, month, order="desc")
empty_month_holidays = get_holidays_for_month(year, 6)

# 指定日の祝日オブジェクト。年・月・日の整数、または datetime.date を渡せます。
holiday = get_holiday(year, 1, 1)
holiday_from_date = get_holiday(date(year, 11, 23))
holiday_name = holiday.name  # "勤労感謝の日"
holiday_iso_date = holiday.date.isoformat()  # "2026-11-23"
holiday_japanese_era_date = holiday.japanese_era_date  # "令和8年11月23日"
ordinary_day_name = get_holiday(year, 11, 24)  # None

# JSON用に日付をISO文字列へ変換した例。
holiday_response = {
    "name": holiday.name,
    "date": holiday.date.isoformat(),
    "japanese_era_date": holiday.japanese_era_date,
}

# 祝日判定。datetime.date を渡します。
holiday_result = is_holiday(date(year, 11, 23))  # True
ordinary_day_result = is_holiday(date(year, 11, 24))  # False

# この下に自由に print() を追加してください。

month_holidays = get_holidays_for_month(2027, 1, order="desc")
print(month_holidays)

