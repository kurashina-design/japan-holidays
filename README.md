# Japan Holidays

[日本語](README.ja.md)

Lightweight Japanese public holiday libraries for Java, TypeScript, and Python, powered by official government data.

Japan Holidays is an open-source project by Kurashina Design, whose brand concept is
「暮らし + いいな」. Each library ships its data and works offline with zero runtime
dependencies.

## Installation and usage

Registry installation will be available after the initial release.

### Java 8+

Add this Maven dependency. To use a local build during development, run
`mvn -f packages/java/pom.xml install` first.

```xml
<dependency>
  <groupId>jp.kurashina</groupId>
  <artifactId>japan-holidays</artifactId>
  <version>1.0.0</version>
</dependency>
```

```java
import jp.kurashina.japanholidays.Holidays;
import java.time.LocalDate;

// Annual listing
Holidays.getHolidays(2026).forEach(holiday ->
    System.out.println(holiday.getDate() + " " + holiday.getName()));
Holidays.getHolidays(2026, Holidays.SortOrder.DESC);

// Monthly listing
Holidays.getHolidaysForMonth(2026, 5).forEach(holiday ->
    System.out.println(holiday.getDate() + " " + holiday.getName()));
Holidays.getHolidaysForMonth(2026, 5, Holidays.SortOrder.DESC);

// Holiday object
Holidays.getHoliday(2026, 11, 23).ifPresent(holiday ->
    System.out.println(holiday.getName() + " " + holiday.getJapaneseEraDate()));
Holidays.getHoliday(2026, 11, 24); // Optional.empty()
Holidays.isHoliday(LocalDate.of(2026, 11, 23)); // true
```

### Node.js 22+ (TypeScript and JavaScript)

Run `npm install @kurashina-design/japan-holidays` after release. For a local build, run
`npm ci` and `npm pack` in `packages/node`, then install the generated tarball.
The package is ESM and includes TypeScript declarations. CommonJS code can
load it with `require()` on Node.js 22.12 or later.

```ts
import { getHoliday, getHolidays, getHolidaysForMonth, isHoliday } from "@kurashina-design/japan-holidays";

console.table(getHolidays(2026));
getHolidays(2026, "desc");

console.table(getHolidaysForMonth(2026, 5));
getHolidaysForMonth(2026, 5, "desc");

console.log(getHoliday(2026, 11, 23)); // Holiday object
getHoliday(2026, 11, 24); // null
isHoliday("2026-11-23"); // true
```

### Python 3.9+

Run `pip install japan-holidays` after release, or `pip install ./packages/python`
from the development checkout.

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

## API behavior

| Operation | Java | TypeScript | Python |
| --- | --- | --- | --- |
| List a year's holidays | `getHolidays(year[, order])` | `getHolidays(year[, order])` | `get_holidays(year[, order])` |
| List a month's holidays | `getHolidaysForMonth(year, month[, order])` | `getHolidaysForMonth(year, month[, order])` | `get_holidays_for_month(year, month[, order])` |
| Get a day's holiday object | `getHoliday(LocalDate)` / `getHoliday(year, month, day)` | `getHoliday("YYYY-MM-DD")` / `getHoliday(year, month, day)` | `get_holiday(date)` / `get_holiday(year, month, day)` |
| Check whether the day is a holiday | `isHoliday(LocalDate)` | `isHoliday("YYYY-MM-DD")` | `is_holiday(date)` |

Year and month listings are read-only and default to ascending date order. Pass
`Holidays.SortOrder.ASC` or `Holidays.SortOrder.DESC` in Java, and `"asc"` or
`"desc"` in TypeScript and Python. The return types are `List<Holiday>`,
`readonly Holiday[]`, and `tuple[Holiday, ...]`, respectively. Months are
integers from 1 to 12. A covered month with no holidays returns an empty list
or tuple. Daily lookups return `Optional<Holiday>` in Java, `Holiday | null`
in TypeScript, and `Optional[Holiday]` in Python.

For an ordinary day in a covered year, the predicate returns false. The daily
lookup returns `Optional.empty()` in Java, `null` in TypeScript, and `None` in
Python.

Arguments of the wrong type raise `TypeError` in TypeScript and Python, such as
a `Date` object in TypeScript, or a string or `datetime` in Python. A `null`
argument in Java throws `NullPointerException`. Values of the right type that
are invalid, such as February 30, month 13, an unknown order, or a year outside
the coverage, raise `IllegalArgumentException` in Java, `RangeError` in
TypeScript, and `ValueError` in Python. Java date construction may throw before
calling Japan Holidays. Python's `get_holiday` takes positional arguments only.
Dates use the Gregorian calendar without local time zone conversion.

## Holiday objects

Annual, monthly, and daily lookups use the same read-only holiday object.

| Field | Java getter | TypeScript | Python |
| --- | --- | --- | --- |
| Official name | `getName()` → `String` | `name: string` | `name: str` |
| Gregorian date | `getDate()` → `LocalDate` | `date: string` (YYYY-MM-DD) | `date: datetime.date` |
| Japanese era date | `getJapaneseEraDate()` → `String` | `japaneseEraDate: string` | `japanese_era_date: str` |

