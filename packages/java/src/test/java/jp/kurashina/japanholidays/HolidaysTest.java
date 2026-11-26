package jp.kurashina.japanholidays;

import org.junit.Test;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.time.LocalDate;
import java.time.format.DateTimeParseException;
import java.util.Collections;
import java.util.List;
import java.util.Optional;
import java.util.stream.Collectors;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertThrows;
import static org.junit.Assert.assertTrue;

public class HolidaysTest {
    private static List<String> fixture(String name) throws IOException {
        try (BufferedReader reader = new BufferedReader(new InputStreamReader(
                HolidaysTest.class.getResourceAsStream("/" + name + ".tsv"), StandardCharsets.UTF_8))) {
            return reader.lines().collect(Collectors.toList());
        }
    }

    @Test
    public void sharedCases() throws IOException {
        for (String line : fixture("cases")) {
            String[] row = line.split("\t");
            switch (row[0]) {
                case "lookup":
                    LocalDate date = LocalDate.parse(row[1]);
                    Optional<String> expected = row[2].equals("-") ? Optional.empty() : Optional.of(row[2]);
                    Optional<Holidays.Holiday> holiday = Holidays.getHoliday(date);
                    assertEquals(line, expected, holiday.map(Holidays.Holiday::getName));
                    assertEquals(line, expected.map(name -> date), holiday.map(Holidays.Holiday::getDate));
                    assertEquals(line, holiday, Holidays.getHoliday(date.getYear(), date.getMonthValue(), date.getDayOfMonth()));
                    assertEquals(line, expected.isPresent(), Holidays.isHoliday(date));
                    break;
                case "date-error":
                    assertDateError(line, () -> Holidays.getHoliday(LocalDate.parse(row[1])));
                    assertDateError(line, () -> Holidays.isHoliday(LocalDate.parse(row[1])));
                    break;
                case "year-error":
                    assertThrows(line, IllegalArgumentException.class,
                            () -> Holidays.getHolidays(Integer.parseInt(row[1])));
                    break;
                default:
                    throw new AssertionError(line);
            }
        }
    }

    private static void assertDateError(String line, Runnable call) {
        RuntimeException error = assertThrows(line, RuntimeException.class, call::run);
        assertTrue(line, error instanceof IllegalArgumentException || error instanceof DateTimeParseException);
    }

    @Test
    public void annualListing() throws IOException {
        List<Holidays.Holiday> holidays = Holidays.getHolidays(1955);
        List<String> expected = fixture("annual-1955");
        assertEquals(expected, rows(holidays));
        assertEquals(expected, rows(Holidays.getHolidays(1955, Holidays.SortOrder.ASC)));
        Collections.reverse(expected);
        assertEquals(expected, rows(Holidays.getHolidays(1955, Holidays.SortOrder.DESC)));
        assertThrows(UnsupportedOperationException.class, () -> holidays.clear());
    }

    @Test
    public void monthlyListing() throws IOException {
        List<String> may = fixture("annual-1955").stream()
                .filter(row -> row.startsWith("1955-05-")).collect(Collectors.toList());
        List<Holidays.Holiday> holidays = Holidays.getHolidaysForMonth(1955, 5);
        assertEquals(may, rows(holidays));
        assertEquals(may, rows(Holidays.getHolidaysForMonth(1955, 5, Holidays.SortOrder.ASC)));
        Collections.reverse(may);
        assertEquals(may, rows(Holidays.getHolidaysForMonth(1955, 5, Holidays.SortOrder.DESC)));
        assertTrue(Holidays.getHolidaysForMonth(1955, 2).isEmpty());
        assertThrows(UnsupportedOperationException.class, () -> holidays.clear());
    }

    private static List<String> rows(List<Holidays.Holiday> holidays) {
        return holidays.stream()
                .map(holiday -> holiday.getDate() + "\t" + holiday.getName()).collect(Collectors.toList());
    }

    @Test
    public void holidayObjectsAtEraChanges() throws IOException {
        for (String line : fixture("holiday-objects")) {
            String[] row = line.split("\t");
            LocalDate date = LocalDate.parse(row[0]);
            Holidays.Holiday holiday = Holidays.getHoliday(date).get();
            assertEquals(line, row[1], holiday.getName());
            assertEquals(line, date, holiday.getDate());
            assertEquals(line, row[2], holiday.getJapaneseEraDate());
            assertTrue(Holidays.getHolidays(date.getYear()).contains(holiday));
            assertTrue(Holidays.getHolidaysForMonth(date.getYear(), date.getMonthValue()).contains(holiday));
        }
    }

    @Test
    public void rejectsInvalidListingAndDateArguments() {
        assertThrows(IllegalArgumentException.class, () -> Holidays.getHolidaysForMonth(1955, 0));
        assertThrows(IllegalArgumentException.class, () -> Holidays.getHolidaysForMonth(1955, 13));
        assertThrows(IllegalArgumentException.class, () -> Holidays.getHolidaysForMonth(9999, 5));
        assertThrows(IllegalArgumentException.class, () -> Holidays.getHoliday(2026, 2, 29));
        assertThrows(IllegalArgumentException.class, () -> Holidays.getHoliday(9999, 1, 1));
    }

    @Test
    public void holidayHasReadableString() {
        assertEquals("Holiday[date=2026-11-23, name=勤労感謝の日, japaneseEraDate=令和8年11月23日]",
                Holidays.getHoliday(2026, 11, 23).get().toString());
    }

    @Test
    public void rejectsNullArguments() {
        assertThrows(NullPointerException.class, () -> Holidays.getHoliday(null));
        assertThrows(NullPointerException.class, () -> Holidays.isHoliday(null));
        assertThrows(NullPointerException.class, () -> Holidays.getHolidays(1955, null));
        assertThrows(NullPointerException.class, () -> Holidays.getHolidaysForMonth(1955, 5, null));
    }
}
