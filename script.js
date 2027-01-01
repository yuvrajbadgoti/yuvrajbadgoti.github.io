/* Yuvraj Badgoti — Interactive behaviors (theme, navigation, search, STIX 2.1 graph, filters, back-to-top) */

(function () {
  "use strict";

  /* --------------------------------------------------------------------------
   * 1. Theme Toggle (dark by default; optional light theme)
   * -------------------------------------------------------------------------- */
  const root = document.documentElement;
  const themeBtns = document.querySelectorAll("[data-theme-toggle]");
  const themeMeta = document.querySelector('meta[name="theme-color"]');

  function syncThemeUI(theme) {
    const isLight = theme === "light";
    if (isLight) {
      root.setAttribute("data-theme", "light");
    } else {
      root.removeAttribute("data-theme");
    }
    if (themeMeta) {
      themeMeta.setAttribute("content", isLight ? "#f8fafc" : "#0d141d");
    }
    themeBtns.forEach((btn) => {
      btn.setAttribute("aria-pressed", String(isLight));
      btn.setAttribute(
        "title",
        isLight ? "Switch to dark theme" : "Switch to light theme"
      );
      btn.setAttribute(
        "aria-label",
        isLight ? "Switch to dark theme" : "Switch to light theme"
      );
    });
  }

  // Sync initial button state from attribute set in <head>
  syncThemeUI(root.getAttribute("data-theme") === "light" ? "light" : "dark");

  themeBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
      syncThemeUI(next);
      try {
        localStorage.setItem("yb-theme", next);
      } catch (_) {}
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
    if (
      mainNav &&
      mainNav.classList.contains("is-open") &&
      !e.target.closest(".site-header")
    ) {
      mainNav.classList.remove("is-open");
      if (mobileBtn) mobileBtn.setAttribute("aria-expanded", "false");
    }
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      closeAllDropdowns(null);
      if (mainNav && mainNav.classList.contains("is-open")) {
        mainNav.classList.remove("is-open");
        if (mobileBtn) {
          mobileBtn.setAttribute("aria-expanded", "false");
          mobileBtn.focus();
        }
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
   * 3. Global Search Modal (consumes auto-generated window.SITE_SEARCH_INDEX)
   * -------------------------------------------------------------------------- */
  const SEARCH_INDEX = Array.isArray(window.SITE_SEARCH_INDEX)
    ? window.SITE_SEARCH_INDEX
    : [];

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
      : SEARCH_INDEX.slice(0, 10);

    searchResults.innerHTML = "";
    if (matches.length === 0) {
      const li = document.createElement("li");
      li.className = "search-empty";
      li.textContent = "No matching pages, projects, or articles found.";
      searchResults.appendChild(li);
      return;
    }

    matches.forEach((item) => {
      const li = document.createElement("li");
      const a = document.createElement("a");
      a.href = item.url;
      if (item.external) {
        a.target = "_blank";
        a.rel = "noopener noreferrer";
      }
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
    closeAllDropdowns(null);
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
      { from: "threat-actor", to: "campaign", type: "other" },
      { from: "threat-actor", to: "attack-pattern", type: "uses" },
      { from: "threat-actor", to: "infrastructure", type: "uses" },
      { from: "threat-actor", to: "malware", type: "uses" },
      { from: "campaign", to: "attack-pattern", type: "uses" },
      { from: "campaign", to: "infrastructure", type: "uses" },
      { from: "campaign", to: "malware", type: "uses" },
      { from: "malware", to: "attack-pattern", type: "uses" },
      { from: "malware", to: "infrastructure", type: "uses" },
      { from: "threat-actor", to: "identity", type: "targets" },
      { from: "threat-actor", to: "vulnerability", type: "targets" },
      { from: "campaign", to: "identity", type: "targets" },
      { from: "campaign", to: "vulnerability", type: "targets" },
      { from: "attack-pattern", to: "identity", type: "targets" },
      { from: "attack-pattern", to: "vulnerability", type: "targets" },
      { from: "malware", to: "identity", type: "targets" },
      { from: "malware", to: "vulnerability", type: "targets" },
      { from: "indicator", to: "threat-actor", type: "indicates" },
      { from: "indicator", to: "campaign", type: "indicates" },
      { from: "indicator", to: "malware", type: "indicates" },
      { from: "indicator", to: "infrastructure", type: "indicates" }
    ];

    const defaultCaption = graphCaption.textContent;
    const nodeMap = new Map(nodes.map((n) => [n.id, n]));

    function el(tag, attrs) {
      const node = document.createElementNS(SVG_NS, tag);
      Object.entries(attrs).forEach(([k, v]) => node.setAttribute(k, String(v)));
      return node;
    }

    graphSvg.appendChild(el("circle", { cx, cy, r, class: "stix-ring" }));

    const edgeGroup = el("g", { class: "stix-edges" });
    const edgeEls = edges.map((edge) => {
      const a = nodeMap.get(edge.from).pos;
      const b = nodeMap.get(edge.to).pos;
      const line = el("line", {
        x1: a.x.toFixed(1),
        y1: a.y.toFixed(1),
        x2: b.x.toFixed(1),
        y2: b.y.toFixed(1),
        class: `stix-edge edge-${edge.type}`
      });
      edgeGroup.appendChild(line);
      return { edge, el: line };
    });
    graphSvg.appendChild(edgeGroup);

    let selectedId = null;
    let activeEdgeType = null;
    const legendBtns = Array.from(document.querySelectorAll("[data-stix-edge-type]"));
    const nodeGroup = el("g", { class: "stix-nodes" });
    const nodeEls = new Map();

    function updateSelection(id) {
      activeEdgeType = null;
      legendBtns.forEach((b) => b.setAttribute("aria-pressed", "false"));
      selectedId = selectedId === id ? null : id;

      if (!selectedId) {
        edgeEls.forEach(({ el: line }) => line.classList.remove("is-dimmed", "is-active"));
        nodeEls.forEach((g) => {
          g.classList.remove("is-active", "is-dimmed");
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
        g.classList.toggle("is-dimmed", !neighbors.has(nid));
        g.setAttribute("aria-pressed", String(nid === selectedId));
      });

      graphCaption.textContent = nodeMap.get(selectedId).desc;
    }

    function updateEdgeType(type) {
      selectedId = null;
      activeEdgeType = activeEdgeType === type ? null : type;
      nodeEls.forEach((g) => {
        g.classList.remove("is-active", "is-dimmed");
        g.setAttribute("aria-pressed", "false");
      });
      legendBtns.forEach((b) =>
        b.setAttribute("aria-pressed", String(b.getAttribute("data-stix-edge-type") === activeEdgeType))
      );

      if (!activeEdgeType) {
        edgeEls.forEach(({ el: line }) => line.classList.remove("is-dimmed", "is-active"));
        graphCaption.textContent = defaultCaption;
        return;
      }

      const labels = {
        uses: "Relationship: uses — actors, campaigns, and malware rely on attack patterns, infrastructure, or tools.",
        targets: "Relationship: targets — adversaries, campaigns, patterns, and malware target identities and vulnerabilities.",
        indicates: "Relationship: indicates — observable indicators provide evidence pointing to actors, campaigns, malware, or infrastructure.",
        other: "Relationship: attributed-to — campaigns link back to underlying threat actors."
      };
      edgeEls.forEach(({ edge, el: line }) => {
        const match = edge.type === activeEdgeType;
        line.classList.toggle("is-active", match);
        line.classList.toggle("is-dimmed", !match);
      });
      graphCaption.textContent = labels[activeEdgeType] || defaultCaption;
    }

    legendBtns.forEach((btn) => {
      btn.addEventListener("click", () => updateEdgeType(btn.getAttribute("data-stix-edge-type")));
    });

    nodes.forEach((n) => {
      const g = el("g", {
        class: "stix-node",
        role: "button",
        tabindex: "0",
        "aria-label": `Select STIX object: ${n.label}`,
        "aria-pressed": "false"
      });
      g.appendChild(el("circle", { cx: n.pos.x.toFixed(1), cy: n.pos.y.toFixed(1), r: 19, class: "stix-node-hit" }));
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
   * 5. Multi-Facet Filters with URL Query Parameter Hydration & Sync
   * -------------------------------------------------------------------------- */
  const urlParams = new URLSearchParams(window.location.search);

  document.querySelectorAll("[data-filter-group]").forEach((group) => {
    const groupName = group.getAttribute("data-filter-group");
    const buttons = Array.from(group.querySelectorAll("[data-filter]"));
    const items = Array.from(document.querySelectorAll(`[data-filter-item="${groupName}"]`));
    const emptyEl = document.querySelector(`[data-filter-empty="${groupName}"]`);
    const countEl = document.querySelector(`[data-filter-count="${groupName}"]`);
    const resetEl = document.querySelector(`[data-filter-reset="${groupName}"]`);
    const searchEl = document.querySelector(`[data-filter-search="${groupName}"]`);
    const yearEl = document.querySelector(`[data-filter-year="${groupName}"]`);
    const sourceEl = document.querySelector(`[data-filter-source="${groupName}"]`);

    let activeCategory = (urlParams.get("cat") || "all").trim().toLowerCase();
    let activeYear = (urlParams.get("year") || "all").trim().toLowerCase();
    let activeSource = (urlParams.get("source") || "all").trim().toLowerCase();
    let searchTerm = (urlParams.get("q") || "").trim().toLowerCase();

    // Hydrate UI controls from URL parameters
    const hasCatBtn = buttons.some((b) => (b.getAttribute("data-filter") || "").toLowerCase() === activeCategory);
    if (!hasCatBtn) activeCategory = "all";
    buttons.forEach((b) =>
      b.setAttribute("aria-pressed", String((b.getAttribute("data-filter") || "").toLowerCase() === activeCategory))
    );
    if (searchEl && searchTerm) searchEl.value = urlParams.get("q") || "";
    if (yearEl && Array.from(yearEl.options).some((o) => o.value.toLowerCase() === activeYear)) {
      yearEl.value = activeYear;
    } else {
      activeYear = "all";
    }
    if (sourceEl && Array.from(sourceEl.options).some((o) => o.value.toLowerCase() === activeSource)) {
      sourceEl.value = activeSource;
    } else {
      activeSource = "all";
    }

    function syncUrl() {
      try {
        const p = new URLSearchParams();
        if (activeCategory !== "all") p.set("cat", activeCategory);
        if (activeYear !== "all") p.set("year", activeYear);
        if (activeSource !== "all") p.set("source", activeSource);
        if (searchTerm) p.set("q", searchTerm);
        const qs = p.toString();
        const nextUrl = window.location.pathname + (qs ? `?${qs}` : "") + window.location.hash;
        window.history.replaceState(null, "", nextUrl);
      } catch (_) {}
    }

    function applyFilter(updateUrl) {
      let visibleCount = 0;
      items.forEach((item) => {
        const cats = (item.getAttribute("data-categories") || "")
          .split(",")
          .map((c) => c.trim().toLowerCase());
        const year = (item.getAttribute("data-year") || "").toLowerCase();
        const source = (item.getAttribute("data-source") || "").toLowerCase();
        const text = (item.getAttribute("data-search-text") || item.textContent || "").toLowerCase();

        const catMatch = activeCategory === "all" || cats.includes(activeCategory);
        const yearMatch = activeYear === "all" || year === activeYear;
        const sourceMatch = activeSource === "all" || source === activeSource;
        const searchMatch = !searchTerm || text.includes(searchTerm);

        const show = catMatch && yearMatch && sourceMatch && searchMatch;
        item.hidden = !show;
        if (show) visibleCount += 1;
      });

      if (emptyEl) emptyEl.hidden = visibleCount > 0;
      if (countEl) {
        countEl.textContent = `Showing ${visibleCount} of ${items.length}`;
      }
      if (resetEl) {
        const isFiltered =
          activeCategory !== "all" ||
          activeYear !== "all" ||
          activeSource !== "all" ||
          searchTerm.length > 0;
        resetEl.hidden = !isFiltered;
      }
      if (updateUrl) syncUrl();
    }

    buttons.forEach((btn) => {
      btn.addEventListener("click", () => {
        activeCategory = (btn.getAttribute("data-filter") || "all").toLowerCase();
        buttons.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
        applyFilter(true);
      });
    });

    if (searchEl) {
      searchEl.addEventListener("input", () => {
        searchTerm = searchEl.value.trim().toLowerCase();
        applyFilter(true);
      });
    }
    if (yearEl) {
      yearEl.addEventListener("change", () => {
        activeYear = (yearEl.value || "all").toLowerCase();
        applyFilter(true);
      });
    }
    if (sourceEl) {
      sourceEl.addEventListener("change", () => {
        activeSource = (sourceEl.value || "all").toLowerCase();
        applyFilter(true);
      });
    }
    if (resetEl) {
      resetEl.addEventListener("click", () => {
        activeCategory = "all";
        activeYear = "all";
        activeSource = "all";
        searchTerm = "";
        buttons.forEach((b) =>
          b.setAttribute("aria-pressed", String((b.getAttribute("data-filter") || "").toLowerCase() === "all"))
        );
        if (searchEl) searchEl.value = "";
        if (yearEl) yearEl.value = "all";
        if (sourceEl) sourceEl.value = "all";
        applyFilter(true);
      });
    }

    applyFilter(false);
  });

  /* --------------------------------------------------------------------------
   * 6. Full-Card Click Delegation (respects native links, selection & modifiers)
   * -------------------------------------------------------------------------- */
  document.querySelectorAll("[data-card-href]").forEach((card) => {
    card.classList.add("is-clickable-row");
    card.addEventListener("click", (e) => {
      if (e.target.closest("a, button, summary, input, select, details")) return;
      const sel = window.getSelection();
      if (sel && sel.toString().trim().length > 0) return;
      const href = card.getAttribute("data-card-href");
      const ext = card.getAttribute("data-card-external") === "true";
      if (!href) return;
      if (ext || e.metaKey || e.ctrlKey) {
        window.open(href, "_blank", "noopener,noreferrer");
      } else {
        window.location.href = href;
      }
    });
  });

  /* --------------------------------------------------------------------------
   * 7. Copy Email Button
   * -------------------------------------------------------------------------- */
  document.querySelectorAll("[data-copy-text]").forEach((btn) => {
    const orig = btn.textContent;
    btn.addEventListener("click", async () => {
      const value = btn.getAttribute("data-copy-text") || "";
      try {
        await navigator.clipboard.writeText(value);
        btn.textContent = "Copied ✓";
        btn.classList.add("is-copied");
        setTimeout(() => {
          btn.textContent = orig;
          btn.classList.remove("is-copied");
        }, 1800);
      } catch (_) {
        btn.textContent = value;
      }
    });
  });

  /* --------------------------------------------------------------------------
   * 8. Back-to-Top Control
   * -------------------------------------------------------------------------- */
  const topBtn = document.querySelector("[data-back-to-top]");
  if (topBtn) {
    function onScroll() {
      topBtn.classList.toggle("is-visible", window.scrollY > 360);
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    topBtn.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }
})();
