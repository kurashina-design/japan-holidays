# 変更履歴

[English](CHANGELOG.md)

Japan Holidaysの主な変更をここに記録します。Java・Node.js・Pythonのパッケージは、同じ版番号でそろえて公開します。

書式は [Keep a Changelog](https://keepachangelog.com/ja/1.1.0/) に、版番号は [セマンティックバージョニング](https://semver.org/lang/ja/) に従います。

- **メジャー** — APIの互換性を壊す変更。
- **マイナー** — 機能の追加と、祝日データの更新（新しく公表された年の追加や、公表済みの祝日の変更など）。データの更新では、変わった年と祝日を明記します。
- **パッチ** — 祝日データを変えない、コード・パッケージ・ドキュメントの不具合修正。

## [1.0.0] - 2026-11-28

最初のリリースです。

### 追加

- Java 8以上（`jp.kurashina:japan-holidays`）、Node.js 22以上（`@kurashina-design/japan-holidays`）、Python 3.9以上（`japan-holidays`）のライブラリ。3言語で同じAPIを提供します。
- 年別・月別の祝日一覧（昇順・降順）、指定日の祝日の取得、祝日かどうかの判定。
- 公式名称、西暦の日付、和暦の日付（「令和8年1月1日」など）を持つ、読み取り専用の祝日オブジェクト。
- 内閣府のCSV（SHA-256 `cec37a743c96995cdb9cb52b685c9003634682a9b0e1a640a6b9b96881fe964a`、2026-11-17取得）による1955年～2027年の祝日データ。各パッケージに同梱し、オフラインで動作し、実行時の外部依存はありません。
- 英語と日本語のドキュメントを載せたウェブサイト（<https://japan-holidays.kurashina.jp/>）。

[1.0.0]: https://github.com/kurashina-design/japan-holidays/releases/tag/v1.0.0
