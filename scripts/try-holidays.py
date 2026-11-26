#!/usr/bin/env python3
"""Run the same Japan Holidays API calls in Java, TypeScript, and Python."""

import os
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NODE = ROOT / "packages/node"
JAVA = ROOT / "packages/java/src/main"
DRIVERS = ROOT / "scripts/try-api"

sys.path.insert(0, str(ROOT / "packages/python/src"))
import japan_holidays

COMMANDS = {
    "year": (1, True, "YEAR [asc|desc]"),
    "month": (2, True, "YEAR MONTH [asc|desc]"),
    "day": (3, False, "YEAR MONTH DAY"),
    "is": (3, False, "YEAR MONTH DAY"),
}


def show_help():
    for operation, (_, _, syntax) in COMMANDS.items():
        print(f"  {operation} {syntax}")


def prepare(build):
    required = ("javac", "java", "node", "npm")
    executables = {command: shutil.which(command) for command in required}
    missing = [command for command, path in executables.items() if path is None]
    if missing:
        raise RuntimeError("必要なコマンドが見つかりません: " + ", ".join(missing))

    if not (NODE / "node_modules/typescript/bin/tsc").is_file():
        subprocess.run([executables["npm"], "ci"], cwd=NODE, check=True)
    node_build = build / "node"
    node_build.mkdir()
    (node_build / "package.json").write_text('{"type": "module"}\n', encoding="utf-8")
    subprocess.run(
        [executables["npm"], "run", "--silent", "build", "--", "--outDir", str(node_build)],
        cwd=NODE,
        check=True,
    )
    subprocess.run(
        [executables["javac"], "-encoding", "UTF-8", "-d", str(build),
         str(JAVA / "java/jp/kurashina/japanholidays/Holidays.java"),
         str(DRIVERS / "TryHolidays.java")],
        check=True,
    )
    return {
        "Java": [executables["java"], "-cp", os.pathsep.join(map(str, (build, JAVA / "resources"))), "TryHolidays"],
        "TypeScript": [executables["node"], str(DRIVERS / "try-holidays.mjs"), str(node_build / "index.js")],
    }


def parse(tokens):
    operation, *values = tokens
    if operation not in COMMANDS:
        raise ValueError(f"不明なコマンドです: {operation}")
    count, has_order, syntax = COMMANDS[operation]
    if len(values) not in (count, count + int(has_order)):
        raise ValueError(f"入力形式: {operation} {syntax}")
    try:
        numbers = [int(value) for value in values[:count]]
    except ValueError:
        raise ValueError("年・月・日は整数で入力してください") from None
    return operation, numbers, values[count:]


def run_python(operation, numbers, order):
    try:
        if operation == "day":
            holiday = japan_holidays.get_holiday(*numbers)
            return 0, format_holiday(holiday) if holiday is not None else "null"
        if operation == "is":
            return 0, str(japan_holidays.is_holiday(date(*numbers))).lower()
        lookup = japan_holidays.get_holidays if operation == "year" else japan_holidays.get_holidays_for_month
        holidays = lookup(*numbers, *order)
        return 0, "\n".join(format_holiday(holiday) for holiday in holidays)
    except ValueError as error:
        return 2, str(error)


def format_holiday(holiday):
    return f"{holiday.date}\t{holiday.name}\t{holiday.japanese_era_date}"


def compare(parsed, drivers):
    operation, numbers, order = parsed
    arguments = [operation, *map(str, numbers), *order]
    results = {}
    for language, command in drivers.items():
        completed = subprocess.run([*command, *arguments], capture_output=True, encoding="utf-8")
        results[language] = (
            completed.returncode, (completed.stdout or completed.stderr).rstrip("\n")
        )
    results["Python"] = run_python(operation, numbers, order)

    codes = {code for code, _ in results.values()}
    outputs = {output for _, output in results.values()}
    if codes == {0} and len(outputs) == 1:
        print(next(iter(outputs)) or "（空の一覧）")
        print("Java / TypeScript / Python の結果は一致しています。")
        return 0

    for language, (code, output) in results.items():
        print(f"[{language}] {'エラー: ' if code else ''}{output or '（空の一覧）'}")
    if codes == {2}:
        print("3言語ともエラーを返しました。")
        return 2
    print("3言語の結果を確認してください。")
    return 1


def main(args):
    if args in (["-h"], ["--help"]):
        print("年別・月別・日別の結果を3言語で比較します。引数なしで対話モードを開始します。")
        show_help()
        return 0
    try:
        parsed = parse(args) if args else None
        with tempfile.TemporaryDirectory(prefix="japan-holidays-try-") as directory:
            drivers = prepare(Path(directory))
            if parsed:
                return compare(parsed, drivers)
            print("Japan Holidays テスト環境。help で操作一覧、quit で終了します。")
            show_help()
            while True:
                try:
                    tokens = input("japan-holidays> ").split()
                except (EOFError, KeyboardInterrupt):
                    print()
                    return 0
                if not tokens:
                    continue
                if tokens == ["quit"]:
                    return 0
                if tokens == ["help"]:
                    show_help()
                    continue
                try:
                    compare(parse(tokens), drivers)
                except ValueError as error:
                    print(error)
    except (ValueError, RuntimeError, OSError, subprocess.CalledProcessError) as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
