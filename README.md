# Yuvraj Badgoti — Academic Security Research Portfolio

Personal portfolio, research profile, project write-ups, and technical publications for **Yuvraj Badgoti** (`Security Researcher | AI Security | Systems Security` · M.Tech @ IIT Roorkee · Former Threat Researcher @ iZOOlogic).

Live site (GitHub Pages): [https://yuvrajbadgoti.github.io/](https://yuvrajbadgoti.github.io/)

## Architecture
- **`data/site.json`** — Single source of truth for profile metadata, research focus areas, current research directions, projects, writing entries, education, experience, awards, CTF results, and certifications.
- **`data/articles/*.html`** — Modular HTML bodies for on-site technical articles and CTF write-ups.
- **`scripts/build_site.py`** — Zero-dependency Python 3 generator that builds all static HTML pages, inline SVG architecture diagrams, `/search-index.js`, `/feed.xml`, `/sitemap.xml`, and `/robots.txt`.
- **`styles.css` & `script.js`** — Dark-default academic theme with optional light toggle, keyboard-accessible global search (`/` or `Cmd/Ctrl+K`), interactive STIX 2.1 threat intelligence graph, multi-facet filters (category, year, source, keyword), and back-to-top control.

## Rebuild Locally
```bash
python3 scripts/build_site.py
python3 -m http.server 8000
```
Then open `http://localhost:8000`.

## Deployment
Hosted directly on **GitHub Pages** from the `main` branch root with `.nojekyll` enabled (all prebuilt static files committed).
