# Portfolio V2 — Implementation, verification and release review

**Scope:** Existing `development/portfolio-v2` branch / Pull Request #1 only. The original `main` branch remains the production baseline. Do not merge before explicit owner approval.

**Production baseline:** `4c010b7829a0b2ae52e1b73a1d0d3e62d1421f6a`.

## What changed

- Retained the approved headline, navy-and-copper design system and static multipage architecture.
- Rebuilt the homepage around engineering capability, original research and software development; removed repetitive background and the old specific supervisor attribution because it could not be established as current.
- Developed research and engineering case-study pages linking public outcomes to DOI records.
- Strengthened EHL Studio's development-status disclosure and separated supported functionality from work in progress.
- Added an accessible direct university email, sourced from the University's public staff directory; linked GitHub, ORCID, Google Scholar and the laboratory profile.
- Removed unrendered Font Awesome markup and avoided additional external font/script dependencies.
- Added a conceptual EHL contact schematic, explicitly labelled as **not simulation data**.
- Added responsive menu enhancement with a fully functional non-JavaScript fallback, visible keyboard focus and reduced-motion handling.
- Improved the CV route with direct PDF links, core areas and portfolio navigation; the PDF itself is unchanged.
- Enhanced per-page metadata, canonical URLs, social tags, Person/WebPage structured data, sitemap, robots and favicon.
- Added Windows local preview launcher and a development-only GitHub Actions verification workflow; the workflow packages a complete website ZIP and captures screenshots.

**Preservation:** Existing publication citations and dates, work history, qualifications, profile photograph, and the original CV PDF were retained. No unpublished numerical fields, software code or confidential industrial images were introduced.

## Priority matrix

The earlier audit used P1/P2/P3/P4 priority groups; subnumbers below are implementation tracking labels, not purported identifiers from the original audit.

| Priority | Audit recommendation | Status | Notes |
| --- | --- | --- | --- |
| P1-01 | Strong professional homepage and positioning | Implemented | Engineering-led hero and research/software narrative. |
| P1-02 | Distinct engineering portfolio | Implemented / evidence partial | Technical case studies exist; numerical figures require clearance. |
| P1-03 | EHL Studio flagship | Implemented / media partial | Development-status-accurate overview; real screenshots needed. |
| P1-04 | Original scientific contributions | Implemented | Mechanism-led research content and cited publications. |
| P1-05 | Dedicated crawlable routes | Implemented | Nine static pages. |
| P1-06 | Page metadata and SEO foundations | Implemented | Titles, descriptions, canonical, social tags, JSON-LD, sitemap, robots. |
| P1-07 | Verified professional profile links | Partially implemented | Scholar, ORCID, GitHub and lab; LinkedIn URL not independently confirmed. |
| P1-08 | Technical visual evidence | Partially implemented | Conceptual schematic only; genuine simulation figures needed. |
| P1-09 | Mobile and accessibility verification | Automated checks added | See GitHub Actions browser/axe reports; final review should inspect screenshots. |
| P1-10 | External search indexing | Prepared; not verified | Search Console ownership and indexing require owner account/production deployment. |
| P2-01 | Outcome-led professional experience | Partially implemented | Original duties preserved; unauthorised metrics deliberately excluded. |
| P2-02 | Publication summaries | Partially implemented | Research page contains mechanism summaries; citations preserved. |
| P2-03 | Standard engineering case-study format | Implemented | Problem, physics, method, contribution, evidence, limitations. |
| P2-04 | Achievements / differentiators | Partially implemented | Demonstrable contributions, not unverified awards or statistics. |
| P2-05 | Visual hierarchy and navigation | Implemented | Shared CSS and responsive menu. |
| P2-06 | Professional contact CTA | Implemented | Direct verified university email, no contact-form backend. |
| P2-07 | Social cards / Open Graph | Implemented / polish partial | Metadata works; dedicated 1200×630 social image is an optional refinement. |
| P2-08 | Maintainable documentation | Implemented | Repository README, workflow, release and rollback notes. |
| P3-01 | Technical graphics / conceptual visual | Implemented | Author-authored nonquantitative schematic, transparently labelled. |
| P3-02 | Technical insights and interactive demos | Deferred | Lack of approved material; not required for functional portfolio. |
| P3-03 | Analytics, new domain, paid services | Not implemented | Outside authorisation. |
| P4 | Complex simulators / advanced public tools | Deferred | Excluded from current implementation. |

## Automated verification

The branch contains:

- `tests/static-review.py`: source-level page structure, local links/anchors, structured data, sitemap, resources and file signatures.
- `tests/site-review.mjs`: actual Chromium rendering of **all nine pages** at **1440, 1280, 768, 390 and 320 px**, 45 full-page screenshots, no-horizontal-overflow checks, image/resource loading, page semantics, metadata, CV PDF bytes, mobile navigation, console errors and axe WCAG analysis.
- `tests/cross-browser.mjs`: Chromium/Firefox/WebKit page and menu smoke tests.
- `tests/external-review.py`: best-effort public hyperlink reachability, separately reporting blocked/unconfirmed sources.

