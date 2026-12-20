# Rayan Ajeeb — Computational Engineering Portfolio V2

**Development draft.** Existing production site is unchanged until explicit approval and an authorised merge.

- Production: https://rayanajeeb.github.io/
- Development: `development/portfolio-v2`
- Review: https://github.com/rayanajeeb/rayanajeeb.github.io/pull/1
- Recovery baseline: `4c010b7829a0b2ae52e1b73a1d0d3e62d1421f6a`
- Implementation, testing and rollback: [REVIEW_REPORT.md](REVIEW_REPORT.md)

## Architecture

Static, accessible, framework-free HTML/CSS and minimal menu JavaScript compatible with the existing GitHub Pages root site.

| URL | Page |
| --- | --- |
| `/` | Engineering-led homepage |
| `/research/` | Original scientific contributions |
| `/portfolio/` | Technical case studies |
| `/software/` | EHL Studio |
| `/publications/` | Scientific outputs |
| `/experience/` | Engineering and research history |
| `/education/` | Qualifications |
| `/cv/` | PDF curriculum vitae |
| `/contact/` | Verified university email and professional profiles |

## Preview (Windows)

Download the newest `portfolio-v2-complete` artifact from the [development verification workflow](https://github.com/rayanajeeb/rayanajeeb.github.io/actions/workflows/portfolio-review.yml). Unzip the website ZIP inside the artifact. Double-click `preview-windows.bat`. Python 3 is required; the launcher starts a local HTTP server at `http://127.0.0.1:8765/` and opens your browser.

Alternatively, from the website root run `python -m http.server 8765 --bind 127.0.0.1` and navigate to the same URL. Root-relative links require an HTTP server rather than `file://` browsing.

## Verification

The development workflow renders all nine pages at 1440, 1280, 768, 390 and 320 px, runs keyboard/mobile navigation, axe accessibility, internal link, structured-data and asset checks, and packages the source plus screenshots and reports. Refer to the **latest** GitHub Actions run for actual pass/fail status. External websites may block automated HTTP probing; blocked links are not silently classified as reachable.

No new paid services, analytics, backend dependencies, confidential datasets, executables or unpublished simulation fields are included. No change to production Pages configuration or to `main` is authorised.