For example, the JSON representation is:

```json
{
  "name": "元日",
  "date": "2026-01-01",
  "japaneseEraDate": "令和8年1月1日"
}
```

Python uses the key `japanese_era_date`. When serializing a Python date, use
`holiday.date.isoformat()`. Japanese era display covers Showa, Heisei, and
Reiwa within the bundled dataset and uses 元年 for the first year. It is
derived display information. Holiday names and dates come from the official CSV.
[Heisei transition](https://www.archives.go.jp/exhibition/digital/gozaii/history.html) ·
[Reiwa transition](https://eco.mtk.nao.ac.jp/koyomi/topics/html/topics2020_2.html)

Daily lookup results now contain an object. To retrieve the name from an
existing call, access `name` (Java `getName()`) on the returned holiday.

Japanese era input for annual, monthly, and daily searches is deferred for
the initial release. Searches accept Gregorian dates, and results include
the Japanese era display date. Era-based search may be reconsidered when
concrete use cases justify its input rules and handling of era transitions.

## Try the APIs locally

Run `python3 scripts/try-holidays.py` from the repository root to compare
Java, TypeScript, and Python interactively. The runner requires JDK 8+,
Node.js 22+, npm, and Python 3.9+. It runs `npm ci` if the TypeScript
build dependency is missing.

Try `year 2026`, `month 2026 5 desc`, `day 2026 11 23`, or
`is 2026 11 23`. Type `help` for command syntax and `quit` to exit.
The display uses `null` for an absent holiday object in all three languages.
To run a single query, use `python3 scripts/try-holidays.py month 2026 5 desc`.

## Data and license

The initial snapshot covers calendar years **1955–2027**. The current
coverage, retrieval timestamp, original CSV SHA-256, and first and last
holiday dates are recorded in [data/metadata.json](data/metadata.json).
Coverage includes the full calendar years listed by the source.

The sole holiday data source is the Cabinet Office, Government of Japan.
Japan Holidays converts the character encoding and date format, sorts and
repacks the records, and retains the official names, including names
such as 休日. Data reuse follows the Cabinet Office website terms and
Public Data License 1.0. Source code is [MIT-licensed](LICENSE).
[Cabinet Office holiday page](https://www8.cao.go.jp/chosei/shukujitsu/gaiyou.html) ·
[Source CSV](https://www8.cao.go.jp/chosei/shukujitsu/syukujitsu.csv) ·
[Attribution and terms](NOTICE)

## Updating data and contributing

The weekly GitHub Actions job compares the official CSV, regenerates data
if needed, runs the verification workflow, and opens a PR in the same
repository when verification passes. It can also be run from the Actions
tab on the default branch. For local updates and tests:

```sh
python3 scripts/update-holidays.py
python3 scripts/update-holidays.py --check
python3 -m unittest discover -s tests
mvn -f packages/java/pom.xml verify
(cd packages/node && npm ci && npm run typecheck && npm test)
PYTHONPATH=packages/python/src python3 -m unittest discover -s packages/python/tests
```

Use `--csv path/to/syukujitsu.csv` to normalize an already downloaded official
CSV. The script uses its filesystem modification time when recording a new
snapshot via this option. Submit changes with relevant tests. Put shared
holiday behavior cases in [tests/fixtures](tests/fixtures) and regenerate
the bundled files through the update script.

The PR job requires the repository setting **Allow GitHub Actions to create
and approve pull requests**. The update workflow runs verification before
creating the PR. The separate checks on a bot-created PR may require a
repository member with write access to approve their run.
Package publication is a manual release task.
See [CONTRIBUTING.md](CONTRIBUTING.md) for how to propose changes and the
license terms for contributions, [CHANGELOG.md](CHANGELOG.md) for the
changes in each release, and [SECURITY.md](SECURITY.md) for reporting a
vulnerability.

## Website

The [site](site) directory holds the English and Japanese website and
documentation, built as a static site with Nuxt, Nuxt UI, and Nuxt Content.
Its demo imports the Node.js package source, so it always uses the bundled
data. Update the website documentation together with this README. It requires
Node.js 22.12 or later.

```sh
cd site
npm ci
npm run dev       # http://localhost:3000
npx nuxt generate # static files in .output/public
```

The site is published at <https://japan-holidays.kurashina.jp/> on GitHub Pages by the Pages workflow on
each push to `main` that changes the site, the data, or the Node.js source.
It is skipped while the repository is private. To serve a build under a
sub-path instead, set `NUXT_APP_BASE_URL`, such as `/japan-holidays/`, when
generating.

The Kurashina Design logo files in `site/public/brand` are unchanged copies of
the official files. They are not covered by the MIT License. Use them only as
the [Kurashina Design brand policy](https://github.com/kurashina-design/.github/blob/main/BRAND.md)
allows.
