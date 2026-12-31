/* Yuvraj Badgoti — Interactive behaviors (theme, menus, search, STIX 2.1 graph, filters) */

(function () {
  "use strict";

  /* --------------------------------------------------------------------------
   * 1. Theme Toggle
   * -------------------------------------------------------------------------- */
  const root = document.documentElement;
  const themeBtns = document.querySelectorAll("[data-theme-toggle]");

  function applyTheme(theme) {
    if (theme === "dark") {
      root.setAttribute("data-theme", "dark");
    } else {
      root.removeAttribute("data-theme");
    }
    try {
      localStorage.setItem("yb-theme", theme);
    } catch (_) {}
  }

  themeBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      applyTheme(next);
    });
  });

  /* --------------------------------------------------------------------------
   * 2. Dropdown Menus & Mobile Navigation
   * -------------------------------------------------------------------------- */
  const navGroups = Array.from(document.querySelectorAll(".nav-group"));
  const mobileBtn = document.querySelector("[data-mobile-toggle]");
  const mainNav = document.querySelector(".main-nav");

  function closeAllDropdowns(except) {
    navGroups.forEach((group) => {
      if (group !== except) {
        group.setAttribute("data-open", "false");
        const trigger = group.querySelector(".nav-trigger");
        if (trigger) trigger.setAttribute("aria-expanded", "false");
      }
    });
  }

  navGroups.forEach((group) => {
    const trigger = group.querySelector(".nav-trigger");
    if (!trigger) return;
    trigger.addEventListener("click", (e) => {
      e.stopPropagation();
      const isOpen = group.getAttribute("data-open") === "true";
      closeAllDropdowns(group);
      group.setAttribute("data-open", String(!isOpen));
      trigger.setAttribute("aria-expanded", String(!isOpen));
    });
  });

  document.addEventListener("click", (e) => {
    if (!e.target.closest(".nav-group")) {
      closeAllDropdowns(null);
    }
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      closeAllDropdowns(null);
      if (mainNav && mainNav.classList.contains("is-open")) {
        mainNav.classList.remove("is-open");
        if (mobileBtn) mobileBtn.setAttribute("aria-expanded", "false");
      }
    }
  });

  if (mobileBtn && mainNav) {
    mobileBtn.addEventListener("click", () => {
      const open = mainNav.classList.toggle("is-open");
      mobileBtn.setAttribute("aria-expanded", String(open));
    });
  }

  /* --------------------------------------------------------------------------
   * 3. Global Search Modal
   * -------------------------------------------------------------------------- */
  const SEARCH_INDEX = [
    { title: "Home", type: "Page", url: "/", text: "Yuvraj Badgoti security researcher IIT Roorkee iZOOlogic STIX 2.1" },
    { title: "About", type: "Page", url: "/about/", text: "background computer science AI M.Tech Roorkee B.Tech Anand International College of Engineering Jaipur contact email" },
    { title: "Research", type: "Page", url: "/research/", text: "AI security systems security intelligent cyber defence PhD publications" },
    { title: "Experience", type: "Page", url: "/experience/", text: "iZOOlogic threat researcher IIT Jammu DRDO Cyber Secured India YCF Team YouTube" },
    { title: "Achievements", type: "Page", url: "/achievements/", text: "Shodhprayas 2025 ISEA ISAP 2026 CTF certifications Lyrilicious" },
    { title: "Projects", type: "Page", url: "/projects/", text: "threat intelligence applied AI systems security independent projects" },
    { title: "Writing (Blog)", type: "Page", url: "/blog/", text: "blog notes security research systems threat intelligence Medium RSS" },
    { title: "Contact", type: "Page", url: "/contact/", text: "email collaborate PhD research speaking CTF YCF YouTube" },
    { title: "My Accountability Tracker 2027", type: "Project", url: "/projects/accountability-tracker-2027/", text: "habit tracker Sunday commitments IndexedDB Firebase React TypeScript Vite journal consistency heatmap analytics 2027 yuvrajbadgoti.ai.studio" },
    { title: "KUMBH-SHIELD 2027 — Ardh Mahakumbh SOC", type: "Project", url: "/projects/kumbh-shield/", text: "Ardh Mahakumbh 2027 SOC private government project phishing fraud misinformation Python FastAPI React OSINT Local LLMs threat intelligence" },
    { title: "NARCO-INTEL", type: "Project", url: "/projects/narco-intel/", text: "private government project applied AI early warning PyTorch NLP embeddings local LLMs intelligence 2026 2027" },
    { title: "macchanger", type: "Project", url: "/projects/macchanger/", text: "Python Linux ifconfig MAC address network interface subprocess security utility GitHub" },
    { title: "my-own-text-editor", type: "Project", url: "/projects/my-own-text-editor/", text: "Python Tkinter desktop text editor GUI Notepad utility GitHub" },
    { title: "Simple-Linear-Regression", type: "Project", url: "/projects/simple-linear-regression/", text: "Python Jupyter Notebook machine learning regression GitHub" },
    { title: "A Structural and Temporal Analysis of the Tor Relay Network", type: "Article", url: "/blog/tor-relay-network-analysis/", text: "Tor relay network onion routing I2P Hyphanet ZeroNet guard middle exit bridge 512-byte cell CircID Tor Metrics MITM VPN Tails" },
    { title: "ECDSA Nonce Reuse (CTF Writeup)", type: "Article", url: "/blog/nonce-reuse/", text: "ECDSA nonce reuse secp256k1 cryptography CTF writeup erinyes private key recovery SHA256 XOR g1ft Python" },
    { title: "Dual Backup (CTF Writeup)", type: "Article", url: "/blog/dual-backup/", text: "RSA common modulus attack Dual Backup vizdom gcd extended Euclidean algorithm cube root cryptography CTF writeup g1ft Python" },
    { title: "How on Earth (CTF Writeup)", type: "Article", url: "/blog/how-on-earth/", text: "HowOnEarth How on Earth reverse engineering Ghidra ELF opaque predicate RC4 r3d_h3rr1ng FUN_004011a9 Ezra WSL CTF writeup g1ft Python" },
    { title: "Alleged BreachForums Exit Scam Triggers Emergence of PwnForums", type: "iZOOlogic", url: "https://izoologic.com/threat-advisory/alleged-breachforums-exit-scam-triggers-emergence-of-pwnforums/", text: "PwnForums BreachForums exit scam dark web forum threat advisory 2026" },
    { title: "New Underground Forum LeakZone Detected on the Clear Web", type: "iZOOlogic", url: "https://izoologic.com/web-app-security/new-underground-forum-leakzone-detected-on-the-clear-web/", text: "LeakZone clear web cracking forum nulled cracked 2026" },
    { title: "ClickFix Is Targeting Mac Users Through Google Ads and Fake AI Guides", type: "iZOOlogic", url: "https://izoologic.com/ai-machine-learning/clickfix-is-targeting-mac-users-through-google-ads-and-fake-ai-guides/", text: "ClickFix macOS MacSync infostealer Google Ads fake AI guide 2026" },
    { title: "New Dark Web Forum “Kurd Hacker Forum” Emerges Targeting Middle Eastern Data Breaches", type: "iZOOlogic", url: "https://izoologic.com/cybersecurity/new-dark-web-forum-kurd-hacker-forum-emerges-targeting-middle-eastern-data-breaches/", text: "Kurd Hacker Forum Middle East Iraq Syria Turkey data breaches 2026" },
    { title: "The AI Agent Black Market: How Molt Road Became the Dark Web of Autonomous Systems", type: "iZOOlogic", url: "https://izoologic.com/web-app-security/how-molt-road-became-the-dark-web-of-autonomous-systems/", text: "Molt Road AI agent black market autonomous systems poisoned memory skills 2026" },
    { title: "“CaptainSmok3r” (Threat Actor) — targeting Indian organisations; reported 150+ victims", type: "iZOOlogic", url: "https://izoologic.com/cybersecurity/captainsmok3r-threat-actor-targeting-indian-organisations-reported-150-victims/", text: "CaptainSmok3r India webshells defacement cPanel 150 victims 2025" },
    { title: "A newly emerged ransomware group – THE GENTLEMEN RANSOMWARE", type: "iZOOlogic", url: "https://izoologic.com/region/uk/a-newly-emerged-ransomware-group-the-gentlemen-ransomware/", text: "The Gentlemen ransomware double extortion defense evasion FortiGate 2025" },
    { title: "Malware spread via fake Google Chrome download campaign", type: "iZOOlogic", url: "https://izoologic.com/threat-advisory/malware-spread-via-fake-google-chrome-download-campaign/", text: "fake Google Chrome cho_mea64 C2 malware campaign 2024" },
    { title: "RipperSec, an underground alliance of global hacking profiles", type: "iZOOlogic", url: "https://izoologic.com/dark-web/rippersec-an-underground-alliance-of-global-hacking-profiles/", text: "RipperSec MegaMedusa hacktivist DDoS Telegram 2024" },
    { title: "Phishing campaign delivers Android banking malware for fraudulent transactions", type: "iZOOlogic", url: "https://izoologic.com/threat-advisory/phishing-campaign-delivers-android-banking-malware-for-fraudulent-transactions/", text: "Android banking malware APK phishing OTP SMS Red Team 2024" },
    { title: "Finding The Real Origin IPs Hiding Behind CloudFlare or Tor", type: "Medium", url: "https://medium.com/@yuvrajbadgoti/finding-the-real-origin-ips-hiding-behind-cloudflare-or-tor-d129a231b47e", text: "Cloudflare Tor origin IP Censys Shodan favicon hash SSH key fingerprinting DNS SecurityTrails 2026" },
    { title: "Running MySQL Inside a Container: A Guide to Testing with MySQL CLI and MySQL Workbench", type: "Medium", url: "https://medium.com/@yuvrajbadgoti/running-mysql-inside-a-container-a-guide-to-testing-with-mysql-cli-and-mysql-workbench-57aa96624ec7", text: "Docker MySQL container CLI Workbench SQL 2023" },
    { title: "Keeping provenance visible in threat intelligence", type: "Article", url: "/blog/provenance-in-threat-intelligence/", text: "source material analyst assessment direct observation timestamps" },
    { title: "Threat Researcher — iZOOlogic", type: "Experience", url: "/experience/", text: "ransomware phishing APT dark web MITRE ATT&CK IOCs malware analysis" },
    { title: "Cyber Security Engineer — IIT Jammu", type: "Experience", url: "/experience/", text: "DRDO custom kernels virtual machines C2 server VB scripts Office CVEs" },
    { title: "Founder & Team Lead — YCF Team", type: "Community", url: "/experience/#community", text: "Capture The Flag Rajasthan YCTF 500 participants" },
    { title: "Content Creator — YouTube", type: "Community", url: "/experience/#community", text: "penetration testing CTF walkthroughs CEH malware analysis red teaming" },
    { title: "Education", type: "About", url: "/about/#education", text: "IIT Roorkee Computational Materials Engineering Anand International College of Engineering Jaipur Rajasthan Computer Science AI" },
    { title: "CTF Results", type: "Achievements", url: "/achievements/#ctf", text: "Let's Exploit CTF 1st e-Zenevia 2nd Anveshnam DRDO 12th IIT Bombay 14th ApoorvCTF 14th" },
    { title: "Certifications", type: "Achievements", url: "/achievements/#certifications", text: "CEH Practical EC-Council CCNA Cisco AttackIQ MITRE ATT&CK AWS Cloud Practitioner IBM AI Google Analytics" }
  ];

  const dialog = document.getElementById("site-search-dialog");
  const openSearchBtns = document.querySelectorAll("[data-search-open]");
  const closeSearchBtn = dialog ? dialog.querySelector("[data-search-close]") : null;
  const searchInput = dialog ? dialog.querySelector(".search-dialog-input") : null;
  const searchResults = dialog ? dialog.querySelector(".search-results") : null;

  function renderSearch(query) {
    if (!searchResults) return;
    const q = query.trim().toLowerCase();
    const matches = q
      ? SEARCH_INDEX.filter(
          (item) =>
            item.title.toLowerCase().includes(q) ||
            item.type.toLowerCase().includes(q) ||
            item.text.toLowerCase().includes(q)
        )
      : SEARCH_INDEX.slice(0, 8);

    searchResults.innerHTML = "";
    if (matches.length === 0) {
      const li = document.createElement("li");
      li.className = "search-empty";
      li.textContent = "No matching pages or entries found.";
      searchResults.appendChild(li);
      return;
    }

    matches.forEach((item) => {
      const li = document.createElement("li");
      const a = document.createElement("a");
      a.href = item.url;
      const t = document.createElement("span");
      t.className = "search-result-title";
      t.textContent = item.title;
      const ty = document.createElement("span");
      ty.className = "search-result-type";
      ty.textContent = item.type;
      a.appendChild(t);
      a.appendChild(ty);
      li.appendChild(a);
      searchResults.appendChild(li);
    });
  }

  function openSearch() {
    if (!dialog) return;
    if (typeof dialog.showModal === "function") {
      dialog.showModal();
    } else {
      dialog.setAttribute("open", "");
    }
    if (searchInput) {
      searchInput.value = "";
      renderSearch("");
      setTimeout(() => searchInput.focus(), 20);
    }
  }

  function closeSearch() {
    if (!dialog) return;
    if (typeof dialog.close === "function") {
      dialog.close();
    } else {
      dialog.removeAttribute("open");
    }
  }

  openSearchBtns.forEach((btn) => btn.addEventListener("click", openSearch));
  if (closeSearchBtn) closeSearchBtn.addEventListener("click", closeSearch);
  if (searchInput) {
    searchInput.addEventListener("input", () => renderSearch(searchInput.value));
  }
  if (dialog) {
    dialog.addEventListener("click", (e) => {
      if (e.target === dialog) closeSearch();
    });
  }

  document.addEventListener("keydown", (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      openSearch();
    } else if (
      e.key === "/" &&
      !dialog?.open &&
      !["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement?.tagName)
    ) {
      e.preventDefault();
      openSearch();
    }
  });

  /* --------------------------------------------------------------------------
   * 4. Interactive STIX 2.1 Radial Threat Intelligence Graph
   * -------------------------------------------------------------------------- */
  const graphSvg = document.getElementById("stix-graph");
  const graphCaption = document.getElementById("stix-caption");

  if (graphSvg && graphCaption) {
    const SVG_NS = "http://www.w3.org/2000/svg";
    const cx = 230;
    const cy = 220;
    const r = 148;

    function polar(deg) {
      const rad = (deg * Math.PI) / 180;
      return { x: cx + r * Math.cos(rad), y: cy + r * Math.sin(rad) };
    }

    const nodes = [
      { id: "threat-actor", label: "Threat actor", pos: polar(-90), lx: 0, ly: -22, anchor: "middle",
        desc: "Threat actor: behind campaign; uses attack pattern, infrastructure, malware; targets identity, vulnerability; revealed by indicator." },
      { id: "campaign", label: "Campaign", pos: polar(-35), lx: 16, ly: 4, anchor: "start",
        desc: "Campaign: attributed to threat actor; uses attack pattern, infrastructure, malware; targets identity, vulnerability; revealed by indicator." },
      { id: "attack-pattern", label: "Attack pattern", pos: polar(30), lx: 16, ly: 6, anchor: "start",
        desc: "Attack pattern: used by threat actor, campaign, and malware; targets vulnerability and identity." },
      { id: "vulnerability", label: "Vulnerability", pos: polar(90), lx: 0, ly: 28, anchor: "middle",
        desc: "Vulnerability: targeted by threat actor, campaign, attack pattern, and malware." },
      { id: "identity", label: "Identity", pos: polar(140), lx: -16, ly: 10, anchor: "end",
        desc: "Identity: targeted by threat actor, campaign, attack pattern, and malware." },
      { id: "infrastructure", label: "Infrastructure", pos: polar(185), lx: -16, ly: 5, anchor: "end",
        desc: "Infrastructure: used by threat actor, campaign, and malware; indicated by indicator." },
      { id: "indicator", label: "Indicator", pos: polar(-140), lx: -16, ly: -4, anchor: "end",
        desc: "Indicator: indicates threat actor, campaign, malware, and infrastructure." },
      { id: "malware", label: "Malware", pos: { x: cx - 32, y: cy + 6 }, lx: 0, ly: 26, anchor: "middle",
        desc: "Malware: used by threat actor and campaign; uses attack pattern and infrastructure; targets identity and vulnerability; indicated by indicator." }
    ];

    const edges = [
      // other (attributed / behind)
      { from: "threat-actor", to: "campaign", type: "other" },
      // uses
      { from: "threat-actor", to: "attack-pattern", type: "uses" },
      { from: "threat-actor", to: "infrastructure", type: "uses" },
      { from: "threat-actor", to: "malware", type: "uses" },
      { from: "campaign", to: "attack-pattern", type: "uses" },
      { from: "campaign", to: "infrastructure", type: "uses" },
      { from: "campaign", to: "malware", type: "uses" },
      { from: "malware", to: "attack-pattern", type: "uses" },
      { from: "malware", to: "infrastructure", type: "uses" },
      // targets
      { from: "threat-actor", to: "identity", type: "targets" },
      { from: "threat-actor", to: "vulnerability", type: "targets" },
      { from: "campaign", to: "identity", type: "targets" },
      { from: "campaign", to: "vulnerability", type: "targets" },
      { from: "attack-pattern", to: "identity", type: "targets" },
      { from: "attack-pattern", to: "vulnerability", type: "targets" },
      { from: "malware", to: "identity", type: "targets" },
      { from: "malware", to: "vulnerability", type: "targets" },
      // indicates
      { from: "indicator", to: "threat-actor", type: "indicates" },
      { from: "indicator", to: "campaign", type: "indicates" },
      { from: "indicator", to: "malware", type: "indicates" },
      { from: "indicator", to: "infrastructure", type: "indicates" }
    ];

    const defaultCaption = "How threat intelligence connects, using objects from the STIX 2.1 standard. Select one to trace it.";
    const nodeMap = new Map(nodes.map((n) => [n.id, n]));

    function el(tag, attrs) {
      const node = document.createElementNS(SVG_NS, tag);
      Object.entries(attrs).forEach(([k, v]) => node.setAttribute(k, String(v)));
      return node;
    }

    // Ring
    graphSvg.appendChild(el("circle", { cx, cy, r, class: "stix-ring" }));

    // Edges group
    const edgeGroup = el("g", { class: "stix-edges" });
    const edgeEls = edges.map((edge, idx) => {
      const a = nodeMap.get(edge.from).pos;
      const b = nodeMap.get(edge.to).pos;
      const line = el("line", {
        x1: a.x.toFixed(1),
        y1: a.y.toFixed(1),
        x2: b.x.toFixed(1),
        y2: b.y.toFixed(1),
        pathLength: "1",
        class: `stix-edge edge-${edge.type}`,
        style: `animation-delay: ${(idx * 25)}ms`
      });
      edgeGroup.appendChild(line);
      return { edge, el: line };
    });
    graphSvg.appendChild(edgeGroup);

    // Nodes group
    let selectedId = null;
    const nodeGroup = el("g", { class: "stix-nodes" });
    const nodeEls = new Map();

    function updateSelection(id) {
      selectedId = selectedId === id ? null : id;

      if (!selectedId) {
        edgeEls.forEach(({ el: line }) => {
          line.classList.remove("is-dimmed", "is-active");
        });
        nodeEls.forEach((g) => {
          g.classList.remove("is-active", "is-neighbor", "is-dimmed");
          g.setAttribute("aria-pressed", "false");
        });
        graphCaption.textContent = defaultCaption;
        return;
      }

      const neighbors = new Set([selectedId]);
      edgeEls.forEach(({ edge, el: line }) => {
        const connected = edge.from === selectedId || edge.to === selectedId;
        if (connected) {
          neighbors.add(edge.from);
          neighbors.add(edge.to);
          line.classList.add("is-active");
          line.classList.remove("is-dimmed");
        } else {
          line.classList.add("is-dimmed");
          line.classList.remove("is-active");
        }
      });

      nodeEls.forEach((g, nid) => {
        g.classList.toggle("is-active", nid === selectedId);
        g.classList.toggle("is-neighbor", nid !== selectedId && neighbors.has(nid));
        g.classList.toggle("is-dimmed", !neighbors.has(nid));
        g.setAttribute("aria-pressed", String(nid === selectedId));
      });

      graphCaption.textContent = nodeMap.get(selectedId).desc;
    }

    nodes.forEach((n) => {
      const g = el("g", {
        class: "stix-node",
        role: "button",
        tabindex: "0",
        "aria-label": `Select STIX object: ${n.label}`,
        "aria-pressed": "false"
      });
      g.appendChild(el("circle", { cx: n.pos.x.toFixed(1), cy: n.pos.y.toFixed(1), r: 18, class: "stix-node-hit" }));
      g.appendChild(el("circle", { cx: n.pos.x.toFixed(1), cy: n.pos.y.toFixed(1), r: 9.5, class: "stix-node-circle" }));
      const label = el("text", {
        x: (n.pos.x + n.lx).toFixed(1),
        y: (n.pos.y + n.ly).toFixed(1),
        "text-anchor": n.anchor,
        class: "stix-label"
      });
      label.textContent = n.label;
      g.appendChild(label);

      g.addEventListener("click", () => updateSelection(n.id));
      g.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          updateSelection(n.id);
        }
      });
      nodeEls.set(n.id, g);
      nodeGroup.appendChild(g);
    });
    graphSvg.appendChild(nodeGroup);
  }

  /* --------------------------------------------------------------------------
   * 5. Filter Tabs & Blog Live Search
   * -------------------------------------------------------------------------- */
  document.querySelectorAll("[data-filter-group]").forEach((group) => {
    const groupName = group.getAttribute("data-filter-group");
    const buttons = Array.from(group.querySelectorAll("[data-filter]"));
    const items = Array.from(document.querySelectorAll(`[data-filter-item="${groupName}"]`));
    const emptyEl = document.querySelector(`[data-filter-empty="${groupName}"]`);
    const searchEl = document.querySelector(`[data-filter-search="${groupName}"]`);

    let activeCategory = "all";
    let searchTerm = "";

    function applyFilter() {
      let visibleCount = 0;
      items.forEach((item) => {
        const cats = (item.getAttribute("data-categories") || "").split(",").map((c) => c.trim().toLowerCase());
        const text = (item.getAttribute("data-search-text") || item.textContent || "").toLowerCase();
        const catMatch = activeCategory === "all" || cats.includes(activeCategory);
        const searchMatch = !searchTerm || text.includes(searchTerm);
        const show = catMatch && searchMatch;
        item.hidden = !show;
        if (show) visibleCount += 1;
      });
      if (emptyEl) {
        emptyEl.hidden = visibleCount > 0;
      }
    }

    buttons.forEach((btn) => {
      btn.addEventListener("click", () => {
        activeCategory = (btn.getAttribute("data-filter") || "all").toLowerCase();
        buttons.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
        applyFilter();
      });
    });

    if (searchEl) {
      searchEl.addEventListener("input", () => {
        searchTerm = searchEl.value.trim().toLowerCase();
        applyFilter();
      });
    }

    applyFilter();
  });
})();
