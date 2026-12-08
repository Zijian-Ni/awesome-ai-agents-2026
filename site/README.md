# Agent Almanac — the GitHub Pages site

`site/` turns this repository into a tri-lingual (en / 中文 / 日本語) showcase website:
**https://zijian-ni.github.io/awesome-ai-agents-2026/**

Nothing on the site is written by hand. `README.md`, `README.zh-CN.md`, `README.ja.md`
and `CHANGELOG.md` are the only content sources; edit them and the site rebuilds.

## How it stays current

`.github/workflows/pages.yml` rebuilds and deploys on every push to `main` that touches
the READMEs, the changelog or `site/`, once a day (fresh GitHub stars and archived flags),
and on demand. Open pages check the same-origin `edition.json` and offer a reload when a
newer edition has been deployed. The masthead shows the **content revision date** (newest
`CHANGELOG.md` entry) separately from the **build date**, so a scheduled rebuild never
claims a content review.

`structure-check.yml` also runs the site tests on pull requests, so a README change that
would break the site fails before it is merged.

## Build locally

```bash
python site/build.py --base / --out _preview        # standard library only
python site/og.py _preview                          # optional: share images (needs Pillow + a CJK font)
python -m http.server -d _preview 8000              # http://localhost:8000/
python -m unittest discover -s site -p "test_*.py"
python site/smoke_test.py _preview                  # real browser: pip install playwright && python -m playwright install chromium
```

`smoke_test.py` drives the built site in Chromium at 380 px and 1440 px: the mobile menu must draw
above the page and close on an outside tap or Escape, the masthead and chapter sub-navigation must
stay pinned while scrolling, search, the entry drawer, filters and the compare sheet must work, and no
page may scroll sideways or throw a JavaScript error. It runs on every pull request that touches the
site and again before every deploy; a failure blocks the deploy.

On Windows set `PYTHONUTF8=1`. With `GITHUB_TOKEN` set, the build fetches stars, last push,
licence and archived state for every GitHub repository in one batched GraphQL query per 60 repos.

## What gets generated

| Output | Purpose |
|---|---|
| `/{en,zh,ja}/` | Home: search, question prompts, edition card, 2026 tape, fresh listings, chapter atlas, recipes, anti-picks |
| `/{lang}/c/{chapter}/` | 25 chapter pages with status filters, ledger/cards views and a subsection strip |
| `/{lang}/decide/` | Decision Desk: Start Here, 58 scenarios, stack recipes, anti-picks |
| `/{lang}/compare/` | Sortable comparison tables; tick two rows for a side-by-side sheet |
| `/{lang}/timeline/` | 2026 Chronicle by month plus notable projects |
| `/{lang}/changelog/`, `/{lang}/about/` | Revisions and how the site works |
| `data/search.{lang}.json` | Lazy-loaded search index for the ⌘K / `/` palette and the entry drawer |
| `api/v1/catalog.{lang}.json`, `api/v1/index.json` | Open data |
| `feed.xml`, `{lang}/feed.xml` | Atom feeds: revisions, and newest dated listings per language |
| `sitemap.xml` (with hreflang), `robots.txt`, `llms.txt`, `404.html`, `manifest.webmanifest`, `og/*.png` | Discovery and sharing |

## Design

The look was agreed between three agents (Claude, Codex and Antigravity): a typeset
almanac on warm paper with hairline rules, a vermilion 鑑 seal, a dictionary-style thumb
index for the 25 chapters, ink stamps for status tags, and a hatched 2026 "tape". Tokens
live at the top of `static/assets/app.css`; dark mode follows the system and can be toggled.

Entry IDs come from the English entry name (with a short URL hash on collision), so
`?item=` links survive insertions. Languages are aligned by position, which
`scripts/sync_audit.py` guarantees. The build fails if any entry is lost or duplicated.

## First-time setup

In the repository settings, under **Pages → Build and deployment → Source**, choose **GitHub Actions**.
