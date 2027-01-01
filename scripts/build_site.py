#!/usr/bin/env python3
"""Generate all static HTML pages, RSS feed, sitemap, robots.txt, and search index
from data/site.json and data/articles/*.html for https://yuvrajbadgoti.github.io/.
"""

import html
import json
from pathlib import Path
from urllib.parse import quote_plus

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "site.json").read_text(encoding="utf-8"))
ARTICLES_DIR = ROOT / "data" / "articles"

SITE = DATA["site"]
SITE_URL = SITE["url"]
LINKS = SITE["links"]

ICONS = {
    "chevron": '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 6l4 4 4-4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31.3 31.3 0 0 0 0 12a31.3 31.3 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31.3 31.3 0 0 0 24 12a31.3 31.3 0 0 0-.5-5.8zM9.6 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.47-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.45v6.29zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.72v20.56C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.72V1.72C24 .77 23.2 0 22.22 0z"/></svg>',
    "github": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .3a12 12 0 0 0-3.79 23.4c.6.11.82-.26.82-.58v-2.04c-3.34.73-4.04-1.61-4.04-1.61-.55-1.39-1.34-1.76-1.34-1.76-1.09-.75.08-.73.08-.73 1.2.09 1.84 1.24 1.84 1.24 1.07 1.83 2.8 1.3 3.49 1 .1-.78.42-1.3.76-1.6-2.67-.3-5.47-1.33-5.47-5.93 0-1.31.47-2.38 1.24-3.22-.13-.3-.54-1.52.11-3.18 0 0 1.01-.32 3.3 1.23a11.5 11.5 0 0 1 6.02 0c2.28-1.55 3.29-1.23 3.29-1.23.65 1.66.24 2.88.12 3.18.77.84 1.23 1.91 1.23 3.22 0 4.61-2.81 5.63-5.48 5.92.43.37.81 1.1.81 2.22v3.29c0 .32.22.7.82.58A12 12 0 0 0 12 .3z"/></svg>',
    "x": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.24 2.25h3.31l-7.23 8.26 8.5 11.24h-6.66l-5.21-6.82-5.97 6.82H1.67l7.73-8.84L1.25 2.25h6.83l4.71 6.23 5.45-6.23zm-1.16 17.52h1.83L7.08 4.13H5.12l11.96 15.64z"/></svg>',
    "sun": '<svg class="theme-icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M2 12h2.5M19.5 12H22M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg>',
    "moon": '<svg class="theme-icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>',
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7.5"/><path d="M20.5 20.5l-4.2-4.2"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "arrow_right": '<svg class="news-arrow" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3l5 5-5 5"/></svg>',
    "arrow_up": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>',
    "ext": '<span aria-hidden="true" style="font-size:0.85em;opacity:0.7;">↗</span>',
}

WRITING_CATEGORIES = [
    "All",
    "AI Security",
    "Systems Security",
    "Threat Intelligence",
    "Malware Analysis",
    "Reverse Engineering",
    "Cryptography",
    "CTF Writeups",
    "OSINT",
    "Research Notes",
]

WRITING_YEARS = sorted({a["year"] for a in DATA["writing"]}, reverse=True)
WRITING_SOURCES = ["Site", "iZOOlogic", "Medium"]

SITEMAP_URLS = []


def esc(val):
    return html.escape(str(val), quote=True)


def qparam(val):
    return quote_plus(str(val).lower())


def badge_for_visibility(visibility, clickable=True):
    cls = "badge-public" if visibility == "Public" else "badge-private"
    label = "Public" if visibility == "Public" else "Private Deployment"
    cat = "public" if visibility == "Public" else "private"
    if clickable:
        return f'<a href="/projects/?cat={cat}" class="badge {cls}" title="Filter {label} projects">{label}</a>'
    return f'<span class="badge {cls}">{label}</span>'


def stack_chips(stack, base="/projects/"):
    links = [
        f'<a href="{base}?q={qparam(s)}" class="chip-link" title="Filter projects using {esc(s)}">{esc(s)}</a>'
        for s in stack
    ]
    return f'<div class="chip-row">{"".join(links)}</div>'


def cat_chips(categories, base="/blog/"):
    links = [
        f'<a href="{base}?cat={qparam(c)}" class="chip-link" title="View all {esc(c)} entries">{esc(c)}</a>'
        for c in categories
    ]
    return f'<div class="chip-row">{"".join(links)}</div>'


def person_jsonld():
    return {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": SITE["name"],
        "url": f"{SITE_URL}/",
        "jobTitle": "Security Researcher & M.Tech Student",
        "affiliation": {
            "@type": "CollegeOrUniversity",
            "name": "Indian Institute of Technology Roorkee",
            "url": LINKS["iitr"],
        },
        "alumniOf": {
            "@type": "CollegeOrUniversity",
            "name": "Anand International College of Engineering",
            "url": LINKS["anand_ice"],
        },
        "knowsAbout": [
            "AI Security",
            "Systems Security",
            "Threat Intelligence",
            "Reverse Engineering",
            "Applied Cryptography",
            "Malware Analysis",
            "Tor Anonymity Network",
        ],
        "sameAs": [
            LINKS["github"],
            LINKS["linkedin"],
            LINKS["youtube"],
            LINKS["medium"],
            LINKS["x"],
            LINKS["ycf"],
        ],
    }


def render_page(title, description, active_nav, body_html, canonical_path="/", jsonld=None, og_type="website", include_in_sitemap=True, lastmod="2026-12-31"):
    canonical = f"{SITE_URL}{canonical_path}"
    if include_in_sitemap:
        SITEMAP_URLS.append((canonical, lastmod))

    def nav_attr(key):
        return ' aria-current="page"' if active_nav == key else ""

    schema_obj = jsonld if jsonld else person_jsonld()
    schema_tag = f'<script type="application/ld+json">{json.dumps(schema_obj, ensure_ascii=False)}</script>'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#0d141d">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="{esc(SITE['name'])}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:site_name" content="{esc(SITE['name'])}">
  <meta property="og:type" content="{esc(og_type)}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta property="og:image" content="{esc(SITE['og_image'])}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <meta name="twitter:image" content="{esc(SITE['og_image'])}">
  <link rel="canonical" href="{esc(canonical)}">
  <link rel="alternate" type="application/rss+xml" title="{esc(SITE['name'])} — Writing" href="/feed.xml">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Kristi&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;1,6..72,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/styles.css">
  {schema_tag}
  <script>
    (function(){{
      try {{
        if (localStorage.getItem("yb-theme") === "light") {{
          document.documentElement.setAttribute("data-theme", "light");
          var m = document.querySelector('meta[name="theme-color"]');
          if (m) m.setAttribute("content", "#f8fafc");
        }}
      }} catch (_) {{}}
    }})();
  </script>
</head>
<body>
  <a href="#main-content" class="skip-link">Skip to main content</a>

  <header class="site-header">
    <div class="header-inner">
      <a href="/" class="wordmark" aria-label="Yuvraj Badgoti, home">Yuvraj</a>

      <nav class="main-nav" aria-label="Primary navigation">
        <a href="/about/" class="nav-link"{nav_attr("about")}>About</a>

        <div class="nav-group" data-open="false">
          <button type="button" class="nav-trigger" aria-expanded="false" aria-haspopup="true">
            Research {ICONS["chevron"]}
          </button>
          <ul class="dropdown">
            <li><a href="/research/">Research profile</a></li>
            <li><a href="/research/#directions">Current directions</a></li>
            <li><a href="/projects/">Projects</a></li>
            <li><a href="/research/#publications">Publications &amp; notes</a></li>
          </ul>
        </div>

        <a href="/projects/" class="nav-link"{nav_attr("projects")}>Projects</a>
        <a href="/blog/" class="nav-link"{nav_attr("blog")}>Writing</a>
        <a href="/experience/" class="nav-link"{nav_attr("experience")}>Experience</a>
        <a href="/achievements/" class="nav-link"{nav_attr("achievements")}>Achievements</a>
        <a href="/contact/" class="nav-link"{nav_attr("contact")}>Contact</a>
      </nav>

      <div class="header-actions">
        <a href="{esc(LINKS['github'])}" class="icon-btn social-icon-hide-sm" target="_blank" rel="noopener noreferrer" aria-label="GitHub" title="GitHub">
          {ICONS["github"]}
        </a>
        <a href="{esc(LINKS['linkedin'])}" class="icon-btn social-icon-hide-sm" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn" title="LinkedIn">
          {ICONS["linkedin"]}
        </a>
        <a href="{esc(LINKS['youtube'])}" class="icon-btn social-icon-hide-sm" target="_blank" rel="noopener noreferrer" aria-label="YouTube" title="YouTube">
          {ICONS["youtube"]}
        </a>
        <button type="button" class="icon-btn" id="theme-toggle" data-theme-toggle aria-pressed="false" aria-label="Switch to light theme" title="Switch to light theme">
          {ICONS["sun"]}{ICONS["moon"]}
        </button>
        <button type="button" class="icon-btn" id="search-open-btn" data-search-open aria-label="Search this site" title="Search (/)">
          {ICONS["search"]}
        </button>
        <button type="button" class="icon-btn mobile-menu-btn" data-mobile-toggle aria-expanded="false" aria-label="Toggle navigation menu">
          {ICONS["menu"]}
        </button>
      </div>
    </div>
  </header>

  <main id="main-content">
{body_html}
  </main>

  <footer class="site-footer">
    <div class="footer-inner">
      <span>{esc(SITE['copyright'])} · <a href="{esc(LINKS['iitr'])}" target="_blank" rel="noopener noreferrer" class="meta-link">IIT Roorkee</a> · <a href="/contact/" class="meta-link">Open to PhD 2028 &amp; research collaborations</a></span>
      <div class="footer-links">
        <a href="/contact/">Contact</a>
        <a href="mailto:{esc(SITE['email'])}">Email</a>
        <a href="/feed.xml">RSS</a>
        <a href="/sitemap.xml">Sitemap</a>
        <a href="{esc(LINKS['github'])}" target="_blank" rel="noopener noreferrer">GitHub</a>
        <a href="{esc(LINKS['linkedin'])}" target="_blank" rel="noopener noreferrer">LinkedIn</a>
        <a href="{esc(LINKS['youtube'])}" target="_blank" rel="noopener noreferrer">YouTube</a>
        <a href="{esc(LINKS['medium'])}" target="_blank" rel="noopener noreferrer">Medium</a>
      </div>
    </div>
  </footer>

  <button type="button" class="back-to-top" data-back-to-top aria-label="Back to top" title="Back to top">
    {ICONS["arrow_up"]}
  </button>

  <dialog id="site-search-dialog" class="search-dialog" aria-label="Search this site">
    <div class="search-dialog-head">
      {ICONS["search"]}
      <input type="search" class="search-dialog-input" placeholder="Search projects, research, CTF writeups, advisories..." aria-label="Search query">
      <button type="button" class="search-dialog-close" data-search-close>Esc</button>
    </div>
    <ul class="search-results" role="list"></ul>
  </dialog>

  <script src="/search-index.js" defer></script>
  <script src="/script.js" defer></script>
