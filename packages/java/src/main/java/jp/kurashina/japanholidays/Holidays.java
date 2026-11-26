package jp.kurashina.japanholidays;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.time.DateTimeException;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;

/** Japanese public holidays from the Cabinet Office CSV. */
public final class Holidays {
    private static final Map<LocalDate, Holiday> BY_DATE = new HashMap<>();
    private static final Map<Integer, List<Holiday>> BY_YEAR = new HashMap<>();
    private static final int START_YEAR;
    private static final int END_YEAR;

    static {
        InputStream resource = Holidays.class.getResourceAsStream("holidays.tsv");
        if (resource == null) {
            throw new IllegalStateException("Missing bundled holidays.tsv");
        }
        try (BufferedReader reader = new BufferedReader(new InputStreamReader(resource, StandardCharsets.UTF_8))) {
            String[] coverage = reader.readLine().split("\t", 2);
            START_YEAR = Integer.parseInt(coverage[0]);
            END_YEAR = Integer.parseInt(coverage[1]);
            String line;
            while ((line = reader.readLine()) != null) {
                String[] row = line.split("\t", 2);
                LocalDate date = LocalDate.parse(row[0]);
                String name = row[1];
                Holiday holiday = new Holiday(date, name);
                BY_DATE.put(date, holiday);
                BY_YEAR.computeIfAbsent(date.getYear(), year -> new ArrayList<>())
                        .add(holiday);
            }
            BY_YEAR.replaceAll((year, holidays) -> Collections.unmodifiableList(holidays));
        } catch (IOException error) {
            throw new ExceptionInInitializerError(error);
        }
    }

    private Holidays() {
    }

    /**
     * Return whether a covered date is listed in the source data.
     *
     * @param date the date to test
     * @return {@code true} when the date is a holiday
     */
    public static boolean isHoliday(LocalDate date) {
        return getHoliday(date).isPresent();
    }

    /**
     * Return a holiday object, or an empty Optional for an ordinary day.
     *
     * @param date the covered date to look up
     * @return the holiday object, or an empty Optional
     * @throws NullPointerException if {@code date} is null
     * @throws IllegalArgumentException if the year is outside the bundled coverage
     */
    public static Optional<Holiday> getHoliday(LocalDate date) {
        Objects.requireNonNull(date, "date");
        checkYear(date.getYear());
        return Optional.ofNullable(BY_DATE.get(date));
    }

    /**
     * Return the holiday object for a year, month and day.
     *
     * @param year the Gregorian year
     * @param month the month from 1 to 12
     * @param day the day of the month
     * @return the holiday object, or an empty Optional
     */
    public static Optional<Holiday> getHoliday(int year, int month, int day) {
        LocalDate date;
        try {
            date = LocalDate.of(year, month, day);
        } catch (DateTimeException error) {
            throw new IllegalArgumentException("Invalid Gregorian date", error);
        }
        return getHoliday(date);
    }

    /**
     * Return an unmodifiable list of holidays in ascending date order.
     *
     * @param year a covered Gregorian year
     * @return the year's holidays
     */
    public static List<Holiday> getHolidays(int year) {
        return getHolidays(year, SortOrder.ASC);
    }

    /**
     * Return an unmodifiable list of holidays in the requested date order.
     *
     * @param year a covered Gregorian year
     * @param order the requested date order
     * @return the year's holidays
     * @throws NullPointerException if {@code order} is null
     * @throws IllegalArgumentException if the year is outside the bundled coverage
     */
    public static List<Holiday> getHolidays(int year, SortOrder order) {
        Objects.requireNonNull(order, "order");
        checkYear(year);
        List<Holiday> holidays = BY_YEAR.get(year);
        if (order == SortOrder.ASC) {
            return holidays;
        }
        List<Holiday> reversed = new ArrayList<>(holidays);
        Collections.reverse(reversed);
        return Collections.unmodifiableList(reversed);
    }

    /**
     * Return an unmodifiable list of the month's holidays in ascending date order.
     *
     * @param year a covered Gregorian year
     * @param month the month from 1 to 12
     * @return the month's holidays
     */
    public static List<Holiday> getHolidaysForMonth(int year, int month) {
        return getHolidaysForMonth(year, month, SortOrder.ASC);
    }

    /**
     * Return an unmodifiable list of the month's holidays in the requested date order.
     *
     * @param year a covered Gregorian year
     * @param month the month from 1 to 12
     * @param order the requested date order
     * @return the month's holidays
     * @throws NullPointerException if {@code order} is null
     * @throws IllegalArgumentException if the month or year is invalid or outside the bundled coverage
     */
    public static List<Holiday> getHolidaysForMonth(int year, int month, SortOrder order) {
        Objects.requireNonNull(order, "order");
        if (month < 1 || month > 12) {
            throw new IllegalArgumentException("Expected a month from 1 to 12");
        }
        List<Holiday> holidays = new ArrayList<>();
        for (Holiday holiday : getHolidays(year, order)) {
            if (holiday.getDate().getMonthValue() == month) {
                holidays.add(holiday);
            }
        }
        return Collections.unmodifiableList(holidays);
    }

    /** Date order for an annual holiday list. */
    public enum SortOrder {
        /** Ascending date order. */
        ASC,
        /** Descending date order. */
        DESC
    }

    private static void checkYear(int year) {
        if (year < 1 || year > 9999) {
            throw new IllegalArgumentException("Expected a Gregorian year from 1 to 9999");
        }
        if (year < START_YEAR || year > END_YEAR) {
            throw new IllegalArgumentException(
                    "Year " + year + " is outside holiday coverage (" + START_YEAR + "–" + END_YEAR + ")");
        }
    }

    /** An official holiday with its Gregorian date and Japanese era display. */
    public static final class Holiday {
        private final LocalDate date;
        private final String name;
        private final String japaneseEraDate;

        private Holiday(LocalDate date, String name) {
            this.date = date;
            this.name = name;
            this.japaneseEraDate = formatJapaneseEraDate(date);
        }

        /**
         * Return the holiday date.
         *
         * @return the holiday date
         */
        public LocalDate getDate() {
            return date;
        }

        /**
         * Return the official holiday name.
         *
         * @return the official holiday name
         */
        public String getName() {
            return name;
        }

        /**
         * Return the Japanese era date using 元 for the first year.
         *
         * @return the Japanese era display date
         */
        public String getJapaneseEraDate() {
            return japaneseEraDate;
        }

        private static String formatJapaneseEraDate(LocalDate date) {
            String era = "昭和";
            int offset = 1925;
            if (!date.isBefore(LocalDate.of(2019, 5, 1))) {
                era = "令和";
                offset = 2018;
            } else if (!date.isBefore(LocalDate.of(1989, 1, 8))) {
                era = "平成";
                offset = 1988;
            }
            int year = date.getYear() - offset;
            String eraYear = year == 1 ? "元" : Integer.toString(year);
            return era + eraYear + "年" + date.getMonthValue() + "月" + date.getDayOfMonth() + "日";
        }

        @Override
        public boolean equals(Object other) {
            if (!(other instanceof Holiday)) {
                return false;
            }
            Holiday holiday = (Holiday) other;
            return date.equals(holiday.date) && name.equals(holiday.name);
        }

        @Override
        public int hashCode() {
            return 31 * date.hashCode() + name.hashCode();
        }

        /**
         * Return a readable representation for logging and debugging.
         *
         * @return the date, name and Japanese era date
         */
        @Override
        public String toString() {
            return "Holiday[date=" + date + ", name=" + name + ", japaneseEraDate=" + japaneseEraDate + "]";
        }
    }
}
