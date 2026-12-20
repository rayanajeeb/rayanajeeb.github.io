# Rayan Ajeeb — Professional Engineering Portfolio

**Development status:** Portfolio V2 is a draft. The production website is not updated until the development pull request is explicitly approved and merged.

- **Live website:** https://rayanajeeb.github.io/
- **Development branch:** `development/portfolio-v2`
- **Review:** https://github.com/rayanajeeb/rayanajeeb.github.io/pull/1
- **Baseline production commit:** `4c010b7829a0b2ae52e1b73a1d0d3e62d1421f6a`

## Purpose

This personal portfolio presents mechanical engineering, computational mechanics, multiphysics modelling, research publications and the EHL Studio scientific software development project. It is designed as a lightweight GitHub Pages website.

## Structure

| Path | Content |
| --- | --- |
| `index.html` | Homepage and selected work |
| `research/index.html` | Research areas and scientific contributions |
| `portfolio/index.html` | Engineering project case studies |
| `software/index.html` | EHL Studio overview |
| `publications/index.html` | Scientific publications |
| `experience/index.html` | Professional history |
| `education/index.html` | Qualifications |
| `cv/index.html` | CV download |
| `contact/index.html` | Professional profiles and contact information |
| `style.css` | Shared styles and responsive layouts |
| `sitemap.xml`, `robots.txt`, `favicon.svg` | Discoverability and site assets |

## Local preview

The site uses static HTML and CSS and does not require a build system. From the repository root, start a local server with:

```bash
python -m http.server 8000
```

Open `http://localhost:8000/` to inspect the site. Serving the files over HTTP is preferable to opening `index.html` directly because the pages use root-relative links such as `/style.css`.

## Release verification — outstanding

The development branch still requires **actual browser-based** desktop and mobile inspection, keyboard/accessibility checks, external-link validation, and performance measurements. Existing source-level checks are not equivalent to those tests. Authentic screenshots, approved computational figures and software demonstrations are also needed to complete the technical evidence.

Publication is not authorised by this README or by the presence of a mergeable pull request. **Do not merge or deploy before final approval.**

## Confidentiality

Do not publish proprietary industrial work, unpublished research data, solver source code or EHL Studio executables without appropriate clearance.