</body>
</html>
"""


def write_file(rel_path, content):
    path = ROOT / rel_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


# --------------------------------------------------------------------------
# Inline SVG Architecture Diagrams (theme-aware via CSS custom properties)
# --------------------------------------------------------------------------
def arch_diagram_svg(kind):
    defs = """
      <defs>
        <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
        </marker>
        <marker id="arr-muted" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--ink-subtle)"/>
        </marker>
      </defs>"""

    def box(x, y, w, h, title, sub, accent=False):
        stroke = "var(--accent)" if accent else "var(--line-strong)"
        sw = "2" if accent else "1.4"
        return (
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="var(--surface-2)" stroke="{stroke}" stroke-width="{sw}"/>'
            f'<text x="{x+w/2}" y="{y+h/2-4}" text-anchor="middle" font-family="IBM Plex Sans, sans-serif" font-weight="600" font-size="13" fill="var(--ink)">{esc(title)}</text>'
            f'<text x="{x+w/2}" y="{y+h/2+14}" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="var(--ink-subtle)">{esc(sub)}</text>'
        )

    def arrow(x1, y1, x2, y2, muted=False):
        m = "arr-muted" if muted else "arr"
        c = "var(--ink-subtle)" if muted else "var(--accent)"
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="1.8" marker-end="url(#{m})"/>'

    if kind == "kumbh":
        svg = f"""<svg class="arch-svg" viewBox="0 0 760 210" role="img" aria-label="Sanitised conceptual architecture for KUMBH-SHIELD 2027">{defs}
          <rect x="14" y="14" width="732" height="182" rx="8" fill="none" stroke="var(--line)" stroke-dasharray="4 5"/>
          <text x="380" y="34" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="var(--ink-subtle)">SANITISED ON-PREMISES CONCEPTUAL PIPELINE (PRIVATE DEPLOYMENT)</text>
          {box(34, 62, 150, 74, "Open-Source Inputs", "phishing · fraud · osint")}
          {box(224, 62, 155, 74, "Ingestion & Rules", "normalise · dedupe")}
          {box(419, 62, 150, 74, "FastAPI + Local LLM", "enrichment · triage", True)}
          {box(609, 62, 118, 74, "SOC Console", "human review")}
          {arrow(184, 99, 222, 99)}
          {arrow(379, 99, 417, 99)}
          {arrow(569, 99, 607, 99)}
          <text x="380" y="170" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="var(--ink-subtle)">No external cloud inference · Human verification required prior to escalation</text>
        </svg>"""
        return svg, "Fig. 1 — Sanitised conceptual pipeline for KUMBH-SHIELD 2027. Internal infrastructure, feeds, and operational rules are intentionally omitted."

    if kind == "narco":
        svg = f"""<svg class="arch-svg" viewBox="0 0 760 210" role="img" aria-label="Sanitised conceptual pipeline for NARCO-INTEL">{defs}
          <rect x="14" y="14" width="732" height="182" rx="8" fill="none" stroke="var(--line)" stroke-dasharray="4 5"/>
          <text x="380" y="34" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="var(--ink-subtle)">SANITISED LOCAL NLP PIPELINE (SYNTHETIC LABELS — NO LIVE DATA)</text>
          {box(34, 62, 146, 74, "Raw Text Streams", "unstructured input")}
          {box(218, 62, 148, 74, "PyTorch Embeddings", "local encoding", True)}
          {box(404, 62, 156, 74, "Clustering & Alerts", "similarity · drift")}
          {box(598, 62, 128, 74, "Analyst Brief", "local LLM summary")}
          {arrow(180, 99, 216, 99)}
          {arrow(366, 99, 402, 99)}
          {arrow(560, 99, 596, 99)}
          <text x="380" y="170" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="var(--ink-subtle)">Fully offline inference boundary · Grouping precedes summarisation for traceability</text>
        </svg>"""
        return svg, "Fig. 1 — Sanitised conceptual pipeline for NARCO-INTEL. No private datasets, model weights, or deployment endpoints are disclosed."

    if kind == "tracker":
        svg = f"""<svg class="arch-svg" viewBox="0 0 760 230" role="img" aria-label="Client-first architecture diagram for My Accountability Tracker 2027">{defs}
          {box(30, 32, 220, 110, "React + TypeScript SPA", "8 views · Tailwind · Vite", True)}
          {box(300, 32, 195, 68, "IndexedDB (Default)", "local multi-profile store")}
          {box(300, 118, 195, 68, "JSON / CSV Export", "portable user backups")}
          {box(545, 32, 185, 68, "Firebase (Optional)", "Auth + Firestore rules")}
          {box(545, 118, 185, 68, "Notifications API", "tab-local reminders")}
          {arrow(250, 66, 298, 66)}
          {arrow(250, 112, 298, 152, True)}
          {arrow(495, 66, 543, 66, True)}
          {arrow(250, 128, 543, 180, True)}
          <text x="380" y="212" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="var(--ink-subtle)">Local-first persistence works offline with zero account; cloud sync is strictly opt-in</text>
        </svg>"""
        return svg, "Fig. 1 — Local-first client architecture of My Accountability Tracker 2027 separating IndexedDB persistence from optional Firebase sync."

    if kind == "macchanger":
        svg = f"""<svg class="arch-svg" viewBox="0 0 720 155" role="img" aria-label="Execution flow for macchanger utility">{defs}
          {box(24, 36, 148, 68, "Configure", "eth0 · new_mac")}
          {box(208, 36, 144, 68, "ifconfig down", "halt interface")}
          {box(388, 36, 154, 68, "hw ether set", "assign address", True)}
          {box(578, 36, 118, 68, "ifconfig up", "resume link")}
          {arrow(172, 70, 206, 70)}
          {arrow(352, 70, 386, 70)}
          {arrow(542, 70, 576, 70)}
          <text x="360" y="134" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="var(--ink-subtle)">Sequential subprocess.run([...]) calls without shell interpolation (lab use only)</text>
        </svg>"""
        return svg, "Fig. 1 — Three-step Linux interface reset flow executed by macchanger.py."

    if kind == "editor":
        svg = f"""<svg class="arch-svg" viewBox="0 0 720 155" role="img" aria-label="Component flow for my-own-text-editor">{defs}
          {box(36, 36, 190, 68, "Tkinter Event Loop", "grid layout · buttons")}
          {box(266, 36, 190, 68, "Text Widget Buffer", "plain-text editing", True)}
          {box(496, 36, 190, 68, "OS File Dialogs", "open / save UTF-8")}
          {arrow(226, 70, 264, 70)}
          {arrow(456, 70, 494, 70)}
          <text x="360" y="134" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="var(--ink-subtle)">Zero external dependencies — built strictly on Python standard library tkinter</text>
        </svg>"""
        return svg, "Fig. 1 — Component layout of the single-file Tkinter plain-text editor."

    svg = f"""<svg class="arch-svg" viewBox="0 0 720 155" role="img" aria-label="Notebook workflow for Simple-Linear-Regression">{defs}
      {box(36, 36, 185, 68, "Tabular Dataset", "feature · target")}
      {box(265, 36, 185, 68, "Linear Fit", "ordinary least squares", True)}
      {box(494, 36, 185, 68, "Inspection & Plot", "residuals · trendline")}
      {arrow(221, 70, 263, 70)}
      {arrow(450, 70, 492, 70)}
      <text x="360" y="134" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="var(--ink-subtle)">Archived undergraduate coursework notebook (Python · Jupyter)</text>
    </svg>"""
    return svg, "Fig. 1 — Linear regression workflow inside Simple_linear_regression.ipynb."


def render_focus_cards():
    cards = []
    for f in DATA["research_focus"]:
        f_url = f.get("url", "/research/")
        topics_html = "".join(
            f'<li><a href="{esc(t["url"])}">{esc(t["label"])}</a></li>'
            for t in f.get("topic_links", [{"label": x, "url": f_url} for x in f["topics"]])
        )
        cards.append(
            f"""        <article class="focus-card focus-card-link" data-card-href="{esc(f_url)}">
          <h3><a href="{esc(f_url)}">{esc(f['title'])}</a></h3>
          <p>{esc(f['summary'])}</p>
          <ul class="focus-topics">
            {topics_html}
          </ul>
        </article>"""
        )
    return "\n".join(cards)


# --------------------------------------------------------------------------
# Page Builders
# --------------------------------------------------------------------------
def build_home():
    focus_cards = render_focus_cards()

    featured_projects = [p for p in DATA["projects"] if p.get("featured")]
    work_rows = []
    for p in featured_projects:
        extra_links = ""
        if p.get("live_url"):
            extra_links += f'<a href="{esc(p["live_url"])}" target="_blank" rel="noopener noreferrer">Live demo {ICONS["ext"]}</a>'
        if p.get("repo_url"):
            extra_links += f'<a href="{esc(p["repo_url"])}" target="_blank" rel="noopener noreferrer">GitHub {ICONS["ext"]}</a>'
        work_rows.append(
            f"""        <article class="work-row" data-card-href="/projects/{esc(p['slug'])}/">
          <div class="work-meta">
            <a href="/projects/?q={qparam(p['year'].split('–')[0])}" class="meta-link" title="Projects from {esc(p['year'])}">{esc(p['year'])}</a>
            {badge_for_visibility(p['visibility'])}
          </div>
          <div class="work-body">
            <h3><a href="/projects/{esc(p['slug'])}/">{esc(p['title'])}</a></h3>
            <p class="work-summary">{esc(p['summary'])}</p>
            {stack_chips(p['stack'])}
            <div class="work-links">
              <a href="/projects/{esc(p['slug'])}/">Read technical write-up →</a>
              {extra_links}
            </div>
          </div>
        </article>"""
        )

    featured_writing = [a for a in DATA["writing"] if a.get("featured")][:6]
    writing_rows = []
    for a in featured_writing:
        ext_attr = ' data-card-external="true"' if a["external"] else ""
        src_url = f"/blog/?source={qparam(a['source'])}"
        yr_url = f"/blog/?year={qparam(a['year'])}"
        writing_rows.append(
            f"""        <article class="writing-row" data-card-href="{esc(a['url'])}"{ext_attr}>
          <div class="writing-meta-col">
            <a href="{yr_url}" class="meta-link" title="Filter {esc(a['year'])} writing">{esc(a['display_date'])}</a>
            <span><a href="{src_url}" class="meta-link">{esc(a['source'])}</a> · {esc(a['read_time'])}</span>
          </div>
          <div class="writing-content">
            <h3><a href="{esc(a['url'])}"{' target="_blank" rel="noopener noreferrer"' if a['external'] else ''}>{esc(a['title'])}{(' ' + ICONS['ext']) if a['external'] else ''}</a></h3>
            <p>{esc(a['summary'])}</p>
            <div class="chip-row" style="margin-bottom:0;">
              <a href="/blog/?q={qparam(a['kind'])}" class="badge badge-neutral">{esc(a['kind'])}</a>
              {"".join(f'<a href="/blog/?cat={qparam(c)}" class="chip-link">{esc(c)}</a>' for c in a['categories'][:3])}
            </div>
          </div>
        </article>"""
        )

    ctf_rows = "\n".join(
        f"""        <div class="compact-row" data-card-href="{esc(c.get('url', '/achievements/#ctf'))}"{' data-card-external="true"' if str(c.get('url','')).startswith('http') else ''}>
          <a href="/achievements/#ctf" class="compact-key">{esc(c['rank'])}</a>
          <span class="compact-title"><a href="{esc(c.get('url', '/achievements/#ctf'))}"{' target="_blank" rel="noopener noreferrer"' if str(c.get('url','')).startswith('http') else ''}>{esc(c['event'])}{(' ' + ICONS['ext']) if str(c.get('url','')).startswith('http') else ''}</a></span>
          <span class="compact-note"><a href="{esc(c.get('org_url', '/achievements/#ctf'))}"{' target="_blank" rel="noopener noreferrer"' if str(c.get('org_url','')).startswith('http') else ''}>{esc(c['detail'])}</a></span>
        </div>"""
        for c in DATA["ctf_results"]
    )
    award_rows = "\n".join(
        f"""        <div class="compact-row" data-card-href="{esc(a.get('url', '/achievements/#awards'))}"{' data-card-external="true"' if str(a.get('url','')).startswith('http') else ''}>
          <a href="/achievements/#awards" class="compact-key">Award</a>
          <span class="compact-title"><a href="{esc(a.get('url', '/achievements/#awards'))}"{' target="_blank" rel="noopener noreferrer"' if str(a.get('url','')).startswith('http') else ''}>{esc(a['title'])}{(' ' + ICONS['ext']) if str(a.get('url','')).startswith('http') else ''}</a></span>
          <span class="compact-note">{esc(a['detail'])}</span>
        </div>"""
        for a in DATA["awards"][:2]
    )

    news_items = "\n".join(
        f"""        <details class="news-item">
          <summary>
            <span class="news-summary-left">
              <span class="news-title">{esc(n['title'])}</span>
              <span class="news-date">{esc(n['date'])}</span>
            </span>
            {ICONS["arrow_right"]}
          </summary>
          <div class="news-body">
            <p>{esc(n['body'])} <a href="{esc(n['link_url'])}">{esc(n['link_label'])} →</a></p>
          </div>
        </details>"""
        for n in DATA["news"][:4]
    )

    total_writing = len(DATA["writing"])
    body = f"""    <div class="container">
      <section class="hero" aria-label="Introduction">
        <div>
          <p class="eyebrow"><a href="/contact/" class="eyebrow-link">Open to International PhD 2028 &amp; Research Collaborations →</a></p>
          <h1 class="hero-name">{esc(SITE['name'])}</h1>
          <p class="hero-title"><a href="/research/" class="meta-link">Security Researcher</a> | <a href="/blog/?cat=ai+security" class="meta-link">AI Security</a> | <a href="/blog/?cat=systems+security" class="meta-link">Systems Security</a></p>
          <p class="hero-headline">{esc(SITE['headline'])}</p>
          <p class="hero-intro">{esc(SITE['intro'])}</p>
          <ul class="affiliation-list">
            <li>M.Tech @ <a href="{esc(LINKS['iitr'])}" target="_blank" rel="noopener noreferrer">IIT Roorkee</a></li>
            <li>Former Threat Researcher @ <a href="{esc(LINKS['izoologic'])}" target="_blank" rel="noopener noreferrer">iZOOlogic</a></li>
            <li>Founder, <a href="{esc(LINKS['ycf'])}" target="_blank" rel="noopener noreferrer">YCF Team</a></li>
          </ul>
          <div class="btn-row">
            <a href="/research/" class="btn btn-primary">View Research</a>
            <a href="/projects/" class="btn btn-secondary">Explore Projects</a>
            <a href="/contact/" class="btn btn-ghost">Contact Me</a>
          </div>
        </div>

        <figure class="stix-figure">
          <svg id="stix-graph" class="stix-svg" viewBox="0 0 460 440" role="img" aria-labelledby="stix-caption">
            <title>Interactive STIX 2.1 threat intelligence graph</title>
          </svg>
          <figcaption id="stix-caption" class="stix-caption">STIX 2.1 threat intelligence graph — click any node or relationship legend to trace connections.</figcaption>
          <div class="stix-legend" role="group" aria-label="Highlight STIX relationship type">
            <button type="button" class="stix-legend-btn" data-stix-edge-type="uses" aria-pressed="false"><span class="stix-swatch" style="background: var(--uses);"></span>uses</button>
            <button type="button" class="stix-legend-btn" data-stix-edge-type="targets" aria-pressed="false"><span class="stix-swatch" style="background: var(--targets);"></span>targets</button>
            <button type="button" class="stix-legend-btn" data-stix-edge-type="indicates" aria-pressed="false"><span class="stix-swatch" style="background: var(--indicates);"></span>indicates</button>
            <button type="button" class="stix-legend-btn" data-stix-edge-type="other" aria-pressed="false"><span class="stix-swatch" style="background: var(--other);"></span>other</button>
          </div>
          <details class="why-disclosure">
            <summary>Why STIX 2.1?</summary>
            <p>STIX 2.1 models threat intelligence as explicit objects and typed relationships—helping analysts trace what used what, what it targeted, and why an alert fired instead of relying on loose indicators. <a href="/research/#provenance-aware-cti">Read research direction →</a></p>
          </details>
        </figure>
      </section>

      <section class="home-section section-rule" aria-labelledby="focus-heading">
        <div class="section-head">
          <h2 id="focus-heading" class="section-heading">Research Focus</h2>
          <a href="/research/#directions" class="section-more">Current research directions →</a>
        </div>
        <div class="focus-grid">
{focus_cards}
        </div>
      </section>

      <section class="home-section section-rule" aria-labelledby="projects-heading">
        <div class="section-head">
          <h2 id="projects-heading" class="section-heading">Featured Projects</h2>
          <a href="/projects/" class="section-more">All {len(DATA['projects'])} projects &amp; archive →</a>
        </div>
        <div class="work-list">
{"".join(work_rows)}
        </div>
      </section>

      <section class="home-section section-rule" aria-labelledby="writing-heading">
        <div class="section-head">
          <h2 id="writing-heading" class="section-heading">Selected Publications &amp; Technical Writing</h2>
          <a href="/blog/" class="section-more">Browse all {total_writing} entries →</a>
        </div>
        <div class="work-list">
{"".join(writing_rows)}
        </div>
      </section>

      <section class="home-section section-rule" aria-labelledby="achievements-heading">
        <div class="section-head">
          <h2 id="achievements-heading" class="section-heading">Selected Achievements</h2>
          <a href="/achievements/" class="section-more">Full achievements &amp; certs →</a>
        </div>
        <div class="compact-list">
{award_rows}
{ctf_rows}
        </div>
      </section>

      <section class="home-section section-rule" aria-labelledby="news-heading">
        <div class="section-head">
          <h2 id="news-heading" class="section-heading">Recent Updates</h2>
        </div>
        <div class="news-list">
{news_items}
        </div>
      </section>

      <section class="home-section section-rule" aria-labelledby="contact-cta-heading">
        <div class="cta-panel">
          <div>
            <h2 id="contact-cta-heading">Interested in collaborating or discussing PhD 2028 opportunities?</h2>
            <p>I welcome conversations about <a href="/blog/?cat=ai+security">AI security</a>, <a href="/blog/?cat=systems+security">systems security</a>, <a href="/research/#provenance-aware-cti">threat intelligence provenance</a>, open-source tooling, and research engineering roles.</p>
          </div>
          <div class="btn-row" style="margin:0;">
            <a href="mailto:{esc(SITE['email'])}" class="btn btn-primary">Email Me</a>
            <button type="button" class="copy-email-btn" data-copy-text="{esc(SITE['email'])}">Copy email</button>
            <a href="/contact/" class="btn btn-secondary">Contact Details</a>
          </div>
        </div>
      </section>
    </div>"""

    write_file(
        "index.html",
        render_page(
            f"{SITE['name']} | {SITE['title_tag']}",
            "Yuvraj Badgoti — Security researcher and M.Tech student at IIT Roorkee. Research in AI security, systems security, reverse engineering, cryptography, and intelligent cyber defence.",
            "home",
            body,
            "/",
            jsonld={
                "@context": "https://schema.org",
                "@graph": [
                    person_jsonld(),
                    {
                        "@type": "WebSite",
                        "name": SITE["name"],
                        "url": f"{SITE_URL}/",
                        "description": SITE["headline"],
                    },
                ],
            },
        ),
    )


def build_about():
    edu_rows = "\n".join(
        f"""        <div class="timeline-row">
          <div class="timeline-meta">{esc(e['dates'])}<span class="location">{esc(e['location'])}</span></div>
          <div class="timeline-content">
            <h3>{esc(e['degree'])}</h3>
            <p class="timeline-org"><a href="{esc(e['url'])}" target="_blank" rel="noopener noreferrer">{esc(e['institution'])} {ICONS['ext']}</a></p>
            <p class="entry-desc" style="margin:0;">{esc(e['note'])}</p>
          </div>
        </div>"""
        for e in DATA["education"]
    )
    body = f"""    <article class="narrow">
      <p class="eyebrow"><a href="/" class="eyebrow-link">← Home</a></p>
      <h1 class="page-title">About</h1>
      <div class="prose">
        <p>I am a security researcher with a background in computer science and artificial intelligence, currently pursuing an M.Tech at <a href="{esc(LINKS['iitr'])}" target="_blank" rel="noopener noreferrer">IIT Roorkee</a> after earning my B.Tech in Computer Science (AI) at <a href="{esc(LINKS['anand_ice'])}" target="_blank" rel="noopener noreferrer">Anand International College of Engineering</a> in Jaipur, Rajasthan.</p>
        <p>From January 2024 to June 2026 I worked as a Threat Researcher at <a href="{esc(LINKS['izoologic'])}" target="_blank" rel="noopener noreferrer">iZOOlogic</a>, monitoring surface, deep, and dark web sources and publishing <a href="/blog/?source=izoologic">advisories and investigations</a> covering underground forums, ransomware groups, phishing campaigns, and AI-agent black markets. Earlier, I worked as a Cyber Security Engineer at <a href="https://www.iitjammu.ac.in/" target="_blank" rel="noopener noreferrer">IIT Jammu</a> on a <a href="https://www.drdo.gov.in/" target="_blank" rel="noopener noreferrer">DRDO</a>-sponsored project involving custom-kernel virtual machines, C2 prototyping, and Microsoft Office CVE analysis.</p>
        <p>Alongside threat research, I build open-source and sanitised private security systems (<a href="/projects/accountability-tracker-2027/">My Accountability Tracker 2027</a>, <a href="/projects/kumbh-shield/">KUMBH-SHIELD 2027</a>, <a href="/projects/narco-intel/">NARCO-INTEL</a>), analyse anonymity networks such as <a href="/blog/tor-relay-network-analysis/">Tor</a>, solve and publish <a href="/blog/?cat=ctf+writeups">reverse engineering and cryptography CTF write-ups</a>, founded <a href="{esc(LINKS['ycf'])}" target="_blank" rel="noopener noreferrer">YCF Team</a>, and teach cybersecurity on <a href="{esc(LINKS['youtube'])}" target="_blank" rel="noopener noreferrer">YouTube</a>.</p>
        <p>My long-term goal is academic research in <a href="/research/#ai-security">AI security</a>, <a href="/research/#systems-security">systems security</a>, and <a href="/research/#intelligent-cyber-defence">intelligent cyber defence</a>—including international PhD opportunities for 2028. What connects every project is a single question: how do we build security mechanisms whose conclusions stay verifiable under adversarial pressure?</p>
      </div>

      <section id="education" class="sub-section">
        <h2>Education</h2>
        <div class="timeline">
{edu_rows}
        </div>
      </section>

      <section id="contact" class="sub-section">
        <h2>Contact</h2>
        <div class="prose">
          <p>Email is the best way to reach me regarding PhD 2028 supervision, research collaborations, and engineering roles. See the <a href="/contact/">contact page</a> for full links.</p>
        </div>
        <dl class="pairs-list">
          <div class="pair-row"><dt class="pair-key">Email</dt><dd class="pair-value" style="display:flex;flex-wrap:wrap;gap:0.75rem;align-items:center;"><a href="mailto:{esc(SITE['email'])}">{esc(SITE['email'])}</a><button type="button" class="copy-email-btn" data-copy-text="{esc(SITE['email'])}">Copy</button></dd></div>
          <div class="pair-row"><dt class="pair-key">GitHub</dt><dd class="pair-value"><a href="{esc(LINKS['github'])}" target="_blank" rel="noopener noreferrer">github.com/yuvrajbadgoti {ICONS['ext']}</a></dd></div>
          <div class="pair-row"><dt class="pair-key">LinkedIn</dt><dd class="pair-value"><a href="{esc(LINKS['linkedin'])}" target="_blank" rel="noopener noreferrer">linkedin.com/in/yuvrajbadgoti {ICONS['ext']}</a></dd></div>
          <div class="pair-row"><dt class="pair-key">YouTube</dt><dd class="pair-value"><a href="{esc(LINKS['youtube'])}" target="_blank" rel="noopener noreferrer">@yuvrajbadgoti {ICONS['ext']}</a></dd></div>
          <div class="pair-row"><dt class="pair-key">Medium</dt><dd class="pair-value"><a href="{esc(LINKS['medium'])}" target="_blank" rel="noopener noreferrer">@yuvrajbadgoti {ICONS['ext']}</a></dd></div>
          <div class="pair-row"><dt class="pair-key">X</dt><dd class="pair-value"><a href="{esc(LINKS['x'])}" target="_blank" rel="noopener noreferrer">@crownprince0010 {ICONS['ext']}</a></dd></div>
        </dl>
      </section>
    </article>"""
    write_file(
        "about/index.html",
        render_page(
            f"About | {SITE['name']}",
            "About Yuvraj Badgoti — M.Tech student at IIT Roorkee, B.Tech from Anand International College of Engineering (Jaipur), former Threat Researcher at iZOOlogic, and YCF founder.",
            "about",
            body,
            "/about/",
        ),
    )


def build_contact():
    body = f"""    <article class="narrow">
      <p class="eyebrow"><a href="/" class="eyebrow-link">← Home</a></p>
      <h1 class="page-title">Contact</h1>
      <p class="page-subtitle">The best way to reach me is <a href="mailto:{esc(SITE['email'])}">{esc(SITE['email'])}</a>. <button type="button" class="copy-email-btn" data-copy-text="{esc(SITE['email'])}" style="margin-left:0.4rem;">Copy email</button></p>

      <section class="sub-section" style="margin-top:2rem;">
        <h2>Good reasons to write</h2>
        <ul class="bullet-list" style="font-size:1rem;">
          <li><strong>PhD 2028 &amp; academic collaborations:</strong> <a href="/blog/?cat=ai+security">AI security</a>, <a href="/research/#agent-ecosystems">LLM/agent robustness</a>, <a href="/blog/?cat=systems+security">systems security</a>, <a href="/blog/?cat=reverse+engineering">binary analysis</a>, or <a href="/research/#provenance-aware-cti">threat intelligence provenance</a>.</li>
          <li><strong>Research &amp; security engineering roles:</strong> threat research, <a href="/blog/?cat=malware+analysis">malware analysis</a>, detection engineering, <a href="/blog/?cat=reverse+engineering">reverse engineering</a>, or <a href="/projects/kumbh-shield/">applied AI security</a>.</li>
          <li><strong>Open-source &amp; technical consulting:</strong> tooling collaboration on <a href="{esc(LINKS['github'])}" target="_blank" rel="noopener noreferrer">GitHub</a>, security reviews, or sanitised prototype discussions.</li>
          <li><strong>Talks, workshops &amp; CTFs:</strong> university sessions, <a href="/blog/?cat=ctf+writeups">crypto/RE challenge write-ups</a>, or collaborating with <a href="{esc(LINKS['ycf'])}" target="_blank" rel="noopener noreferrer">YCF Team</a>.</li>
        </ul>
      </section>

      <section class="sub-section">
        <h2>Profiles &amp; Links</h2>
        <dl class="pairs-list">
          <div class="pair-row"><dt class="pair-key">Email</dt><dd class="pair-value" style="display:flex;flex-wrap:wrap;gap:0.75rem;align-items:center;"><a href="mailto:{esc(SITE['email'])}">{esc(SITE['email'])}</a><button type="button" class="copy-email-btn" data-copy-text="{esc(SITE['email'])}">Copy</button></dd></div>
          <div class="pair-row"><dt class="pair-key">GitHub</dt><dd class="pair-value"><a href="{esc(LINKS['github'])}" target="_blank" rel="noopener noreferrer">github.com/yuvrajbadgoti {ICONS['ext']}</a></dd></div>
          <div class="pair-row"><dt class="pair-key">LinkedIn</dt><dd class="pair-value"><a href="{esc(LINKS['linkedin'])}" target="_blank" rel="noopener noreferrer">linkedin.com/in/yuvrajbadgoti {ICONS['ext']}</a></dd></div>
          <div class="pair-row"><dt class="pair-key">YouTube</dt><dd class="pair-value"><a href="{esc(LINKS['youtube'])}" target="_blank" rel="noopener noreferrer">@yuvrajbadgoti {ICONS['ext']}</a> · <a href="{esc(LINKS['playlist_ctf'])}" target="_blank" rel="noopener noreferrer">CTF playlist</a> · <a href="{esc(LINKS['playlist_ceh'])}" target="_blank" rel="noopener noreferrer">CEH playlist</a></dd></div>
          <div class="pair-row"><dt class="pair-key">Medium</dt><dd class="pair-value"><a href="{esc(LINKS['medium'])}" target="_blank" rel="noopener noreferrer">@yuvrajbadgoti {ICONS['ext']}</a></dd></div>
          <div class="pair-row"><dt class="pair-key">YCF Team</dt><dd class="pair-value"><a href="{esc(LINKS['ycf'])}" target="_blank" rel="noopener noreferrer">ycfteam.in {ICONS['ext']}</a></dd></div>
          <div class="pair-row"><dt class="pair-key">X</dt><dd class="pair-value"><a href="{esc(LINKS['x'])}" target="_blank" rel="noopener noreferrer">@crownprince0010 {ICONS['ext']}</a></dd></div>
          <div class="pair-row"><dt class="pair-key">RSS Feed</dt><dd class="pair-value"><a href="/feed.xml">yuvrajbadgoti.github.io/feed.xml</a></dd></div>
        </dl>
      </section>
    </article>"""
    write_file(
        "contact/index.html",
        render_page(
            f"Contact | {SITE['name']}",
            "Contact Yuvraj Badgoti for PhD 2028 opportunities, academic research collaborations, AI and systems security roles, and CTF or speaking invitations.",
            "contact",
            body,
            "/contact/",
        ),
    )


def build_experience():
    def format_bullet(b):
        repls = [
            ("archived on the Writing page.", 'archived on the <a href="/blog/?source=izoologic">iZOOlogic advisories archive →</a>.'),
            ("MITRE ATT&CK.", '<a href="https://attack.mitre.org/" target="_blank" rel="noopener noreferrer">MITRE ATT&amp;CK</a>.'),
            ("DRDO.", '<a href="https://www.drdo.gov.in/" target="_blank" rel="noopener noreferrer">DRDO</a>.'),
            ("cryptography and reverse engineering CTF writeups", '<a href="/blog/?cat=ctf+writeups">cryptography and reverse engineering CTF write-ups</a>'),
            ("CTF walkthroughs", f'<a href="{LINKS["playlist_ctf"]}" target="_blank" rel="noopener noreferrer">CTF walkthroughs</a>'),
            ("CEH preparation", f'<a href="{LINKS["playlist_ceh"]}" target="_blank" rel="noopener noreferrer">CEH preparation</a>'),
        ]
        out = esc(b)
        for plain, linked in repls:
            out = out.replace(esc(plain), linked)
        return out

    def render_role(r):
        org = (
            f'<a href="{esc(r["url"])}" target="_blank" rel="noopener noreferrer">{esc(r["org"])} {ICONS["ext"]}</a>'
            if r.get("url")
            else esc(r["org"])
        )
        bullets = "".join(f"<li>{format_bullet(b)}</li>" for b in r["bullets"])
        return f"""        <div class="timeline-row">
          <div class="timeline-meta">{esc(r['dates'])}<span class="location">{esc(r['location'])}</span></div>
          <div class="timeline-content">
            <h3>{esc(r['role'])}</h3>
            <p class="timeline-org">{org}</p>
            <ul class="bullet-list">{bullets}</ul>
          </div>
        </div>"""

    work_html = "\n".join(render_role(r) for r in DATA["experience"])
    comm_html = "\n".join(render_role(r) for r in DATA["community"])
    edu_html = "\n".join(
        f"""        <div class="timeline-row">
          <div class="timeline-meta">{esc(e['dates'])}<span class="location">{esc(e['location'])}</span></div>
          <div class="timeline-content">
            <h3>{esc(e['degree'])}</h3>
            <p class="timeline-org"><a href="{esc(e['url'])}" target="_blank" rel="noopener noreferrer">{esc(e['institution'])} {ICONS['ext']}</a></p>
            <p class="entry-desc" style="margin:0;">{esc(e['note'])}</p>
          </div>
        </div>"""
        for e in DATA["education"]
    )

    body = f"""    <article class="narrow">
      <p class="eyebrow"><a href="/" class="eyebrow-link">← Home</a></p>
      <h1 class="page-title">Experience &amp; Education</h1>
      <p class="page-subtitle">Threat research, security engineering, community leadership, and academic background.</p>

      <section id="work" class="sub-section" style="margin-top:2rem;">
        <h2>Professional Experience</h2>
        <div class="timeline">
{work_html}
        </div>
        <aside class="caveat-box" aria-labelledby="overlap-note">
          <h2 id="overlap-note">Timeline note</h2>
          <p>The listed dates for <a href="{esc(LINKS['izoologic'])}" target="_blank" rel="noopener noreferrer"><strong>iZOOlogic</strong></a> (Jan 2024 – June 2026) and <a href="https://www.iitjammu.ac.in/" target="_blank" rel="noopener noreferrer"><strong>IIT Jammu</strong></a> (June 2023 – Sept 2024) overlap between January and September 2024. Both intervals are shown transparently exactly as originally recorded without inferring or inventing an explanation.</p>
        </aside>
      </section>

      <section id="education" class="sub-section">
        <h2>Education</h2>
        <div class="timeline">
{edu_html}
        </div>
      </section>

      <section id="community" class="sub-section">
        <h2>Community &amp; Teaching</h2>
        <div class="timeline">
{comm_html}
        </div>
      </section>
    </article>"""
    write_file(
        "experience/index.html",
        render_page(
            f"Experience & Education | {SITE['name']}",
            "Professional timeline and education of Yuvraj Badgoti: IIT Roorkee, Anand International College of Engineering, iZOOlogic, IIT Jammu, Cyber Secured India, YCF Team, and YouTube.",
            "experience",
            body,
            "/experience/",
        ),
    )


def build_research():
    focus_cards = render_focus_cards()

    direction_cards = []
    for d in DATA["research_directions"]:
        lit_items = []
        for x in d["literature"]:
            if isinstance(x, dict) and x.get("url"):
                lit_items.append(f'<li><a href="{esc(x["url"])}" target="_blank" rel="noopener noreferrer">{esc(x["label"])} {ICONS["ext"]}</a></li>')
            else:
                lbl = x["label"] if isinstance(x, dict) else x
                lit_items.append(f"<li>{esc(lbl)}</li>")
        refs = " · ".join(
            f'<a href="{esc(r["url"])}"{(" target=\"_blank\" rel=\"noopener noreferrer\"" if r["url"].startswith("http") else "")}>{esc(r["label"])}</a>'
            for r in d["references"]
        )
        direction_cards.append(
            f"""        <article class="direction-card" id="{esc(d['id'])}">
          <div class="direction-head">
            <h3><a href="#{esc(d['id'])}" style="color:var(--ink);">{esc(d['title'])}</a></h3>
            <a href="#publications" class="badge badge-neutral">{esc(d['status'])}</a>
          </div>
          <dl class="direction-grid">
            <dt>Research question</dt><dd>{esc(d['question'])}</dd>
            <dt>Motivation</dt><dd>{esc(d['motivation'])}</dd>
            <dt>Technical approach</dt><dd>{esc(d['approach'])}</dd>
            <dt>Related literature</dt><dd><ul>{"".join(lit_items)}</ul></dd>
            <dt>Progress</dt><dd>{esc(d['progress'])}</dd>
            <dt>Findings</dt><dd>{esc(d['findings'])}</dd>
            <dt>References</dt><dd>{refs}</dd>
          </dl>
        </article>"""
        )

    project_items = [
        f"""        <article class="entry-item" data-card-href="/projects/{esc(p['slug'])}/" data-filter-item="research" data-categories="Research projects,{esc(p['category'])}">
          <div class="entry-top">
            <h3><a href="/projects/{esc(p['slug'])}/">{esc(p['title'])}</a></h3>
            {badge_for_visibility(p['visibility'])}
          </div>
          <p class="entry-desc">{esc(p['summary'])}</p>
          {stack_chips(p['stack'])}
          <div class="entry-meta"><span>Research project</span><span>{esc(p['year'])}</span></div>
        </article>"""
        for p in DATA["projects"]
        if p["slug"] in ("kumbh-shield", "narco-intel")
    ]

    writing_items = []
    for a in DATA["writing"]:
        cats = ["Technical notes"]
        if a["source"] == "iZOOlogic":
            cats.append("Industry advisories")
        if "CTF Writeups" in a["categories"]:
            cats.append("CTF writeups")
        cats.extend(a["categories"])
        ext_attr = ' data-card-external="true"' if a["external"] else ""
        writing_items.append(
            f"""        <article class="entry-item" data-card-href="{esc(a['url'])}"{ext_attr} data-filter-item="research" data-categories="{esc(','.join(dict.fromkeys(cats)))}">
          <div class="entry-top">
            <h3><a href="{esc(a['url'])}"{' target="_blank" rel="noopener noreferrer"' if a['external'] else ''}>{esc(a['title'])}{(' ' + ICONS['ext']) if a['external'] else ''}</a></h3>
            <a href="/blog/?q={qparam(a['kind'])}" class="badge badge-neutral">{esc(a['kind'])}</a>
          </div>
          <p class="entry-desc">{esc(a['summary'])}</p>
          {cat_chips(a['categories'])}
          <div class="entry-meta">
            <a href="/blog/?source={qparam(a['source'])}" class="meta-link">{esc(a['source'])}</a>
            <a href="/blog/?year={qparam(a['year'])}" class="meta-link">{esc(a['display_date'])}</a>
            <span>{esc(a['topic'])}</span>
          </div>
        </article>"""
        )

    tabs = [
        ("all", "All"),
        ("publications", "Peer-reviewed"),
        ("preprints", "Preprints"),
        ("working papers", "Working papers"),
        ("paper reproductions", "Paper reproductions"),
        ("research projects", "Research projects"),
        ("industry advisories", "Industry advisories"),
        ("ctf writeups", "CTF writeups"),
        ("technical notes", "Technical notes"),
    ]
    tab_btns = "\n".join(
        f'            <button type="button" class="filter-btn" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{label}</button>'
        for k, label in tabs
    )

    body = f"""    <div class="container" style="padding-top:3.25rem;padding-bottom:5rem;">
      <p class="eyebrow"><a href="/" class="eyebrow-link">← Home</a></p>
      <h1 class="page-title">Research</h1>
      <p class="page-subtitle">I investigate how machine learning systems, compiled software, and anonymity networks behave under adversarial conditions—building structured, verifiable mechanisms for defence. <em>No peer-reviewed papers are published yet; industry advisories, technical notes, CTF studies, and private prototypes are clearly labelled below.</em></p>

      <section id="interests" class="sub-section" style="margin-top:2rem;">
        <h2>Research Interests</h2>
        <div class="focus-grid">
{focus_cards}
        </div>
      </section>

      <section id="directions" class="sub-section">
        <h2>Current Research Directions</h2>
        <div class="direction-list">
{"".join(direction_cards)}
        </div>
      </section>

      <section id="publications" class="sub-section">
        <h2>Publications, Advisories, Notes &amp; Projects</h2>
        <div class="filter-panel" data-filter-group="research">
          <div class="filter-tabs" role="group" aria-label="Filter research outputs">
{tab_btns}
          </div>
          <div class="filter-status-row">
            <span data-filter-count="research" aria-live="polite"></span>
            <button type="button" class="filter-reset" data-filter-reset="research" hidden>Reset filter</button>
          </div>
        </div>
        <div class="entry-list">
{"".join(project_items + writing_items)}
        </div>
        <p class="empty-state" data-filter-empty="research" hidden>No published items exist in this category yet. Peer-reviewed publications, preprints, and working papers will be listed here once publicly available.</p>
      </section>
    </div>"""
    write_file(
        "research/index.html",
        render_page(
            f"Research | {SITE['name']}",
            "Research profile of Yuvraj Badgoti: AI security, systems security, intelligent cyber defence, current research directions, advisories, technical notes, and prototypes.",
            "research",
            body,
            "/research/",
        ),
    )


def build_projects():
    items_html = []
    for p in DATA["projects"]:
        links = [f'<a href="/projects/{esc(p["slug"])}/">Technical write-up →</a>']
        if p.get("live_url"):
            links.append(f'<a href="{esc(p["live_url"])}" target="_blank" rel="noopener noreferrer">Live demo {ICONS["ext"]}</a>')
        if p.get("repo_url"):
            links.append(f'<a href="{esc(p["repo_url"])}" target="_blank" rel="noopener noreferrer">GitHub {ICONS["ext"]}</a>')
        items_html.append(
            f"""        <article class="entry-item" data-card-href="/projects/{esc(p['slug'])}/" data-filter-item="projects" data-categories="{esc(p['category'] + ',' + p['visibility'])}" data-search-text="{esc(p['title'] + ' ' + p['summary'] + ' ' + ' '.join(p['stack']) + ' ' + p['category'] + ' ' + p['visibility'] + ' ' + p['year'])}">
          <div class="entry-top">
            <h3><a href="/projects/{esc(p['slug'])}/">{esc(p['title'])}</a></h3>
            {badge_for_visibility(p['visibility'])}
            <a href="/projects/?cat={qparam(p['category'])}" class="badge badge-neutral">{esc(p['category'])}</a>
          </div>
          <p class="entry-desc">{esc(p['summary'])}</p>
          {stack_chips(p['stack'])}
          <div class="entry-meta">
            <a href="/projects/?q={qparam(p['year'].split('–')[0])}" class="meta-link">{esc(p['year'])}</a>
            {" ".join(links)}
          </div>
        </article>"""
        )

    earlier_rows = "\n".join(
        f"""        <div class="entry-item" data-card-href="{esc(r['url'])}" data-card-external="true">
          <div class="entry-top">
            <h3><a href="{esc(r['url'])}" target="_blank" rel="noopener noreferrer">{esc(r['name'])} {ICONS['ext']}</a></h3>
            <a href="{esc(LINKS['github'])}" target="_blank" rel="noopener noreferrer" class="badge badge-neutral">GitHub</a>
          </div>
          <p class="entry-desc" style="margin-bottom:0;">{esc(r['desc'])}</p>
        </div>"""
        for r in DATA["earlier_repos"]
    )

    tabs = [
        ("all", "All"),
        ("public", "Public"),
        ("private", "Private Gov."),
        ("threat intelligence", "Threat Intelligence"),
        ("applied ai", "Applied AI"),
        ("web app", "Web App"),
        ("security utility", "Security Utility"),
        ("utility", "Utility"),
    ]
    tab_btns = "\n".join(
        f'          <button type="button" class="filter-btn" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{label}</button>'
        for k, label in tabs
    )

    body = f"""    <article class="narrow">
      <p class="eyebrow"><a href="/" class="eyebrow-link">← Home</a></p>
      <h1 class="page-title">Projects</h1>
      <p class="page-subtitle">Public open-source repositories on <a href="{esc(LINKS['github'])}" target="_blank" rel="noopener noreferrer">GitHub</a> alongside sanitised overviews of private government security deployments. Click any badge, technology chip, or card to explore.</p>

      <div class="filter-panel" data-filter-group="projects">
        <div class="filter-top-row">
          <label for="project-search" class="sr-only">Search projects</label>
          <input type="search" id="project-search" class="text-input" placeholder="Search projects by name, stack, or keyword (e.g. Python, PyTorch, IndexedDB)..." data-filter-search="projects">
        </div>
        <div class="filter-tabs" role="group" aria-label="Filter projects">
{tab_btns}
        </div>
        <div class="filter-status-row">
          <span data-filter-count="projects" aria-live="polite"></span>
          <button type="button" class="filter-reset" data-filter-reset="projects" hidden>Reset filter</button>
        </div>
      </div>

      <div class="entry-list">
{"".join(items_html)}
      </div>
      <p class="empty-state" data-filter-empty="projects" hidden>No projects match this filter.</p>

      <section class="sub-section">
        <h2>Earlier Public Repositories</h2>
        <p class="prose" style="margin-bottom:1.1rem;">Undergraduate C++ console applications retained on <a href="{esc(LINKS['github'])}" target="_blank" rel="noopener noreferrer">GitHub</a> for reference.</p>
        <div class="entry-list">
{earlier_rows}
        </div>
      </section>
    </article>"""
    write_file(
        "projects/index.html",
        render_page(
            f"Projects | {SITE['name']}",
            "Detailed technical write-ups of Yuvraj Badgoti's public open-source security projects and sanitised private government deployments.",
            "projects",
            body,
            "/projects/",
        ),
    )

    for p in DATA["projects"]:
        svg, caption = arch_diagram_svg(p["diagram"])
        live_row = (
            f'<div class="meta-table-row"><dt>Live demo</dt><dd><a href="{esc(p["live_url"])}" target="_blank" rel="noopener noreferrer">{esc(p["live_url"])} {ICONS["ext"]}</a></dd></div>\n'
            if p.get("live_url")
            else '<div class="meta-table-row"><dt>Live demo</dt><dd>Not publicly accessible (private deployment / CLI or notebook)</dd></div>\n'
        )
        repo_row = (
            f'<div class="meta-table-row"><dt>Repository</dt><dd><a href="{esc(p["repo_url"])}" target="_blank" rel="noopener noreferrer">{esc(p["repo_url"])} {ICONS["ext"]}</a></dd></div>\n'
            if p.get("repo_url")
            else '<div class="meta-table-row"><dt>Repository</dt><dd>Private government project (source code not public)</dd></div>\n'
        )
        challenges = "".join(f"<li>{esc(c)}</li>" for c in p["challenges"])
        decisions = "".join(f"<li>{esc(d)}</li>" for d in p["decisions"])
        limitations = "".join(f"<li>{esc(l)}</li>" for l in p["limitations"])
        future = "".join(f"<li>{esc(f)}</li>" for f in p["future"])

        jsonld = {
            "@context": "https://schema.org",
            "@type": "SoftwareSourceCode" if p.get("repo_url") else "CreativeWork",
            "name": p["title"],
            "description": p["summary"],
            "author": {"@type": "Person", "name": SITE["name"]},
            "url": f"{SITE_URL}/projects/{p['slug']}/",
        }
        if p.get("repo_url"):
            jsonld["codeRepository"] = p["repo_url"]

        detail = f"""    <article class="narrow">
      <a href="/projects/" class="back-link">← All projects</a>
      <div style="display:flex;flex-wrap:wrap;align-items:center;gap:0.65rem;margin-bottom:0.5rem;">
        {badge_for_visibility(p['visibility'])}
        <a href="/projects/?cat={qparam(p['category'])}" class="badge badge-neutral">{esc(p['category'])}</a>
      </div>
      <h1 class="page-title">{esc(p['title'])}</h1>
      <p class="page-subtitle">{esc(p['summary'])}</p>

      <dl class="meta-table">
        <div class="meta-table-row"><dt>Year</dt><dd class="mono"><a href="/projects/?q={qparam(p['year'].split('–')[0])}" class="meta-link">{esc(p['year'])}</a></dd></div>
        <div class="meta-table-row"><dt>Status</dt><dd>{esc(p['status'])}</dd></div>
        {live_row}
        {repo_row}
        <div class="meta-table-row"><dt>Technologies</dt><dd>{stack_chips(p['stack'])}</dd></div>
      </dl>

      <div class="prose article-prose">
        <h2>Overview</h2>
        <p>{esc(p['overview'])}</p>

        <h2>Problem Statement</h2>
        <p>{esc(p['problem'])}</p>

        <h2>Motivation</h2>
        <p>{esc(p['motivation'])}</p>

        <h2>Architecture</h2>
        <p>{esc(p['architecture'])}</p>
        <figure class="article-figure">
          {svg}
          <figcaption>{esc(caption)}</figcaption>
        </figure>

        <h2>Implementation Details</h2>
        <p>{esc(p['implementation'])}</p>

        <h2>Major Engineering Challenges</h2>
        <ul>{challenges}</ul>

        <h2>Important Technical Decisions</h2>
        <ul>{decisions}</ul>

        <h2>Testing &amp; Evaluation</h2>
        <p>{esc(p['evaluation'])}</p>

        <h2>Results &amp; Limitations</h2>
        <ul>{limitations}</ul>

        <h2>Future Improvements</h2>
        <ul>{future}</ul>
      </div>

      <aside class="caveat-box" aria-labelledby="caveat-{esc(p['slug'])}">
        <h2 id="caveat-{esc(p['slug'])}">Disclosure &amp; Scope</h2>
        <p>{esc(p['caveat'])} <a href="/contact/">Get in touch →</a></p>
      </aside>
    </article>"""
        write_file(
            f"projects/{p['slug']}/index.html",
            render_page(
                f"{p['title']} | {SITE['name']}",
                p["summary"],
                "projects",
                detail,
                f"/projects/{p['slug']}/",
                jsonld=jsonld,
            ),
        )


def build_achievements():
    ctf_rows = "\n".join(
        f"""        <div class="compact-row" data-card-href="{esc(c.get('url', '/achievements/#ctf'))}"{' data-card-external="true"' if str(c.get('url','')).startswith('http') else ''}>
          <span class="compact-key">{esc(c['rank'])}</span>
          <span class="compact-title"><a href="{esc(c.get('url', '/achievements/#ctf'))}"{' target="_blank" rel="noopener noreferrer"' if str(c.get('url','')).startswith('http') else ''}>{esc(c['event'])}{(' ' + ICONS['ext']) if str(c.get('url','')).startswith('http') else ''}</a></span>
          <span class="compact-note"><a href="{esc(c.get('org_url', '/achievements/#ctf'))}"{' target="_blank" rel="noopener noreferrer"' if str(c.get('org_url','')).startswith('http') else ''}>{esc(c['detail'])}</a></span>
        </div>"""
        for c in DATA["ctf_results"]
    )
    award_rows = "\n".join(
        f"""        <div class="pair-row">
          <dt class="pair-key">{esc(a['title'])}</dt>
          <dd class="pair-value">{('<a href="' + esc(a['url']) + '" target="_blank" rel="noopener noreferrer">' + esc(a['detail']) + ' ' + ICONS['ext'] + '</a>') if str(a.get('url','')).startswith('http') else esc(a['detail'])}</dd>
        </div>"""
        for a in DATA["awards"]
    )
    cert_rows = "\n".join(
        f"""        <div class="pair-row">
          <dt class="pair-key"><a href="{esc(c.get('issuer_url', '#'))}" target="_blank" rel="noopener noreferrer" class="meta-link">{esc(c['issuer'])}</a></dt>
          <dd class="pair-value"><a href="{esc(c.get('url', '#'))}" target="_blank" rel="noopener noreferrer">{esc(c['name'])} {ICONS['ext']}</a></dd>
        </div>"""
        for c in DATA["certifications"]
    )

    body = f"""    <article class="narrow">
      <p class="eyebrow"><a href="/" class="eyebrow-link">← Home</a></p>
      <h1 class="page-title">Achievements</h1>
      <p class="page-subtitle">Verified CTF results, awards, programme participation, certifications, technical contributions, and community leadership.</p>

      <section id="ctf" class="sub-section" style="margin-top:2rem;">
        <h2>CTF Competitions</h2>
        <p class="prose" style="margin-bottom:1.1rem;">Browse solved cryptography and reverse engineering <a href="/blog/?cat=ctf+writeups">CTF write-ups</a> (with locally verified Python solvers) or watch <a href="{esc(LINKS['playlist_ctf'])}" target="_blank" rel="noopener noreferrer">CTF walkthroughs on YouTube {ICONS['ext']}</a>.</p>
        <div class="compact-list">
{ctf_rows}
        </div>
      </section>

      <section id="awards" class="sub-section">
        <h2>Awards &amp; Research Participation</h2>
        <dl class="pairs-list">
{award_rows}
        </dl>
      </section>

      <section id="contributions" class="sub-section">
        <h2>Technical Contributions</h2>
        <ul class="bullet-list" style="font-size:0.98rem;">
          <li>Published <a href="/blog/?source=izoologic"><strong>10 threat advisories and dark web investigations</strong></a> at <a href="{esc(LINKS['izoologic'])}" target="_blank" rel="noopener noreferrer">iZOOlogic</a> covering ransomware operations, underground forums, phishing campaigns, and AI-agent black markets.</li>
          <li>Authored an architectural and metrics overview of the <a href="/blog/tor-relay-network-analysis/">Tor relay network</a> and <a href="/blog/?cat=ctf+writeups"><strong>3 verified CTF write-ups</strong></a> with zero-dependency Python solvers.</li>
          <li>Maintains open-source projects on <a href="{esc(LINKS['github'])}" target="_blank" rel="noopener noreferrer">GitHub</a>, including <a href="/projects/accountability-tracker-2027/">My Accountability Tracker 2027</a> and networking/desktop utilities.</li>
          <li>Published practical technical guides on <a href="/blog/?source=medium">Medium</a> (origin-IP discovery behind Cloudflare/Tor and containerised MySQL testing).</li>
        </ul>
      </section>

      <section id="leadership" class="sub-section">
        <h2>Community Leadership</h2>
        <ul class="bullet-list" style="font-size:0.98rem;">
          <li><strong>Founder &amp; Team Lead, <a href="{esc(LINKS['ycf'])}" target="_blank" rel="noopener noreferrer">YCF Team</a>:</strong> Built and mentored one of Rajasthan’s active Capture The Flag teams.</li>
          <li><strong>Organiser, YCTF:</strong> Coordinated a national cybersecurity CTF contest with more than 500 participants.</li>
          <li><strong>Educator, <a href="{esc(LINKS['youtube'])}" target="_blank" rel="noopener noreferrer">YouTube</a>:</strong> Publishes walkthroughs on <a href="{esc(LINKS['playlist_ctf'])}" target="_blank" rel="noopener noreferrer">CTF challenges</a>, <a href="{esc(LINKS['playlist_ceh'])}" target="_blank" rel="noopener noreferrer">CEH exam review</a>, malware analysis, and penetration testing.</li>
        </ul>
      </section>

      <section id="certifications" class="sub-section">
        <h2>Certifications</h2>
        <dl class="pairs-list">
{cert_rows}
        </dl>
      </section>
    </article>"""
    write_file(
        "achievements/index.html",
        render_page(
            f"Achievements | {SITE['name']}",
            "CTF competition results, awards, research participation, certifications, technical contributions, and community leadership of Yuvraj Badgoti.",
            "achievements",
            body,
            "/achievements/",
        ),
    )


def build_blog():
    cat_btns = "\n".join(
        f'          <button type="button" class="filter-btn" data-filter="{esc(c.lower())}" aria-pressed="{"true" if c == "All" else "false"}">{esc(c)}</button>'
        for c in WRITING_CATEGORIES
    )
    year_opts = '<option value="all">All years</option>' + "".join(
        f'<option value="{y}">{y}</option>' for y in WRITING_YEARS
    )
    src_opts = '<option value="all">All sources</option>' + "".join(
        f'<option value="{esc(s.lower())}">{esc(s)}</option>' for s in WRITING_SOURCES
    )

    items = []
    for a in DATA["writing"]:
        search_text = " ".join([a["title"], a["summary"], a["topic"], a["source"], a["kind"], a["year"], " ".join(a["categories"])])
        badges = f'<a href="/blog/?q={qparam(a["kind"])}" class="badge badge-neutral">{esc(a["kind"])}</a>'
        if a["external"]:
            badges += f'<a href="/blog/?source={qparam(a["source"])}" class="badge badge-neutral">{esc(a["source"])}</a>'
        else:
            badges += '<a href="/blog/?source=site" class="badge badge-public">On site</a>'
        ext_attr = ' data-card-external="true"' if a["external"] else ""
        items.append(
            f"""        <article class="entry-item" data-card-href="{esc(a['url'])}"{ext_attr} data-filter-item="blog" data-categories="{esc(','.join(a['categories']))}" data-year="{esc(a['year'])}" data-source="{esc(a['source'])}" data-search-text="{esc(search_text)}">
          <div class="entry-top">
            <h3><a href="{esc(a['url'])}"{' target="_blank" rel="noopener noreferrer"' if a['external'] else ''}>{esc(a['title'])}{(' ' + ICONS['ext']) if a['external'] else ''}</a></h3>
            {badges}
          </div>
          <p class="entry-desc">{esc(a['summary'])}</p>
          {cat_chips(a['categories'])}
          <div class="entry-meta">
            <a href="/blog/?year={qparam(a['year'])}" class="meta-link">{esc(a['display_date'])}</a>
            <span>{esc(a['read_time'])}</span>
            <span>{esc(a['topic'])}</span>
          </div>
        </article>"""
        )

    body = f"""    <article class="narrow">
      <p class="eyebrow"><a href="/" class="eyebrow-link">← Home</a></p>
      <h1 class="page-title">Writing</h1>
      <p class="page-subtitle">Threat advisories and dark web investigations published at <a href="{esc(LINKS['izoologic'])}" target="_blank" rel="noopener noreferrer">iZOOlogic</a>, <a href="/blog/?cat=ctf+writeups">CTF write-ups</a> in cryptography and reverse engineering, <a href="/blog/tor-relay-network-analysis/">Tor network analysis</a>, research notes, and technical guides on <a href="{esc(LINKS['medium'])}" target="_blank" rel="noopener noreferrer">Medium</a> · <a href="/feed.xml">RSS</a>.</p>

      <div class="filter-panel" data-filter-group="blog">
        <div class="filter-top-row">
          <label for="blog-search" class="sr-only">Search writing</label>
          <input type="search" id="blog-search" class="text-input" placeholder="Search by title, topic, or keyword (e.g. Tor, ECDSA, Ghidra, Molt Road)..." data-filter-search="blog">
          <label for="blog-year" class="sr-only">Filter by year</label>
          <select id="blog-year" class="select-input" data-filter-year="blog">{year_opts}</select>
          <label for="blog-source" class="sr-only">Filter by publication source</label>
          <select id="blog-source" class="select-input" data-filter-source="blog">{src_opts}</select>
        </div>
        <div class="filter-tabs" role="group" aria-label="Filter by category">
{cat_btns}
        </div>
        <div class="filter-status-row">
          <span data-filter-count="blog" aria-live="polite"></span>
          <button type="button" class="filter-reset" data-filter-reset="blog" hidden>Reset filters</button>
        </div>
      </div>

      <div class="entry-list">
{"".join(items)}
      </div>
      <p class="empty-state" data-filter-empty="blog" hidden>No articles match the selected filters. Try clearing your search or resetting filters.</p>
    </article>"""
    write_file(
        "blog/index.html",
        render_page(
            f"Writing & Publications | {SITE['name']}",
            "Filterable archive of Yuvraj Badgoti's iZOOlogic threat advisories, cryptography and reverse engineering CTF write-ups, Tor relay analysis, research notes, and Medium articles.",
            "blog",
            body,
            "/blog/",
        ),
    )

    local_articles = [a for a in DATA["writing"] if not a["external"]]
    for a in local_articles:
        slug = a["slug"]
        fragment_path = ARTICLES_DIR / f"{slug}.html"
        content_html = fragment_path.read_text(encoding="utf-8")

        my_cats = set(a["categories"])
        candidates = [x for x in DATA["writing"] if x["url"] != a["url"]]
        candidates.sort(key=lambda x: (len(my_cats & set(x["categories"])), x["date"]), reverse=True)
        related = candidates[:3]
        related_li = "\n".join(
            f"""          <li data-card-href="{esc(r['url'])}"{' data-card-external="true"' if r['external'] else ''}><a href="{esc(r['url'])}"{' target="_blank" rel="noopener noreferrer"' if r['external'] else ''}>{esc(r['title'])}{(' ' + ICONS['ext']) if r['external'] else ''}</a><span><a href="/blog/?source={qparam(r['source'])}" class="meta-link">{esc(r['source'])}</a> · <a href="/blog/?year={qparam(r['year'])}" class="meta-link">{esc(r['display_date'])}</a></span></li>"""
            for r in related
        )

        ctf_meta = ""
        if slug == "nonce-reuse":
            ctf_meta = '<div class="meta-table-row"><dt>Challenge</dt><dd>Nonce Reuse · 447 pts · Author: <code>erinyes</code></dd></div>'
        elif slug == "dual-backup":
            ctf_meta = '<div class="meta-table-row"><dt>Challenge</dt><dd>Dual Backup · 323 pts · Author: <code>vizdom</code></dd></div>'
        elif slug == "how-on-earth":
            ctf_meta = '<div class="meta-table-row"><dt>Challenge</dt><dd>How on Earth · 447 pts · Author: <code>Ezra</code></dd></div>'

        page_body = f"""    <article class="narrow">
      <a href="/blog/" class="back-link">← All writing</a>
      <div style="display:flex;flex-wrap:wrap;gap:0.5rem;margin-bottom:0.55rem;">
        <a href="/blog/?q={qparam(a['kind'])}" class="badge badge-public">{esc(a['kind'])}</a>
        <span class="badge badge-neutral">{esc(a['read_time'])}</span>
      </div>
      <h1 class="page-title">{esc(a['title'])}</h1>
      <p class="page-subtitle">{esc(a['summary'])}</p>

      <dl class="meta-table">
        <div class="meta-table-row"><dt>Published</dt><dd class="mono"><a href="/blog/?year={qparam(a['year'])}" class="meta-link">{esc(a['date'])}</a></dd></div>
        <div class="meta-table-row"><dt>Topic</dt><dd>{esc(a['topic'])}</dd></div>
        <div class="meta-table-row"><dt>Categories</dt><dd>{cat_chips(a['categories'])}</dd></div>
        {ctf_meta}
      </dl>

