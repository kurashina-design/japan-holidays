# Japan Holidays

[English](README.md)

Japan Holidaysは、内閣府の公式データに基づいて日本の祝日・休日を取得できる軽量ライブラリです。「暮らし + いいな」をブランドコンセプトとするKurashina Designが開発しています。3言語ともデータを同梱し、実行時の外部依存やネットワーク通信はありません。

## インストールと使い方

レジストリからのインストールは、初回のパッケージ公開後に利用できます。

### Java 8以上

Maven座標は `jp.kurashina:japan-holidays:1.0.0` です。[Mavenの依存関係設定例](README.md#java-8)を参照してください。開発中に利用する場合は、先に `mvn -f packages/java/pom.xml install` でローカルリポジトリに登録します。

```java
import jp.kurashina.japanholidays.Holidays;
import java.time.LocalDate;

// 年別一覧
Holidays.getHolidays(2026).forEach(holiday ->
    System.out.println(holiday.getDate() + " " + holiday.getName()));
Holidays.getHolidays(2026, Holidays.SortOrder.DESC);

// 月別一覧
Holidays.getHolidaysForMonth(2026, 5).forEach(holiday ->
    System.out.println(holiday.getDate() + " " + holiday.getName()));
Holidays.getHolidaysForMonth(2026, 5, Holidays.SortOrder.DESC);

// 指定日の祝日オブジェクト
Holidays.getHoliday(2026, 11, 23).ifPresent(holiday ->
    System.out.println(holiday.getName() + " " + holiday.getJapaneseEraDate()));
Holidays.getHoliday(2026, 11, 24); // Optional.empty()
Holidays.isHoliday(LocalDate.of(2026, 11, 23)); // true
```

### Node.js 22以上（TypeScript / JavaScript）

公開後は `npm install @kurashina-design/japan-holidays` でインストールできます。開発中は `packages/node` で `npm ci` と `npm pack` を実行し、生成したアーカイブをインストールしてください。ESM形式で、TypeScriptの型定義を同梱しています。CommonJSのコードからも、Node.js 22.12以上なら `require()` で読み込めます。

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

### Python 3.9以上

公開後は `pip install japan-holidays` でインストールできます。開発中はリポジトリ直下から `pip install ./packages/python` を実行してください。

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

## APIの仕様

| 操作 | Java | TypeScript | Python |
| --- | --- | --- | --- |
| 指定年の祝日一覧 | `getHolidays(year[, order])` | `getHolidays(year[, order])` | `get_holidays(year[, order])` |
| 指定月の祝日一覧 | `getHolidaysForMonth(year, month[, order])` | `getHolidaysForMonth(year, month[, order])` | `get_holidays_for_month(year, month[, order])` |
| 指定日の祝日オブジェクト | `getHoliday(LocalDate)` / `getHoliday(year, month, day)` | `getHoliday("YYYY-MM-DD")` / `getHoliday(year, month, day)` | `get_holiday(date)` / `get_holiday(year, month, day)` |
| 指定日の祝日判定 | `isHoliday(LocalDate)` | `isHoliday("YYYY-MM-DD")` | `is_holiday(date)` |

年別・月別一覧は読み取り専用で、既定では日付の昇順です。Javaでは `Holidays.SortOrder.ASC` または `Holidays.SortOrder.DESC`、TypeScriptとPythonでは `"asc"` または `"desc"` を指定できます。戻り値の型はそれぞれ `List<Holiday>`、`readonly Holiday[]`、`tuple[Holiday, ...]` です。月は1〜12の整数です。収録年の祝日がない月は空の一覧を返します。日別取得も同じ祝日型を使い、戻り値はJavaが `Optional<Holiday>`、TypeScriptが `Holiday | null`、Pythonが `Optional[Holiday]` です。

収録年の通常日は、祝日判定が偽を返します。日別取得の戻り値はJavaでは `Optional.empty()`、TypeScriptでは `null`、Pythonでは `None` です。引数の型が違う場合、TypeScriptとPythonでは `TypeError` が発生します。たとえばTypeScriptでの `Date` オブジェクトや、Pythonでの文字列・`datetime` です。Javaで `null` を渡すと `NullPointerException` が発生します。型は正しくても値が不正な場合（2月30日、13月、不明な並び順、未収録年など）は、Javaで `IllegalArgumentException`、TypeScriptで `RangeError`、Pythonで `ValueError` が発生します。無効な `LocalDate` の生成時はJavaの日付APIが先に例外を返します。Pythonの `get_holiday` は位置引数だけを受け付けます。グレゴリオ暦の日付を使い、ローカルタイムゾーンによる変換は行いません。

## 祝日オブジェクト

年別・月別一覧と日別取得で、同じ読み取り専用の祝日オブジェクトを使います。

| 項目 | Javaのgetter | TypeScript | Python |
| --- | --- | --- | --- |
| 公式名称 | `getName()` → `String` | `name: string` | `name: str` |
| 西暦の日付 | `getDate()` → `LocalDate` | `date: string`（YYYY-MM-DD） | `date: datetime.date` |
| 和暦の日付 | `getJapaneseEraDate()` → `String` | `japaneseEraDate: string` | `japanese_era_date: str` |

JSONとして表す場合の形です。

```json
{
  "name": "元日",
  "date": "2026-01-01",
  "japaneseEraDate": "令和8年1月1日"
}
```

Pythonのキーは `japanese_era_date` とし、日付をJSONにする際は `holiday.date.isoformat()` で文字列に変換します。和暦表示は収録期間内の昭和・平成・令和に対応し、初年は「元年」とします。和暦は表示用に算出し、祝日の名称と日付は公式CSVに従います。[平成への改元](https://www.archives.go.jp/exhibition/digital/gozaii/history.html) · [令和への改元](https://eco.mtk.nao.ac.jp/koyomi/topics/html/topics2020_2.html)

日別取得は祝日オブジェクトを返す仕様になりました。従来の名称だけを使いたい場合は、取得結果の `name`（Javaでは `getName()`）を参照してください。

和暦を入力する年別・月別・日別検索は、初版では見送ります。検索には西暦を指定し、結果に和暦の表示文字列を含めます。和暦入力の具体的な利用場面が明らかになった段階で、入力形式や改元時の扱いを含めて再検討します。

## 手元でAPIを試す

リポジトリ直下で `python3 scripts/try-holidays.py` を実行すると、Java・TypeScript・Pythonに同じ入力を渡す対話モードが開きます。JDK 8以上、Node.js 22以上、npm、Python 3.9以上が必要です。TypeScriptのビルド依存が手元にない場合は、初回に `npm ci` を実行します。

```text
year 2026
year 2026 desc
month 2026 5 desc
day 2026 11 23
day 2026 11 24
is 2026 11 23
quit
```

結果が一致するとまとめて表示します。日時の範囲外や不正な入力は、各言語のエラーメッセージを表示します。通常日の日別取得で返る各言語の空値は比較画面で `null` と表示します。1件だけ試す場合は `python3 scripts/try-holidays.py month 2026 5 desc` のように直接指定できます。

## データとライセンス

初期データの収録年は **1955年～2027年** です。最新の収録年、取得日時、元CSVのSHA-256、最初と最後の祝日の日付は [data/metadata.json](data/metadata.json) に記録します。内閣府がCSVに掲載した各年の1月1日から12月31日までを判定対象にします。

出典は内閣府「国民の祝日について」のCSVです。Japan Holidaysでは文字コードと日付形式の変換、並べ替え、再配布用の加工を行い、「休日」などの名称はCSVの表記を維持します。データには内閣府ホームページ利用規約および公共データ利用規約（第1.0版）が適用され、ソースコードは [MITライセンス](LICENSE) に従います。[内閣府の祝日ページ](https://www8.cao.go.jp/chosei/shukujitsu/gaiyou.html) · [出典CSV](https://www8.cao.go.jp/chosei/shukujitsu/syukujitsu.csv) · [出典と利用規約](NOTICE)

## データ更新とコントリビューション

GitHub Actionsが毎週CSVを確認し、更新があればデータを再生成します。検証と3言語のビルド・テストに通過すると、実行先のリポジトリにPRを作成します。デフォルトブランチでは手動実行もできます。PRの作成にはリポジトリの **Allow GitHub Actions to create and approve pull requests** 設定が必要です。作成されたPRで追加のチェックを実行するときは、書き込み権限を持つメンバーの承認が必要な場合があります。

ローカルで更新するには `python3 scripts/update-holidays.py`、保存済みデータを検証するには `python3 scripts/update-holidays.py --check` を実行してください。公式CSVを取得済みの場合は `--csv path/to/syukujitsu.csv` を指定できます。新しいスナップショットの取得時刻にはファイルの更新時刻を使います。

変更を提案する場合は関連するテストを添えてください。共通テストケースは [tests/fixtures](tests/fixtures) に追加し、同梱データは更新スクリプトで生成します。[ローカルテストのコマンド](README.md#updating-data-and-contributing)を参照してください。パッケージ公開はデータ更新と分けて手動で行います。変更の提案方法と貢献に適用されるライセンスは [CONTRIBUTING.ja.md](CONTRIBUTING.ja.md) を、各リリースの変更内容は [CHANGELOG.ja.md](CHANGELOG.ja.md) を、脆弱性の報告方法は [SECURITY.ja.md](SECURITY.ja.md) を参照してください。

## ウェブサイト

[site](site) ディレクトリに、英語と日本語のウェブサイトとドキュメントがあります。Nuxt、Nuxt UI、Nuxt Contentで作る静的サイトです。デモはNode.js版のソースを読み込むため、常に同梱データを使います。ウェブサイトのドキュメントはこのREADMEと同じ変更で更新してください。Node.js 22.12以上が必要です。

```sh
cd site
npm ci
npm run dev       # http://localhost:3000
npx nuxt generate # .output/public に静的ファイルを出力
```

サイトはGitHub Pagesの <https://japan-holidays.kurashina.jp/> で公開します。`main` へのpushでサイト、データ、Node.js版のソースが変わると、Pagesワークフローが生成して公開します。リポジトリが非公開の間は実行されません。サブパスで公開する場合は、生成時に `NUXT_APP_BASE_URL`（例：`/japan-holidays/`）を指定します。

`site/public/brand` のKurashina Designロゴは、公式ファイルを変更せずに複製したものです。MITライセンスの対象ではありません。[Kurashina Designのブランド方針](https://github.com/kurashina-design/.github/blob/main/BRAND.ja.md)が認める範囲で使用してください。
