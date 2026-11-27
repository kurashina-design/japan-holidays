import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { test } from "node:test";
import { getHoliday, getHolidays, getHolidaysForMonth, isHoliday } from "@kurashina-design/japan-holidays";

function fixture(name) {
  const path = new URL(`../../../tests/fixtures/${name}.tsv`, import.meta.url);
  return readFileSync(path, "utf8").trimEnd().split("\n").map(line => line.split("\t"));
}

for (const [operation, input, expected] of fixture("cases")) {
  test(`${operation} ${input}`, () => {
    if (operation === "lookup") {
      const name = expected === "-" ? null : expected;
      const holiday = getHoliday(input);
      assert.equal(holiday?.name ?? null, name);
      assert.equal(holiday?.date ?? null, name === null ? null : input);
      assert.deepEqual(getHoliday(...input.split("-").map(Number)), holiday);
      assert.equal(isHoliday(input), expected !== "-");
    } else if (operation === "date-error") {
      assert.throws(() => getHoliday(input), RangeError);
      assert.throws(() => isHoliday(input), RangeError);
    } else {
      assert.equal(operation, "year-error");
      assert.throws(() => getHolidays(Number(input)), RangeError);
    }
  });
}

test("annual listing contains all expected dates and protects its entries", () => {
  const holidays = getHolidays(1955);
  const expected = fixture("annual-1955").map(([date, name]) => ({ date, name }));
  assert.deepEqual(holidays.map(({ date, name }) => ({ date, name })), expected);
  assert.deepEqual(getHolidays(1955, "asc"), holidays);
  assert.deepEqual(getHolidays(1955, "desc"), holidays.slice().reverse());
  assert.throws(() => holidays.pop(), TypeError);
  assert.throws(() => { holidays[0].name = "changed"; }, TypeError);
  assert.throws(() => { holidays[0].japaneseEraDate = "changed"; }, TypeError);
});

test("monthly listing filters and orders the shared annual fixture", () => {
  const may = fixture("annual-1955").filter(([date]) => date.startsWith("1955-05-"))
    .map(([date, name]) => ({ date, name }));
  const holidays = getHolidaysForMonth(1955, 5);
  assert.deepEqual(holidays.map(({ date, name }) => ({ date, name })), may);
  assert.deepEqual(getHolidaysForMonth(1955, 5, "asc"), holidays);
  assert.deepEqual(getHolidaysForMonth(1955, 5, "desc"), holidays.slice().reverse());
  assert.deepEqual(getHolidaysForMonth(1955, 2), []);
  assert.throws(() => getHolidaysForMonth(1955, 5).pop(), TypeError);
  assert.throws(() => getHolidaysForMonth(9999, 5), RangeError);
});

test("holiday objects agree across daily, monthly and annual lookups at era changes", () => {
  for (const [date, name, japaneseEraDate] of fixture("holiday-objects")) {
    const holiday = getHoliday(date);
    assert.deepEqual(holiday, { name, date, japaneseEraDate });
    assert.ok(Object.isFrozen(holiday));
    const [year, month] = date.split("-").map(Number);
    assert.deepEqual(getHolidays(year).find(item => item.date === date), holiday);
    assert.deepEqual(getHolidaysForMonth(year, month).find(item => item.date === date), holiday);
  }
});

test("invalid JavaScript values", () => {
  for (const year of ["2026", true, null, undefined]) {
    assert.throws(() => getHolidays(year), TypeError);
  }
  for (const year of [2026.5, NaN, Infinity]) {
    assert.throws(() => getHolidays(year), RangeError);
  }
  for (const args of [[null], [new Date()], [2026, 11], [2026, "11", 23], ["2026-11-23", 1]]) {
    assert.throws(() => getHoliday(...args), TypeError);
  }
  assert.throws(() => getHoliday("2026-01-01\n"), RangeError);
  assert.throws(() => getHolidaysForMonth(1955, "5"), TypeError);
  for (const month of [0, 13, 1.5]) {
    assert.throws(() => getHolidaysForMonth(1955, month), RangeError);
  }
  assert.throws(() => getHolidays(1955, 1), TypeError);
  assert.throws(() => getHolidays(1955, "other"), RangeError);
  assert.throws(() => getHolidaysForMonth(1955, 5, "other"), RangeError);
  assert.throws(() => getHoliday(2026, 2, 29), RangeError);
  assert.throws(() => getHoliday(9999, 1, 1), RangeError);
});

test("CommonJS require loads the same API", () => {
  const required = createRequire(import.meta.url)("@kurashina-design/japan-holidays");
  assert.equal(required.getHoliday, getHoliday);
  assert.equal(required.getHoliday("2026-11-23").name, "勤労感謝の日");
});
