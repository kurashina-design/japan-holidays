# Japan Holidaysへのコントリビューション

[English](CONTRIBUTING.md)

Japan Holidaysへの貢献をご検討いただき、ありがとうございます。IssueとPull Requestは、日本語でも英語でも受け付けます。

新しいAPIや動作の変更など大きな作業を始める前に、Issueを作成して範囲と進め方をご相談ください。1つのPull Requestは1つの目的に絞ってください。

## 貢献に適用されるライセンス

Japan Holidaysは[MITライセンス](LICENSE)で公開しています。貢献を提出することにより、別の書面による合意が明示的に適用されない限り、その貢献をMITライセンスで提供することに同意したものとします。また、その条件で貢献を提出する権利を持つことを確認したものとします。

このプロジェクトでは、Contributor License Agreement（CLA）やDeveloper Certificate of Origin（DCO）の署名を求めません。貢献部分の著作権は貢献者が保持します。貢献はリポジトリの履歴で記録し、`LICENSE` の著作権表示にはプロジェクトの著作権者のみを記載します。

他のオープンソースプロジェクトのコードを複製または改変して取り込む場合は、該当する各ファイルの先頭に元の著作権表示とライセンス本文を残し、Pull Requestでお知らせください。メンテナーが `THIRD_PARTY_NOTICES.md` に記録し、パッケージに同梱します。

## リポジトリの構成

- `packages/java`、`packages/node`、`packages/python` — 各言語のライブラリ
- `data` — 内閣府CSVの原本、正規化したデータ、メタデータ
- `scripts/update-holidays.py` — 同梱データの取得、正規化、生成、検証
- `tests/fixtures` — 3言語共通の期待値
- `site` — 英語と日本語のウェブサイトとドキュメント

## 開発環境

JDK 8以上とMaven、Node.js 22以上とnpm、Python 3.9以上が必要です。ウェブサイトにはNode.js 22.12以上が必要です。

リポジトリ直下で次の確認を実行してください。

```sh
python3 scripts/update-holidays.py --check
python3 scripts/check-versions.py
python3 -m unittest discover -s tests
mvn -f packages/java/pom.xml verify
(cd packages/node && npm ci && npm run typecheck && npm test)
PYTHONPATH=packages/python/src python3 -m unittest discover -s packages/python/tests
(cd site && npm ci && npx nuxt typecheck && npx nuxt generate)
```

3言語の結果を対話形式で比べるには、`python3 scripts/try-holidays.py` を実行します。

## コードの変更

- Java・TypeScript・PythonでAPIと動作をそろえてください。1つの言語を変更する場合、通常はほかの2言語にも同じ変更が必要です。
- 3言語共通の動作は `tests/fixtures` に追加し、必要に応じて言語ごとのテストも追加してください。
- 実行時の依存を追加しないでください。各ライブラリは同梱データでオフライン動作します。
- 対応バージョン（Java 8、Node.js 22、Python 3.9）を保ってください。変更する場合は、先にIssueで相談してください。

## 祝日データ

祝日データの出典は内閣府のCSVだけです。

- `data/` や各パッケージに生成されたファイルを含め、同梱データは手で編集しないでください。`python3 scripts/update-holidays.py` で生成します。
- GitHub Actionsが毎週公式CSVを確認し、変更があればPull Requestを作成します。通常は、データを自分で更新する必要はありません。
- 祝日の誤りや漏れに気づいた場合は、公式発表へのリンクを添えてIssueを作成してください。祝日の名称は、「休日」などを含めてCSVの表記どおりです。
- データの加工方法を変える場合は、加工内容を説明している `NOTICE` も更新してください。更新スクリプトがパッケージにコピーします。

## ドキュメント

英語と日本語の文書は同じ変更で更新してください。対象は `README.md` と `README.ja.md`、このガイド、`site/content/en` と `site/content/ja` にあるウェブサイトのページです。

## Pull Request

- 何をなぜ変更したかを書き、関連するIssueへリンクしてください。
- 上記の確認が通ることを確かめてください。すべてのPull Requestで、GitHub Actionsが同じ確認を実行します。
- コミット、タグ、Pull RequestにAIツールの署名（`Co-Authored-By: Claude` の行や「Generated with …」の行など）を入れないでください。AIツールの名義でコミットすることもしないでください。見つかるとAttributionの確認が失敗します。

## セキュリティ上の問題の報告

セキュリティ上の脆弱性は、公開Issueで報告しないでください。このリポジトリの **Security** タブにある、GitHubの非公開の脆弱性報告機能を使用してください。サポートする版と報告後の流れは [SECURITY.ja.md](SECURITY.ja.md) を参照してください。

## 変更履歴と版番号

利用者に関係する変更は `CHANGELOG.md` と `CHANGELOG.ja.md` に記録してください。Java・Node.js・Pythonのパッケージは、常に同じ版番号を使い、セマンティックバージョニングに従います。

- **メジャー** — APIの互換性を壊す変更。
- **マイナー** — 機能の追加と、祝日データの更新。
- **パッチ** — 祝日データを変えない不具合修正。

Pull Requestでは版番号を変更しないでください。メンテナーがリリース時に設定し、`python3 scripts/check-versions.py` で一致を確認します。

## リリース

パッケージの公開は、データ更新とは別にメンテナーが行います。PyPIとnpmへは、メンテナーが起動するGitHub Actionsのワークフローから Trusted Publishing で公開し、Maven Centralへはメンテナーの手元から公開します。
