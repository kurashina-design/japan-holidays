# Japan Holidays

Japanese public holiday lookups for Node.js 22+ using bundled Cabinet Office data.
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

Year and month listings default to ascending date order and accept "desc".
Daily lookups return a Holiday object. A covered day without a holiday returns null.
Arguments of the wrong type throw TypeError. Invalid dates, months, orders, and
uncovered years throw RangeError.

Holiday objects contain `name`, `date` (YYYY-MM-DD), and `japaneseEraDate`
(for example, 令和8年1月1日). Era year one is displayed as 元年.

See the [documentation](https://japan-holidays.kurashina.jp/) and the
[source repository](https://github.com/kurashina-design/japan-holidays), and
the included `NOTICE` for the data source and terms.
