(function () {
  "use strict";

  const data = window.NEW_YEAR_CUP_DATA || {};
  const list = (value) => Array.isArray(value) ? value : [];
  const text = (value) => String(value == null ? "" : value);

  const menu = document.getElementById("site-navigation");
  const toggle = document.querySelector(".menu-toggle");
  if (menu && toggle) {
    function closeMenu(refocus) {
      toggle.setAttribute("aria-expanded", "false");
      toggle.setAttribute("aria-label", "開啟選單");
      menu.classList.remove("is-open");
      if (refocus) toggle.focus();
    }
    toggle.addEventListener("click", () => {
      const isOpen = toggle.getAttribute("aria-expanded") !== "true";
      toggle.setAttribute("aria-expanded", text(isOpen));
      toggle.setAttribute("aria-label", isOpen ? "關閉選單" : "開啟選單");
      menu.classList.toggle("is-open", isOpen);
    });
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && menu.classList.contains("is-open")) closeMenu(true);
    });
    document.addEventListener("click", (event) => {
      if (menu.classList.contains("is-open") && !menu.contains(event.target) && !toggle.contains(event.target)) closeMenu(false);
    });
    window.addEventListener("resize", () => {
      if (window.innerWidth > 1060 && menu.classList.contains("is-open")) closeMenu(false);
    });
  }

  function safeLink(url) {
    if (!url || typeof url !== "string") return "";
    const relative = !url.startsWith("//") && !url.startsWith("/") && !/^[a-zA-Z][a-zA-Z0-9+.-]*:/.test(url);
    try {
      const target = new URL(url, window.location.href);
      return relative || ["http:", "https:"].includes(target.protocol) ? target.href : "";
    } catch (_) { return ""; }
  }

  function make(tag, className, content) {
    const el = document.createElement(tag);
    if (className) el.className = className;
    if (content !== undefined) el.textContent = text(content);
    return el;
  }

  const announcementsRoot = document.getElementById("official-announcements");
  if (announcementsRoot) {
    const items = list(data.announcements).filter((a) => a && a.title && a.body);
    const empty = document.getElementById("announcements-empty");
    items.forEach((item) => {
      const card = make("article", "announcement-item");
      const top = make("div", "notice-top");
      const category = make("span", "tag tag-muted", item.category || "大會公告");
      const date = make("time", "", item.date || "");
      if (/^\d{4}-\d{2}-\d{2}$/.test(text(item.date))) date.dateTime = item.date;
      top.append(category, date);
      card.append(top, make("h3", "", item.title), make("p", "", item.body));
      const href = safeLink(item.url);
      if (href) {
        const more = make("a", "text-action", "查看完整公告 ↗");
        more.href = href;
        more.target = "_blank";
        more.rel = "noopener noreferrer";
        card.append(more);
      }
      announcementsRoot.append(card);
    });
    if (empty) empty.hidden = items.length > 0;
  }

  const fixturesRoot = document.querySelector("[data-fixtures]");
  if (fixturesRoot) {
    const fixtures = list(data.fixtures).filter((item) => item && item.date && item.time && item.home && item.away);
    const groups = [...new Set([...list(data.groups), ...fixtures.map((f) => f.group)].filter((g) => typeof g === "string" && g.trim()))];
    const groupsRoot = document.querySelector("[data-group-filters]");
    const groupWrapper = document.getElementById("match-groups");
    let day = "all";
    let group = "all";

    function choose(buttons, chosen) {
      buttons.forEach((button) => {
        const active = button === chosen;
        button.classList.toggle("is-active", active);
        button.setAttribute("aria-pressed", text(active));
      });
    }

    function renderFixtures() {
      fixturesRoot.replaceChildren();
      const visible = fixtures.filter((f) => (day === "all" || f.date === day) && (group === "all" || f.group === group))
        .sort((a, b) => text(a.date).localeCompare(text(b.date)) || text(a.time).localeCompare(text(b.time)));
      visible.forEach((f) => {
        const card = make("article", "fixture-item");
        const when = make("div", "fixture-when", `${text(f.date).replace("2027-", "")} · ${f.time}${f.group ? " / " + f.group : ""}`);
        const info = make("div", "fixture-info");
        info.append(make("strong", "", `${f.home}  VS  ${f.away}`), make("small", "", f.field || "詳細場地待公告"));
        const complete = Number.isInteger(f.homeScore) && Number.isInteger(f.awayScore);
        const score = make("span", "fixture-score", complete ? `${f.homeScore} : ${f.awayScore}` : "未開賽");
        card.append(when, info, score);
        fixturesRoot.append(card);
      });
      const empty = document.querySelector("[data-fixtures-empty]");
      if (empty) empty.hidden = visible.length > 0;
      const status = document.querySelector("[data-fixture-status]");
      if (status) status.textContent = fixtures.length > 0 ? "已載入賽程資料" : "正式賽程待公告";
    }

    document.querySelectorAll("[data-day]").forEach((button) => {
      button.addEventListener("click", () => {
        day = button.dataset.day;
        choose(document.querySelectorAll("[data-day]"), button);
        renderFixtures();
      });
    });
    if (groupsRoot && groupWrapper && groups.length) {
      groupWrapper.hidden = false;
      ["all", ...groups].forEach((g) => {
        const chip = make("button", "filter-chip" + (g === "all" ? " is-active" : ""), g === "all" ? "全部組別" : g);
        chip.type = "button";
        chip.setAttribute("aria-pressed", g === "all" ? "true" : "false");
        chip.addEventListener("click", () => {
          group = g;
          choose(groupsRoot.querySelectorAll("button"), chip);
          renderFixtures();
        });
        groupsRoot.append(chip);
      });
    }
    renderFixtures();

    const tabs = [...document.querySelectorAll("[data-tab]")];
    function setTab(id, focus) {
      tabs.forEach((tab) => {
        const active = tab.dataset.tab === id;
        tab.classList.toggle("is-active", active);
        tab.setAttribute("aria-selected", text(active));
        tab.tabIndex = active ? 0 : -1;
        const panel = document.getElementById("tab-panel-" + tab.dataset.tab);
        if (panel) panel.hidden = !active;
        if (active && focus) tab.focus();
      });
    }
    tabs.forEach((tab, i) => {
      tab.addEventListener("click", () => setTab(tab.dataset.tab, false));
      tab.addEventListener("keydown", (event) => {
        const step = event.key === "ArrowRight" ? 1 : event.key === "ArrowLeft" ? -1 : 0;
        if (step) {
          event.preventDefault();
          setTab(tabs[(i + step + tabs.length) % tabs.length].dataset.tab, true);
        }
      });
    });
  }

  const scorersRoot = document.querySelector("[data-scorer-list]");
  if (scorersRoot) {
    const entries = list(data.scorers).filter((s) => s && s.name && Number.isInteger(s.goals) && s.goals >= 0);
    const groups = [...new Set([...list(data.groups), ...entries.map((s) => s.group)].filter((g) => typeof g === "string" && g.trim()))];
    const wrapper = document.getElementById("scorer-groups");
    const filters = document.querySelector("[data-scorer-filters]");
    let selectedGroup = "all";
    function renderScorers() {
      scorersRoot.replaceChildren();
      const visible = entries.filter((s) => selectedGroup === "all" || s.group === selectedGroup)
        .sort((a, b) => b.goals - a.goals || text(a.name).localeCompare(text(b.name), "zh-Hant"));
      visible.forEach((s, i) => {
        const row = make("div", "scorer-row");
        const name = make("div", "scorer-name");
        name.append(make("span", "", s.name), make("small", "", [s.team, s.group].filter(Boolean).join(" · ")));
        const goals = make("div", "scorer-goals", s.goals + " 球");
        row.append(make("span", "scorer-place", i + 1), name, goals);
        scorersRoot.append(row);
      });
      const empty = document.querySelector("[data-scorers-empty]");
      if (empty) empty.hidden = visible.length > 0;
      const status = document.querySelector("[data-scorer-status]");
      if (status) status.textContent = entries.length ? "已載入進球資料" : "進球紀錄待公告";
    }
    if (wrapper && filters && groups.length) {
      wrapper.hidden = false;
      ["all", ...groups].forEach((g) => {
        const chip = make("button", "filter-chip" + (g === "all" ? " is-active" : ""), g === "all" ? "全部組別" : g);
        chip.type = "button";
        chip.setAttribute("aria-pressed", g === "all" ? "true" : "false");
        chip.addEventListener("click", () => {
          selectedGroup = g;
          filters.querySelectorAll("button").forEach((b) => {
            const active = b === chip;
            b.classList.toggle("is-active", active);
            b.setAttribute("aria-pressed", text(active));
          });
          renderScorers();
        });
        filters.append(chip);
      });
    }
    renderScorers();
  }

  const pdfAnchor = document.querySelector("[data-regulations-pdf]");
  const pdfUrl = safeLink(data.regulationsPdf);
  if (pdfAnchor && pdfUrl) {
    pdfAnchor.href = pdfUrl;
    pdfAnchor.hidden = false;
    const title = document.querySelector(".regulations-copy h2");
    const status = document.querySelector(".regulations-copy .tag");
    if (title) title.textContent = "正式競賽規程已提供";
    if (status) status.textContent = "規程已公告";
  }
})();
