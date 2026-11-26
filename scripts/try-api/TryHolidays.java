import jp.kurashina.japanholidays.Holidays;

import java.io.OutputStreamWriter;
import java.io.PrintWriter;
import java.nio.charset.StandardCharsets;
import java.time.DateTimeException;
import java.time.LocalDate;

public final class TryHolidays {
    public static void main(String[] args) {
        PrintWriter out = new PrintWriter(new OutputStreamWriter(System.out, StandardCharsets.UTF_8), true);
        try {
            int year = Integer.parseInt(args[1]);
            switch (args[0]) {
                case "year":
                    print(out, args.length == 2
                            ? Holidays.getHolidays(year)
                            : Holidays.getHolidays(year, order(args[2])));
                    break;
                case "month":
                    int month = Integer.parseInt(args[2]);
                    print(out, args.length == 3
                            ? Holidays.getHolidaysForMonth(year, month)
                            : Holidays.getHolidaysForMonth(year, month, order(args[3])));
                    break;
                case "day":
                    out.println(Holidays.getHoliday(year, Integer.parseInt(args[2]), Integer.parseInt(args[3]))
                            .map(TryHolidays::format)
                            .orElse("null"));
                    break;
                case "is":
                    out.println(Holidays.isHoliday(LocalDate.of(year, Integer.parseInt(args[2]), Integer.parseInt(args[3]))));
                    break;
                default:
                    throw new IllegalArgumentException("Unknown operation: " + args[0]);
            }
        } catch (IllegalArgumentException | DateTimeException error) {
            out.println(error.getMessage());
            System.exit(2);
        }
    }

    private static Holidays.SortOrder order(String value) {
        if (value.equals("asc")) {
            return Holidays.SortOrder.ASC;
        }
        if (value.equals("desc")) {
            return Holidays.SortOrder.DESC;
        }
        throw new IllegalArgumentException("Expected asc or desc");
    }

    private static void print(PrintWriter out, Iterable<Holidays.Holiday> holidays) {
        for (Holidays.Holiday holiday : holidays) {
            out.println(format(holiday));
        }
    }

    private static String format(Holidays.Holiday holiday) {
        return holiday.getDate() + "\t" + holiday.getName() + "\t" + holiday.getJapaneseEraDate();
    }
}
