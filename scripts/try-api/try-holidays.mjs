import { pathToFileURL } from "node:url";

const [entrypoint, operation, year, ...args] = process.argv.slice(2);
const { getHoliday, getHolidays, getHolidaysForMonth, isHoliday } = await import(pathToFileURL(entrypoint));

try {
  switch (operation) {
    case "year":
      print(getHolidays(Number(year), args[0]));
      break;
    case "month":
      print(getHolidaysForMonth(Number(year), Number(args[0]), args[1]));
      break;
    case "day":
      const holiday = getHoliday(Number(year), Number(args[0]), Number(args[1]));
      if (holiday === null) {
        console.log("null");
      } else {
        print([holiday]);
      }
      break;
    case "is":
      console.log(isHoliday([year.padStart(4, "0"), ...args.map(part => part.padStart(2, "0"))].join("-")));
      break;
    default:
      throw new Error(`Unknown operation: ${operation}`);
  }
} catch (error) {
  if (!(error instanceof RangeError)) {
    throw error;
  }
  console.log(error.message);
  process.exitCode = 2;
}

function print(holidays) {
  for (const holiday of holidays) {
    console.log(`${holiday.date}\t${holiday.name}\t${holiday.japaneseEraDate}`);
  }
}