**GitHub Actions workflow:** `.github/workflows/portfolio-review.yml`. Review the **latest** run for the current HEAD before treating any automated check as passed. Each run publishes a downloadable complete website ZIP, screenshots and machine-readable reports. Automated axe is not a substitute for expert accessibility/usability testing, and local navigation timings are not field performance measurements.

### Non-automated checks

- Search Console ownership and search indexing: not performed.
- Real-world email deliverability: a `mailto:` link opens the user's configured email application; actual sending is not tested.
- Cross-device hardware, screen readers and third-party social preview platforms: not exhaustively tested.
- Authentic software screenshots and approved numerical evidence: pending.
- Official university contact was checked against a public staff directory; supervisor naming was removed rather than inferred.

## Consolidated authorised material requests

| Priority | Exact material and clearance | Intended location | Format / recommended resolution | Purpose |
| --- | --- | --- | --- | --- |
| High | EHL Studio main-window screenshots, scrubbed of sensitive paths/results | `/software/` hero/gallery | PNG or WebP, native 1600–2400 px width | Demonstrate a real engineering tool rather than just describe it. |
| High | Approved CFD pressure and film-thickness outputs, with axes/units/captions | `/research/#slip`, `/portfolio/#ehl` | Vector SVG or publication-quality PNG ≥2000 px width | Scientific evidence of modelling. |
| High | Approved validation/convergence comparison graphs and benchmark citation | `/research/#verification`, `/portfolio/#verification` | SVG, PDF source or PNG ≥2000 px width | Demonstrate predictive credibility. |
| High | Confirmation/update of website CV PDF (current committed PDF created 9 Dec 2026) | `/cv/`, homepage download | PDF, searchable text, preferably ≤5 MB | Ensure the offered CV is the final intended version. |
| Medium | Authorised non-Newtonian/thermal comparison figure with permission to reproduce | `/research/#thermal` | SVG or PNG ≥2000 px width | Connect claims to published graphical evidence. |
| Medium | EHL Studio GUI/results demonstration showing only publishable data | `/software/` | MP4/WebM at 1080p, captioned, 20–90 s | Make solver workflow tangible. |
| Medium | Approved electromagnetic FEA figure, solver legend and publication context | `/portfolio/#electromagnetics` | PNG ≥1600 px width or vector SVG | Show breadth beyond tribology. |
| Medium | Nonconfidential industrial CAD renders/photos with explicit reuse permission | `/portfolio/#industry` | PNG/WebP ≥1800×1200 px | Evidence of industrial design. |
| Optional | Public LinkedIn profile URL to link, if desired | `/contact/`, structured data | Exact https profile link | Profile cross-linking without guessing identity. |
| Optional | Current supervisor/mentor public wording, if names should be listed | `/research/` or `/education/` | Written approved names/titles | Avoid relying on an outdated biography. |
| Optional | High-resolution approved portrait to replace existing | `/index.html` | JPG/WebP ≥1200×1500 px | Improve image sharpness on high-DPI screens. |
| Optional | Approved portrait/branding image for social previews | Metadata shared across nine pages | PNG 1200×630 px | Better link-sharing cards. |

No optional materials are needed for local navigation or site build.

## Local preview

Unzip `portfolio-v2-complete.zip` **without changing the folder structure**. On Windows double-click `preview-windows.bat`. The launcher locates Python 3, starts a loopback-only HTTP server at `127.0.0.1:8765` and opens the default browser. Keep the server window open during review; close it to stop. If Python 3 is missing, install it first (or manually run `python -m http.server 8765` in the site directory).

Because the site uses root-relative URLs, **opening `index.html` via file:// is not a faithful preview**. Use the launcher.

## Production deployment / rollback

**Only after explicit approval:** Verify the latest development run and its screenshots, address all actual defects, recheck PR mergeability and merge PR #1 into `main` using GitHub's authorised workflow. GitHub Pages should then deploy from its existing production configuration, which this branch does not alter. Verify the public home page, all eight subpages, assets, CV, canonical URLs and contact link after deployment.

**Rollback:** In GitHub, revert the Portfolio V2 merge commit on `main` through a separate revert pull request, or restore the previously recorded production tree at `4c010b7829a0b2ae52e1b73a1d0d3e62d1421f6a` using the authorised Git workflow. Do not force-push `main` unless separately approved. After rollback, verify the existing public website and Github Pages status.

## Release verdict

**Development review:** Ready to preview and inspect once the latest CI is green.
**Production:** NOT APPROVED. Publication requires the owner's explicit final acceptance. The absence of approved computational visual evidence is a professional-content limitation, not a reason to fabricate figures.
