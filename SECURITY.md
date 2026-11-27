# Security Policy

[日本語](SECURITY.ja.md)

## Supported versions

Security fixes are released for the latest minor version of the current major
version. The Java, Node.js, and Python packages share one version number, and
a fix is released for all three together.

| Version | Supported |
| --- | --- |
| 1.x (latest minor) | Yes |
| Older versions | No. Upgrade to the latest version. |

## Reporting a vulnerability

Do not report security vulnerabilities in public issues, pull requests, or
discussions.

Report them with GitHub's private vulnerability reporting: open the
**Security** tab of this repository and choose **Report a vulnerability**. If
you cannot use it, email <oss@kurashina.jp> with "Security" in the subject.

Include as much of the following as you can:

- the affected package (Java, Node.js, Python, the website, or the scripts and
  workflows) and version;
- what the problem is and its impact;
- steps or code to reproduce it;
- a suggested fix, if you have one.

## What to expect

Japan Holidays is maintained by one person, so response times are best effort.

- We aim to acknowledge a report within 7 days.
- We will tell you whether we accept it as a vulnerability and keep you
  informed while we work on a fix.
- When a fix is ready, we release it to every registry and publish a GitHub
  security advisory. We credit you in the advisory unless you prefer not to be
  named.

Please give us reasonable time to release a fix before disclosing the issue
publicly.

## Scope

The libraries run offline with bundled data, have no runtime dependencies, and
make no network requests. Reports about any of the following are in scope:

- the Java, Node.js, and Python packages as published to the registries;
- `scripts/update-holidays.py`, which downloads the Cabinet Office CSV;
- the GitHub Actions workflows in this repository;
- the website at <https://japan-holidays.kurashina.jp/>.

A holiday that is missing or wrong compared with the Cabinet Office CSV is a
bug, not a vulnerability. Report it in a public issue.