{content_html}

      <section class="related-box" aria-labelledby="related-heading">
        <h2 id="related-heading">Related reading</h2>
        <ul class="related-list">
{related_li}
        </ul>
      </section>
    </article>"""

        jsonld = {
            "@context": "https://schema.org",
            "@type": "TechArticle",
            "headline": a["title"],
            "description": a["summary"],
            "datePublished": a["date"],
            "author": {"@type": "Person", "name": SITE["name"], "url": f"{SITE_URL}/"},
            "mainEntityOfPage": a["full_url"],
        }
        write_file(
            f"blog/{slug}/index.html",
            render_page(
                f"{a['title']} | {SITE['name']}",
                a["summary"],
                "blog",
                page_body,
                a["url"],
                jsonld=jsonld,
                og_type="article",
                lastmod=a["date"],
            ),
        )


def build_404():
    body = f"""    <section class="narrow" style="padding-top:5rem;padding-bottom:6rem;">
      <p class="eyebrow">HTTP 404</p>
      <h1 class="page-title">Page not found</h1>
      <p class="page-subtitle">The page you are looking for does not exist or may have moved.</p>
      <div class="btn-row">
        <a href="/" class="btn btn-primary">Return Home</a>
        <a href="/projects/" class="btn btn-secondary">Explore Projects</a>
        <a href="/blog/" class="btn btn-ghost">Browse Writing</a>
      </div>
    </section>"""
    write_file(
        "404.html",
        render_page(
            f"Page not found | {SITE['name']}",
            "Page not found.",
            "",
            body,
            "/404.html",
            include_in_sitemap=False,
        ),
    )


def build_search_index():
    entries = [
        {"title": "Home", "type": "Page", "url": "/", "text": "Yuvraj Badgoti Security Researcher AI Security Systems Security IIT Roorkee iZOOlogic PhD 2028 STIX 2.1"},
        {"title": "About", "type": "Page", "url": "/about/", "text": "education IIT Roorkee Anand International College of Engineering Jaipur Rajasthan background bio"},
        {"title": "Research", "type": "Page", "url": "/research/", "text": "AI security systems security intelligent cyber defence current research directions PhD"},
        {"title": "Projects", "type": "Page", "url": "/projects/", "text": "KUMBH-SHIELD NARCO-INTEL Accountability Tracker macchanger text editor open source private government"},
        {"title": "Writing & Publications", "type": "Page", "url": "/blog/", "text": "articles threat advisories CTF writeups cryptography reverse engineering Tor Medium iZOOlogic RSS"},
        {"title": "Experience & Education", "type": "Page", "url": "/experience/", "text": "iZOOlogic IIT Jammu DRDO Cyber Secured India YCF Team YouTube timeline"},
        {"title": "Achievements", "type": "Page", "url": "/achievements/", "text": "CTF results Shodhprayas 2025 ISEA ISAP 2026 certifications CEH CCNA MITRE ATT&CK"},
        {"title": "Contact", "type": "Page", "url": "/contact/", "text": "email collaborate PhD 2028 research engineering speaking CTF YCF YouTube"},
    ]
    for d in DATA["research_directions"]:
        entries.append({
            "title": d["title"],
            "type": "Direction",
            "url": f"/research/#{d['id']}",
            "text": f"{d['question']} {d['motivation']} {d['category']} {d['status']}",
        })
    for p in DATA["projects"]:
        entries.append({
            "title": p["title"],
            "type": "Project",
            "url": f"/projects/{p['slug']}/",
            "text": f"{p['summary']} {' '.join(p['stack'])} {p['category']} {p['visibility']} {p['year']}",
        })
    for a in DATA["writing"]:
        entries.append({
            "title": a["title"],
            "type": a["source"] if a["external"] else a["kind"],
            "url": a["url"],
            "external": bool(a["external"]),
            "text": f"{a['summary']} {a['topic']} {' '.join(a['categories'])} {a['year']}",
        })
    for r in DATA["earlier_repos"]:
        entries.append({
            "title": r["name"],
            "type": "Archive Repo",
            "url": r["url"],
            "external": True,
            "text": r["desc"],
        })
    js = "window.SITE_SEARCH_INDEX = " + json.dumps(entries, ensure_ascii=False, indent=2) + ";\n"
    write_file("search-index.js", js)


def build_rss():
    items = "\n".join(
        f"""    <item>
      <title>{esc(a['title'])}</title>
      <link>{esc(a['full_url'])}</link>
      <guid>{esc(a['full_url'])}</guid>
      <pubDate>{a['pub_date']}</pubDate>
      <description>{esc(a['summary'])}</description>
    </item>"""
        for a in DATA["writing"]
    )
    rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{esc(SITE['name'])} — Writing &amp; Research</title>
    <link>{SITE_URL}/</link>
    <description>Threat intelligence investigations from iZOOlogic, cryptography and reverse engineering CTF write-ups, Tor network analysis, research notes, and Medium guides by Yuvraj Badgoti.</description>
    <language>en</language>
    <atom:link href="{SITE_URL}/feed.xml" rel="self" type="application/rss+xml"/>
{items}
  </channel>
</rss>
"""
    write_file("feed.xml", rss)


def build_sitemap_and_robots():
    seen = set()
    entries = []
    for url, lastmod in SITEMAP_URLS:
        if url in seen:
            continue
        seen.add(url)
        entries.append(
            f"""  <url>
    <loc>{esc(url)}</loc>
    <lastmod>{lastmod}</lastmod>
  </url>"""
        )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )
    write_file("sitemap.xml", sitemap)

    robots = (
        "User-agent: *\n"
        "Allow: /\n\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n"
    )
    write_file("robots.txt", robots)


def main():
    build_home()
    build_about()
    build_contact()
    build_experience()
    build_research()
    build_projects()
    build_achievements()
    build_blog()
    build_404()
    build_search_index()
    build_rss()
    build_sitemap_and_robots()
    print(f"Built {len(set(u for u, _ in SITEMAP_URLS))} sitemap URLs, RSS feed, robots.txt, and search-index.js successfully.")


if __name__ == "__main__":
    main()
