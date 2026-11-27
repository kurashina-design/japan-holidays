# Changelog

[日本語](CHANGELOG.ja.md)

All notable changes to Japan Holidays are recorded here. The Java, Node.js,
and Python packages are released together under the same version number.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and versions follow [Semantic Versioning](https://semver.org/):

- **Major** — changes that break the API.
- **Minor** — new features and holiday data updates, such as a newly announced
  year or a change to a published holiday. Data updates state which years and
  holidays changed.
- **Patch** — bug fixes in code, packaging, or documentation that do not change
  the holiday data.

## [1.0.0] - Unreleased

The first release.

### Added

- Libraries for Java 8+ (`jp.kurashina:japan-holidays`), Node.js 22+
  (`@kurashina-design/japan-holidays`), and Python 3.9+ (`japan-holidays`)
  with the same API in each language.
- List a year's or a month's holidays in ascending or descending order, get a
  day's holiday, and check whether a date is a holiday.
- A read-only holiday object with the official name, the Gregorian date, and
  the Japanese era date, such as 令和8年1月1日.
- Holiday data for 1955–2027 from the Cabinet Office CSV (SHA-256
  `cec37a743c96995cdb9cb52b685c9003634682a9b0e1a640a6b9b96881fe964a`,
  retrieved 2026-11-17), bundled in each package for offline use with no
  runtime dependencies.
- A website with English and Japanese documentation at
  <https://japan-holidays.kurashina.jp/>.

[1.0.0]: https://github.com/kurashina-design/japan-holidays/releases/tag/v1.0.0
