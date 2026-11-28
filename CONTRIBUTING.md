# Contributing to Japan Holidays

[日本語](CONTRIBUTING.ja.md)

Thank you for considering a contribution to Japan Holidays. Issues and pull
requests are welcome in English or Japanese.

Before starting a large change, such as a new API or a change in behavior,
open an issue to discuss the scope and approach. Keep each pull request
focused on one purpose.

## License of contributions

Japan Holidays is licensed under the [MIT License](LICENSE). By submitting a
contribution, you agree to provide it under the MIT License, unless a separate
written agreement explicitly applies. You also confirm that you have the right
to submit it under those terms.

The project does not require a Contributor License Agreement (CLA) or a
Developer Certificate of Origin (DCO) sign-off. You keep the copyright in your
contribution. Contributions are recorded in the repository history, and the
copyright notice in `LICENSE` names only the project's copyright holder.

If you copy or adapt code from another open-source project, keep its original
copyright notice and license text at the top of each affected file, and tell us
in the pull request. The maintainer then records it in
`THIRD_PARTY_NOTICES.md` and includes that file in the packages.

## Project layout

- `packages/java`, `packages/node`, `packages/python` — the libraries for each language
- `data` — the official CSV snapshot, normalized data, and metadata
- `scripts/update-holidays.py` — fetches, normalizes, generates, and verifies the bundled data
- `tests/fixtures` — expected results shared by all three languages
- `site` — the English and Japanese website and documentation

## Development setup

You need JDK 8 or later with Maven, Node.js 22 or later with npm, and Python
3.9 or later. The website needs Node.js 22.12 or later.

Run the checks from the repository root:

```sh
python3 scripts/update-holidays.py --check
python3 scripts/check-versions.py
python3 -m unittest discover -s tests
mvn -f packages/java/pom.xml verify
(cd packages/node && npm ci && npm run typecheck && npm test)
PYTHONPATH=packages/python/src python3 -m unittest discover -s packages/python/tests
(cd site && npm ci && npx nuxt typecheck && npx nuxt generate)
```

To compare the three languages interactively, run
`python3 scripts/try-holidays.py`.

## Code changes

- Keep the API and behavior the same in Java, TypeScript, and Python. A change
  in one language usually needs the same change in the other two.
- Add shared behavior cases to `tests/fixtures`, and add language-specific
  tests where needed.
- Add no runtime dependencies. Each library works offline with its bundled data.
- Keep the supported versions: Java 8, Node.js 22, and Python 3.9. Changing them
  needs discussion in an issue first.

## Holiday data

The Cabinet Office CSV is the only source of holiday data.

- Do not edit the bundled data by hand, including `data/` and the generated
  files in each package. Regenerate it with `python3 scripts/update-holidays.py`.
- A weekly GitHub Actions job checks the official CSV and opens a pull request
  when it changes. You usually do not need to update the data yourself.
- To report a wrong or missing holiday, open an issue with a link to the
  official announcement. Holiday names follow the CSV exactly, including names
  such as 休日.
- If a change alters how the data is processed, update `NOTICE`, which
  describes the processing. The update script copies it into the packages.

## Documentation

Update the English and Japanese documents in the same change. This applies to
`README.md` and `README.ja.md`, this guide, and the website pages under
`site/content/en` and `site/content/ja`.

## Pull requests

- Describe what changed and why, and link the related issue.
- Make sure the checks above pass. GitHub Actions runs them on every pull request.
- Do not credit AI tools in commits, tags, or the pull request (for example a
  `Co-Authored-By: Claude` trailer or a "Generated with …" line), and do not
  commit as an AI tool. The Attribution check fails if it finds any.

## Reporting security issues

Do not report security vulnerabilities in public issues. Use GitHub's private
vulnerability reporting on the **Security** tab of this repository instead.
See [SECURITY.md](SECURITY.md) for the supported versions and what to expect.

## Changelog and versions

Record user-visible changes in `CHANGELOG.md` and `CHANGELOG.ja.md`. The Java,
Node.js, and Python packages always share one version number, following
Semantic Versioning:

- **Major** for changes that break the API.
- **Minor** for new features and holiday data updates.
- **Patch** for fixes that do not change the holiday data.

Do not change version numbers in a pull request. The maintainer sets them when
releasing, and `python3 scripts/check-versions.py` checks that they match.

## Releases

The maintainer publishes releases separately from data updates. PyPI and npm
releases run from a manually started GitHub Actions workflow with trusted
publishing, and Maven Central releases are published from the maintainer's
machine.
