import { endYear, rows, startYear } from "./holidays-data.js";

export interface Holiday {
  readonly name: string;
  readonly date: string;
  readonly japaneseEraDate: string;
}

function japaneseEraDate(date: string): string {
  let era = "昭和";
  let offset = 1925;
  if (date >= "2019-05-01") {
    era = "令和";
    offset = 2018;
  } else if (date >= "1989-01-08") {
    era = "平成";
    offset = 1988;
  }
  const year = Number(date.slice(0, 4)) - offset;
  return `${era}${year === 1 ? "元" : year}年${Number(date.slice(5, 7))}月${Number(date.slice(8, 10))}日`;
}

const holidaysByDate = new Map<string, Holiday>();
const holidaysByYear = new Map<number, Holiday[]>();
for (const [date, name] of rows) {
  const holiday = Object.freeze({ name, date, japaneseEraDate: japaneseEraDate(date) });
  holidaysByDate.set(date, holiday);
  const year = Number(date.slice(0, 4));
  let holidays = holidaysByYear.get(year);
  if (holidays === undefined) {
    holidays = [];
    holidaysByYear.set(year, holidays);
  }
  holidays.push(holiday);
}

function checkYear(year: number): void {
  if (typeof year !== "number") {
    throw new TypeError("Expected a year number");
  }
  if (!Number.isInteger(year) || year < 1 || year > 9999) {
    throw new RangeError("Expected a Gregorian year from 1 to 9999");
  }
  if (year < startYear || year > endYear) {
    throw new RangeError(`Year ${year} is outside holiday coverage (${startYear}–${endYear})`);
  }
}

export function getHoliday(date: string): Holiday | null;
export function getHoliday(year: number, month: number, day: number): Holiday | null;
export function getHoliday(dateOrYear: string | number, month?: number, day?: number): Holiday | null {
  let date: string;
  if (typeof dateOrYear === "number" && typeof month === "number" && typeof day === "number") {
    if (![dateOrYear, month, day].every(Number.isInteger)) {
      throw new RangeError("Invalid Gregorian date");
    }
    const parts = [String(dateOrYear).padStart(4, "0"), String(month).padStart(2, "0"), String(day).padStart(2, "0")];
    date = parts.join("-");
  } else if (typeof dateOrYear === "string" && month === undefined && day === undefined) {
    date = dateOrYear;
  } else {
    throw new TypeError("Expected a YYYY-MM-DD string or year, month and day numbers");
  }
  if (date.length !== 10 || !/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(date)) {
    throw new RangeError("Expected YYYY-MM-DD or integer year, month and day");
  }
  const year = Number(date.slice(0, 4));
  const monthNumber = Number(date.slice(5, 7));
  const dayNumber = Number(date.slice(8, 10));
  const leap = year % 4 === 0 && (year % 100 !== 0 || year % 400 === 0);
  const daysInMonth = [31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  if (year === 0 || monthNumber < 1 || monthNumber > 12 ||
      dayNumber < 1 || dayNumber > daysInMonth[monthNumber - 1]) {
    throw new RangeError(`Invalid Gregorian date: ${date}`);
  }
  checkYear(year);
  return holidaysByDate.get(date) ?? null;
}

export function isHoliday(date: string): boolean {
  return getHoliday(date) !== null;
}

export type SortOrder = "asc" | "desc";

export function getHolidays(year: number, order: SortOrder = "asc"): readonly Holiday[] {
  checkYear(year);
  if (typeof order !== "string") {
    throw new TypeError("Expected asc or desc");
  }
  if (order !== "asc" && order !== "desc") {
    throw new RangeError("Expected asc or desc");
  }
  const holidays = holidaysByYear.get(year)!.slice();
  if (order === "desc") {
    holidays.reverse();
  }
  return Object.freeze(holidays);
}

export function getHolidaysForMonth(
  year: number,
  month: number,
  order: SortOrder = "asc",
): readonly Holiday[] {
  if (typeof month !== "number") {
    throw new TypeError("Expected a month number");
  }
  if (!Number.isInteger(month) || month < 1 || month > 12) {
    throw new RangeError("Expected a month from 1 to 12");
  }
  return Object.freeze(getHolidays(year, order).filter(holiday => Number(holiday.date.slice(5, 7)) === month));
}
