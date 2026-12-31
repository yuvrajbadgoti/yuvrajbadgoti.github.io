# Yuvraj Badgoti — Portfolio & Research Website

Personal portfolio, research notes, projects, and CV for **Yuvraj Badgoti** (Security Researcher · M.Tech @ IIT Roorkee · Formerly Threat Researcher @ iZOOlogic).

Live site (GitHub Pages): [https://yuvrajbadgoti.github.io/](https://yuvrajbadgoti.github.io/)

## Features
- **Interactive STIX 2.1 Graph**: Click or press Enter on any object (`Threat actor`, `Campaign`, `Attack pattern`, `Vulnerability`, `Identity`, `Infrastructure`, `Indicator`, `Malware`) to trace its relationships.
- **Light & Dark Theme**: Automatic system preference detection with a persistent toggle in the header.
- **Global Site Search**: Click the search icon or press `/` / `Ctrl+K` (`Cmd+K`) to search pages, projects, skills, CTF results, and certifications.
- **Multi-Page Static Architecture**: Clean URLs served natively by GitHub Pages (`/`, `/about/`, `/experience/`, `/research/`, `/achievements/`, `/projects/`, `/blog/`).
- **Filterable Lists**: Filter projects by category, research entries by type, and blog posts by category or live keyword search.
- **Downloadable CV**: Included at [`/yuvraj-badgoti-cv.pdf`](./yuvraj-badgoti-cv.pdf).

## Local Preview
```bash
python3 -m http.server 8000
```
Then open `http://localhost:8000`.

## Deployment
Hosted directly on **GitHub Pages** from the `main` branch root with `.nojekyll` enabled (zero build step required).
