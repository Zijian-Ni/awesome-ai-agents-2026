/* Agent Almanac 2026 — progressive enhancement. Every page is readable without this file. */
(function () {
  "use strict";
  var body = document.body;
  var BASE = body.dataset.base || "/";
  var LANG = body.dataset.lang || "en";
  var SHA = body.dataset.sha || "";
  var REPO = body.dataset.repo || "";
  var A = window.ALMANAC || { t: {}, tags: {} };
  var T = A.t;
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var store = {
    get: function (k, s) { try { return (s ? sessionStorage : localStorage).getItem(k); } catch (_) { return null; } },
    set: function (k, v, s) { try { (s ? sessionStorage : localStorage).setItem(k, v); } catch (_) {} }
  };
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function fmt(s, o) { return String(s).replace(/\{(\w+)\}/g, function (_, k) { return o[k] != null ? o[k] : ""; }); }
  function norm(s) { return String(s || "").normalize("NFKC").toLowerCase(); }
  function stars(n) { return n == null ? "" : n >= 1000 ? (n / 1000).toFixed(1).replace(/\.0$/, "") + "k" : String(n); }
  function stripTags(h) { return String(h || "").replace(/<[^>]+>/g, "").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'"); }
  function toast(html, ms) {
    var el = $("[data-toast]"); if (!el) return;
    el.innerHTML = html; el.hidden = false;
    clearTimeout(toast._t);
    if (ms) toast._t = setTimeout(function () { el.hidden = true; }, ms);
  }
  function copy(text) {
    var done = function () { toast(esc(T.copied) + " ✓", 1600); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () {});
    else { var ta = document.createElement("textarea"); ta.value = text; document.body.appendChild(ta); ta.select(); try { document.execCommand("copy"); done(); } catch (_) {} ta.remove(); }
  }

  /* ---------------- theme, menu, language ---------------- */
  var themeBtn = $("[data-theme-toggle]");
  if (themeBtn) themeBtn.addEventListener("click", function () {
    var root = document.documentElement;
    var dark = root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
    root.dataset.theme = dark ? "light" : "dark";
    store.set("almanac-theme", root.dataset.theme);
  });
  var menuBtn = $("[data-menu]"), nav = $("#mast-nav");
  if (menuBtn && nav) {
    var setMenu = function (open) {
      nav.classList.toggle("open", open);
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    };
    menuBtn.addEventListener("click", function (ev) { ev.stopPropagation(); setMenu(!nav.classList.contains("open")); });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && nav.classList.contains("open")) { setMenu(false); menuBtn.focus(); }
    });
    // While open: a menu link navigates and closes; header controls still work;
    // a tap on the page only dismisses the menu, it never activates what lies underneath.
    document.addEventListener("click", function (ev) {
      if (!nav.classList.contains("open") || menuBtn.contains(ev.target)) return;
      if (nav.contains(ev.target)) { if (ev.target.closest("a")) setMenu(false); return; }
      setMenu(false);
      if (!ev.target.closest(".mast")) { ev.preventDefault(); ev.stopPropagation(); }
    }, true);
    window.addEventListener("resize", function () { if (window.innerWidth > 1060) setMenu(false); });
  }
  $$("[data-lang-link]").forEach(function (a) {
    a.addEventListener("click", function () {
      var l = a.getAttribute("href").slice(BASE.length).split("/")[0];
      store.set("almanac-lang", l);
      a.href = a.getAttribute("href").split("#")[0].split("?")[0] + location.search + location.hash;
    });
  });

  /* ---------------- data ---------------- */
  var dataP = null, DATA = null;
  function loadData() {
    if (dataP) return dataP;
    dataP = fetch(BASE + "data/search." + LANG + ".json").then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status);
      return r.json();
    }).then(function (d) {
      var byId = {};
      d.list = d.entries.map(function (r, i) {
        var e = { id: r[0], name: r[1], url: r[2], ch: d.chapters[r[3]] || ["", 0, "", ""], sec: r[4], tags: r[5] ? r[5].split(" ") : [],
          dateLabel: r[6], html: r[7], num: r[8], gh: r[9], repo: r[10], chId: r[11], date: r[12], i: i };
        e.plain = stripTags(e.html);
        e.nName = norm(e.name); e.nText = norm(e.plain + " " + e.sec + " " + e.ch[3] + " " + (e.repo || ""));
        byId[e.id] = e;
        return e;
      });
      d.byId = byId;
      DATA = d;
      return d;
    }).catch(function (err) {
      dataP = null; // allow a retry on the next interaction
      if (pMeta) pMeta.textContent = "⚠ " + (err && err.message || "offline") + " — " + T.search_tips;
      throw err;
    });
    return dataP;
  }
  function entryHref(e) {
    return BASE + LANG + "/" + (e.num ? "c/" + e.chId + "/" : "timeline/") + "#" + e.id;
  }

  /* ---------------- drawer ---------------- */
  var drawer = $("[data-drawer]"), dBody = $("[data-drawer-body]"), current = null, lastFocus = null, pushed = false;
  function itemUrl(id) {
    var u = new URL(location.href);
    if (id) u.searchParams.set("item", id); else u.searchParams.delete("item");
    return u.pathname + u.search + u.hash;
  }
  /* opts.push: a user action opened the drawer, so Back should close it again. */
  function openEntry(id, opts) {
    opts = opts || {};
    return loadData().then(function (d) {
      var e = d.byId[id]; if (!e || !drawer) return;
      current = e;
      renderDrawer(e, d);
      var wasOpen = drawer.open;
      if (!wasOpen && opts.push) { history.pushState({ almanacItem: id }, "", itemUrl(id)); pushed = true; }
      else history.replaceState(pushed ? { almanacItem: id } : history.state, "", itemUrl(id));
      if (!wasOpen) {
        lastFocus = document.activeElement;
        drawer.showModal();
        body.classList.add("drawer-open");
        requestAnimationFrame(function () { drawer.classList.add("is-open"); });
      }
      drawer.scrollTop = 0;
      if (e.repo) liveRepo(e);
    }).catch(function () {});
  }
  function closeDrawer() {
    if (!drawer || !drawer.open) return;
    drawer.classList.remove("is-open");
    var finish = function () { drawer.close(); };
    reduce ? finish() : setTimeout(finish, 200);
  }
  if (drawer) {
    drawer.addEventListener("close", function () {
      drawer.classList.remove("is-open"); body.classList.remove("drawer-open");
      if (pushed) { pushed = false; history.back(); }
      else if (new URLSearchParams(location.search).get("item")) history.replaceState(history.state, "", itemUrl(null));
      if (current) {
        var row = document.getElementById(current.id);
        if (row) { row.classList.add("flash"); setTimeout(function () { row.classList.remove("flash"); }, 1600); }
      }
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    });
    drawer.addEventListener("click", function (ev) { if (ev.target === drawer) closeDrawer(); });
    drawer.addEventListener("cancel", function (ev) { ev.preventDefault(); closeDrawer(); });
    drawer.addEventListener("keydown", function (ev) {
      if (ev.target.tagName === "INPUT") return;
      // Arrow up/down keep scrolling the note; j/k and left/right move between entries.
      if (ev.key === "ArrowRight" || ev.key === "j") { step(1); ev.preventDefault(); }
      if (ev.key === "ArrowLeft" || ev.key === "k") { step(-1); ev.preventDefault(); }
    });
  }
  function siblings() {
    if (!DATA || !current) return [];
    var onPage = $$(".entry[data-id]").filter(function (el) { return !el.hidden && el.offsetParent !== null; }).map(function (el) { return el.dataset.id; });
    if (onPage.indexOf(current.id) >= 0) return onPage;
    return DATA.list.filter(function (x) { return x.chId === current.chId; }).map(function (x) { return x.id; });
  }
  function step(dir) {
    var s = siblings(), i = s.indexOf(current && current.id);
    if (i < 0) return;
    var n = s[i + dir]; if (n) openEntry(n);
  }
  function renderDrawer(e, d) {
    var s = siblings(), i = s.indexOf(e.id);
    var tags = e.tags.map(function (k) { return A.tags[k] ? '<span class="stamp s-' + k + '">' + esc(A.tags[k]) + "</span>" : ""; }).join("");
    var gh = e.gh || [];
    var sheet = "";
    if (e.repo) {
      sheet = '<dl class="spec-sheet" data-sheet>' +
        '<div><dt>GitHub ' + esc(T.stars) + '</dt><dd data-f="stars">' + (gh[0] != null ? "★ " + stars(gh[0]) : "—") + "</dd></div>" +
        '<div><dt>' + esc(T.last_push) + '</dt><dd data-f="pushed">' + esc(gh[1] || "—") + "</dd></div>" +
        '<div><dt>' + esc(T.license) + '</dt><dd data-f="license">' + esc(gh[2] || "—") + "</dd></div>" +
        '<div><dt>' + esc(T.language) + '</dt><dd data-f="lang">' + esc(gh[3] || "—") + "</dd></div></dl>" +
        (gh[4] ? '<p class="fine">' + esc(T.repo_archived) + "</p>" : "");
    }
    var refs = (d.refs[e.id] || []).map(function (r) {
      var href = r[0].indexOf("recipe-") === 0 ? BASE + LANG + "/decide/#recipes" : BASE + LANG + "/decide/#" + r[0];
      return '<li><a href="' + href + '">' + esc(r[1]) + "</a></li>";
    }).join("");
    var chLabel = e.ch[1] ? fmt(A.chapterFmt, { n: ("0" + e.ch[1]).slice(-2) }) : "";
    dBody.innerHTML =
      '<div class="d-bar"><span class="d-crumb">' + (chLabel ? "<b>" + esc(chLabel) + "</b> · " : "") + esc(e.ch[3]) + (e.sec ? " / " + esc(e.sec) : "") + "</span>" +
      '<button class="icon-btn" type="button" data-step="-1" aria-label="' + esc(T.prev) + '"' + (i <= 0 ? " disabled" : "") + '><svg viewBox="0 0 20 20"><path d="m5 12 5-5 5 5"/></svg></button>' +
      '<button class="icon-btn" type="button" data-step="1" aria-label="' + esc(T.next) + '"' + (i < 0 || i >= s.length - 1 ? " disabled" : "") + '><svg viewBox="0 0 20 20"><path d="m5 8 5 5 5-5"/></svg></button>' +
      '<button class="icon-btn" type="button" data-close aria-label="' + esc(T.close) + '"><svg viewBox="0 0 20 20"><path d="M5 5l10 10M15 5 5 15"/></svg></button></div>' +
      '<p class="d-acc">' + (e.num ? "№" + ("000" + e.num).slice(-4) : "✦") + "</p>" +
      '<h2 class="d-title" id="drawer-title">' + esc(e.name) + "</h2>" +
      '<div class="d-stamps">' + tags + (e.dateLabel ? '<span class="d-date">' + esc(e.dateLabel) + "</span>" : "") + "</div>" +
      '<p class="d-desc">' + e.html + "</p>" +
      '<div class="d-actions"><a class="btn" href="' + esc(e.url) + '" target="_blank" rel="noopener">' + esc(T.visit) + ' ↗</a>' +
      '<button class="btn ghost" type="button" data-copy-link>' + esc(T.copy_link) + "</button>" +
      '<button class="btn ghost" type="button" data-copy-md>' + esc(T.copy_md) + "</button></div>" +
      sheet +
      (refs ? '<div class="d-section"><h3>' + esc(T.mentioned_in) + "</h3><ul>" + refs + "</ul></div>" : "");
    $$(".d-desc a", dBody).forEach(function (a) { if (/^https?:/.test(a.getAttribute("href"))) { a.target = "_blank"; a.rel = "noopener"; } });
  }
  window.addEventListener("popstate", function () {
    var id = new URLSearchParams(location.search).get("item");
    if (id) { if (!current || current.id !== id || !drawer.open) openEntry(id); }
    else if (drawer && drawer.open) { pushed = false; closeDrawer(); }
  });
  if (dBody) dBody.addEventListener("click", function (ev) {
    var b = ev.target.closest("button, a"); if (!b || !current) return;
    if (b.hasAttribute("data-close")) closeDrawer();
    else if (b.dataset.step) step(+b.dataset.step);
    else if (b.hasAttribute("data-copy-link")) copy(location.origin + BASE + LANG + "/" + (current.num ? "c/" + current.chId + "/" : "timeline/") + "?item=" + current.id + "#" + current.id);
    else if (b.hasAttribute("data-copy-md")) copy("- [" + current.name + "](" + current.url + ") - " + current.plain);
    else if (b.tagName === "A" && b.getAttribute("href").indexOf(BASE + LANG + "/decide/") === 0 && body.dataset.page === "decide") {
      closeDrawer();
    }
  });
  function liveRepo(e) {
    var key = "gh:" + e.repo, cached = store.get(key, true), now = Date.now();
    var apply = function (j) {
      if (!j || current !== e) return;
      var sh = $("[data-sheet]", dBody); if (!sh) return;
      var set = function (f, v) { var el = $('[data-f="' + f + '"]', sh); if (el && v) el.textContent = v; };
      set("stars", "★ " + stars(j.stargazers_count)); set("pushed", (j.pushed_at || "").slice(0, 10));
      set("license", j.license && j.license.spdx_id !== "NOASSERTION" ? j.license.spdx_id : ""); set("lang", j.language);
    };
    if (cached) { try { var c = JSON.parse(cached); if (now - c.t < 30 * 60e3) return apply(c.j); } catch (_) {} }
    if (store.get("gh:limited", true)) return;
    fetch("https://api.github.com/repos/" + e.repo, { headers: { Accept: "application/vnd.github+json" } }).then(function (r) {
      if (!r.ok) { if (r.status === 403 || r.status === 429) store.set("gh:limited", "1", true); return null; }
      return r.json();
    }).then(function (j) {
      if (!j) return;
      var slim = { stargazers_count: j.stargazers_count, pushed_at: j.pushed_at, license: j.license, language: j.language };
      store.set(key, JSON.stringify({ t: now, j: slim }), true); apply(slim);
    }).catch(function () {});
  }
  document.addEventListener("click", function (ev) {
    var t = ev.target.closest("[data-open]");
    if (t) {
      if (ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.button === 1) return; // let links open in a new tab
      ev.preventDefault(); openEntry(t.dataset.open, { push: true }); return;
    }
    var row = ev.target.closest(".entry[data-id]");
    if (row && !ev.target.closest("a, button") && !(window.getSelection && String(window.getSelection()))) openEntry(row.dataset.id, { push: true });
  });

  /* ---------------- command palette ---------------- */
  var pal = $("[data-palette]"), pIn = $("[data-pal-input]"), pList = $("[data-pal-list]"), pMeta = $("[data-pal-meta]");
  var results = [], sel = 0, composing = false, shown = 0;
  function openPalette(q) {
    if (!pal) return;
    if (!pal.open) pal.showModal();
    if (q != null) pIn.value = q;
    pIn.focus(); pIn.select && q == null && pIn.select();
    loadData().then(function () { search(); }, function () {});
  }
  function closePalette() { if (pal && pal.open) pal.close(); }
  if (pal) {
    pal.addEventListener("click", function (ev) { if (ev.target === pal) closePalette(); });
    pIn.addEventListener("compositionstart", function () { composing = true; });
    pIn.addEventListener("compositionend", function () { composing = false; search(); });
    pIn.addEventListener("input", function () { if (!composing) search(); });
    pIn.addEventListener("keydown", function (ev) {
      if (ev.isComposing || composing) return;
      if (ev.key === "ArrowDown") { move(1); ev.preventDefault(); }
      else if (ev.key === "ArrowUp") { move(-1); ev.preventDefault(); }
      else if (ev.key === "Enter") { choose(results[sel]); ev.preventDefault(); }
    });
    pList.addEventListener("click", function (ev) {
      var li = ev.target.closest("li[data-i]"); if (li) choose(results[+li.dataset.i]);
    });
    pList.addEventListener("scroll", function () {
      if (pList.scrollTop + pList.clientHeight > pList.scrollHeight - 80 && shown < results.length) renderResults(shown + 20);
    });
  }
  function parseQuery(q) {
    var out = { terms: [], tag: [], notag: [], cat: [] };
    norm(q).split(/\s+/).forEach(function (w) {
      if (!w) return;
      var m = /^(-?)(tag|cat):(.+)$/.exec(w);
      if (m) { (m[2] === "tag" ? (m[1] ? out.notag : out.tag) : out.cat).push(m[3]); }
      else out.terms.push(w);
    });
    return out;
  }
  function tagMatch(e, t) {
    return e.tags.some(function (k) { return k.indexOf(t) === 0 || norm(A.tags[k] || "").indexOf(t) === 0; });
  }
  function search() {
    if (!DATA) return;
    var q = pIn.value.trim(), Q = parseQuery(q), out = [];
    if (!q) {
      out = DATA.chapters.filter(function (c) { return c[1]; }).map(function (c) { return { k: "chapter", c: c, s: 0 }; });
    } else {
      var terms = Q.terms;
      DATA.list.forEach(function (e) {
        if (Q.tag.length && !Q.tag.every(function (t) { return tagMatch(e, t); })) return;
        if (Q.notag.some(function (t) { return tagMatch(e, t); })) return;
        if (Q.cat.length && !Q.cat.every(function (c) { return e.chId.indexOf(c) >= 0 || norm(e.ch[3]).indexOf(c) >= 0; })) return;
        var s = 1;
        for (var i = 0; i < terms.length; i++) {
          var t = terms[i], n = e.nName.indexOf(t);
          if (n === 0) s += 120; else if (n > 0) s += (/[\s\-/(]/.test(e.nName.charAt(n - 1)) ? 70 : 45);
          else if (e.nText.indexOf(t) >= 0) s += 8; else return;
        }
        if (e.nName === norm(q)) s += 200;
        if (e.date) s += Math.max(0, (+e.date.slice(0, 4) - 2024)) + (+e.date.slice(5, 7) || 0) / 12;
        if (e.tags.indexOf("archived") >= 0) s -= 10;
        out.push({ k: "entry", e: e, s: s });
      });
      if (!Q.tag.length && !Q.notag.length && terms.length) {
        DATA.chapters.forEach(function (c) {
          var nt = norm(c[3]); if (terms.every(function (t) { return nt.indexOf(t) >= 0 || c[0].indexOf(t) >= 0; })) out.push({ k: "chapter", c: c, s: 150 });
        });
        DATA.scenarios.forEach(function (sc) {
          var a = norm(sc[1]), b = norm(sc[2]); var s = 0;
          for (var i = 0; i < terms.length; i++) { if (a.indexOf(terms[i]) >= 0) s += 30; else if (b.indexOf(terms[i]) >= 0) s += 6; else return; }
          out.push({ k: "scenario", sc: sc, s: s });
        });
        DATA.events.forEach(function (ev) {
          var a = norm(ev[2]);
          if (terms.every(function (t) { return a.indexOf(t) >= 0; })) out.push({ k: "event", ev: ev, s: 4 });
        });
      }
      out.sort(function (a, b) { return b.s - a.s; });
    }
    results = out; sel = 0;
    pMeta.textContent = q ? (out.length ? fmt(T.results, { n: out.length }) + " · " + T.search_tips : fmt(T.no_results, { q: q })) : T.search_tips;
    renderResults(20);
    pList.scrollTop = 0;
  }
  function hl(text, terms) {
    var h = esc(text);
    terms.forEach(function (t) {
      if (!t) return;
      var et = esc(t).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
      try { h = h.replace(new RegExp("(" + et + ")", "ig"), "<mark>$1</mark>"); } catch (_) {}
    });
    return h;
  }
  function renderResults(n) {
    var terms = parseQuery(pIn.value).terms;
    shown = Math.min(n, results.length);
    if (!results.length) {
      pList.innerHTML = pIn.value.trim() ? '<li class="pal-empty" role="presentation">' + esc(fmt(T.no_results, { q: pIn.value.trim() })) + "</li>" : "";
      pIn.removeAttribute("aria-activedescendant"); pIn.setAttribute("aria-expanded", "false"); return;
    }
    pIn.setAttribute("aria-expanded", "true");
    pList.innerHTML = results.slice(0, shown).map(function (r, i) {
      var kind, title, sub;
      if (r.k === "entry") {
        var e = r.e;
        kind = T.kind_entry; title = hl(e.name, terms) + e.tags.slice(0, 2).map(function (k) { return '<span class="stamp s-' + k + '">' + esc(A.tags[k] || k) + "</span>"; }).join("");
        sub = esc(e.ch[3] + (e.dateLabel ? " · " + e.dateLabel : "") + " — " + e.plain.slice(0, 140));
      } else if (r.k === "chapter") {
        kind = T.kind_chapter; title = esc(r.c[2] + " " + r.c[3]); sub = r.c[1] ? esc(fmt(A.chapterFmt, { n: ("0" + r.c[1]).slice(-2) })) : "";
      } else if (r.k === "scenario") {
        kind = T.kind_scenario; title = hl(r.sc[1], terms); sub = esc(r.sc[2].slice(0, 150));
      } else {
        kind = T.kind_event; title = hl(r.ev[2].slice(0, 120), terms); sub = esc(r.ev[1] + " · " + r.ev[3]);
      }
      return '<li role="option" id="pal-o' + i + '" data-i="' + i + '" aria-selected="' + (i === sel) + '"><span class="pal-kind">' + esc(kind) +
        '</span><span class="pal-title">' + title + '</span><span class="pal-sub">' + sub + "</span></li>";
    }).join("");
    pIn.setAttribute("aria-activedescendant", "pal-o" + sel);
  }
  function move(d) {
    if (!results.length) return;
    sel = Math.max(0, Math.min(results.length - 1, sel + d));
    if (sel >= shown) renderResults(sel + 20);
    $$("li[data-i]", pList).forEach(function (li) { li.setAttribute("aria-selected", +li.dataset.i === sel ? "true" : "false"); });
    var cur = $("#pal-o" + sel); if (cur) cur.scrollIntoView({ block: "nearest" });
    pIn.setAttribute("aria-activedescendant", "pal-o" + sel);
  }
  function choose(r) {
    if (!r) return;
    if (r.k === "entry") { closePalette(); openEntry(r.e.id, { push: true }); }
    else if (r.k === "chapter") location.href = r.c[1] ? BASE + LANG + "/c/" + r.c[0] + "/" : BASE + LANG + "/timeline/#notable";
    else if (r.k === "scenario") { closePalette(); goTo(BASE + LANG + "/decide/#" + r.sc[0]); }
    else { closePalette(); goTo(BASE + LANG + "/timeline/#m-" + (r.ev[0] || "undated")); }
  }
  function goTo(url) {
    var u = new URL(url, location.href);
    if (u.pathname === location.pathname) { location.hash = u.hash; onHash(); }
    else location.href = url;
  }
  $$("[data-search]").forEach(function (b) { b.addEventListener("click", function () { openPalette(); }); });
  var heroIn = $("[data-hero-input]"), heroForm = $("[data-hero-search]");
  if (heroForm) heroForm.addEventListener("submit", function (ev) { ev.preventDefault(); openPalette(heroIn.value); });
  if (heroIn) {
    heroIn.addEventListener("input", function (ev) { if (ev.isComposing) return; var v = heroIn.value; heroIn.value = ""; openPalette(v); });
    heroIn.addEventListener("compositionend", function () { var v = heroIn.value; heroIn.value = ""; openPalette(v); });
    heroIn.addEventListener("focus", function () { loadData().catch(function () {}); });
  }
  document.addEventListener("keydown", function (ev) {
    var tag = (ev.target.tagName || "").toLowerCase(), typing = tag === "input" || tag === "textarea" || ev.target.isContentEditable;
    if ((ev.key === "k" || ev.key === "K") && (ev.metaKey || ev.ctrlKey)) { ev.preventDefault(); pal && pal.open ? closePalette() : openPalette(); }
    else if (ev.key === "/" && !typing && !(drawer && drawer.open)) { ev.preventDefault(); openPalette(); }
  });

  /* ---------------- chapter pages: filters, view, sub-nav ---------------- */
  var parts = $("[data-parts]");
  if (parts && body.dataset.page === "chapter") {
    var chips = $$("[data-filter]");
    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        var f = c.dataset.filter;
        chips.forEach(function (x) { x.setAttribute("aria-pressed", x === c ? "true" : "false"); });
        $$(".entry", parts).forEach(function (el) { el.hidden = !!f && (" " + el.dataset.tags + " ").indexOf(" " + f + " ") < 0; });
        $$(".ledger > li:not(.entry)", parts).forEach(function (el) { el.hidden = !!f; });
        $$(".part", parts).forEach(function (p) { p.hidden = !!f && !$(".entry:not([hidden])", p); });
      });
    });
    var views = $$("[data-view]");
    var setView = function (v) {
      parts.classList.toggle("cards", v === "cards");
      views.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.view === v ? "true" : "false"); });
      store.set("almanac-view", v);
    };
    views.forEach(function (b) { b.addEventListener("click", function () { setView(b.dataset.view); }); });
    if (store.get("almanac-view") === "cards") setView("cards");
    var subs = $$("[data-sub]");
    if (subs.length && "IntersectionObserver" in window) {
      var vis = {};
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (en) { vis[en.target.id] = en.isIntersecting; });
        var first = subs.filter(function (a) { return vis[a.dataset.sub]; })[0];
        if (first) subs.forEach(function (a) {
          var on = a === first; a.classList.toggle("active", on);
          if (on && a.parentNode.scrollTo) a.parentNode.scrollTo({ left: a.offsetLeft - 24, behavior: reduce ? "auto" : "smooth" });
        });
      }, { rootMargin: "-140px 0px -55% 0px" });
      subs.forEach(function (a) { var s = document.getElementById(a.dataset.sub); if (s) io.observe(s); });
    }
  }

  /* ---------------- decision desk ---------------- */
  var sFilter = $("[data-scen-filter]");
  if (sFilter) sFilter.addEventListener("input", function () {
    var q = norm(sFilter.value.trim());
    $$("[data-scen]").forEach(function (d) {
      var hit = !q || norm(d.textContent).indexOf(q) >= 0;
      d.hidden = !hit; if (q && hit) d.open = norm($("summary", d).textContent).indexOf(q) < 0 ? true : d.open;
    });
    $$(".sgroup").forEach(function (g) { g.hidden = !$("[data-scen]:not([hidden])", g); });
  });
  function onHash() {
    var id = decodeURIComponent(location.hash.slice(1)); if (!id) return;
    var el = document.getElementById(id);
    if (el && el.tagName === "DETAILS") { el.open = true; el.classList.add("flash"); setTimeout(function () { el.classList.remove("flash"); }, 2000); }
    if (el) el.scrollIntoView({ block: "start", behavior: reduce ? "auto" : "smooth" });
  }
  window.addEventListener("hashchange", onHash);

  /* ---------------- compare tables ---------------- */
  function cellVal(td) {
    var t = (td.textContent || "").trim(), m = t.replace(/,/g, "").match(/-?\d+(\.\d+)?/);
    if (!m) return { n: null, t: norm(t) };
    var n = parseFloat(m[0]), u = t.slice(t.indexOf(m[0]) + m[0].length).trim().charAt(0).toUpperCase();
    if (u === "K") n *= 1e3; else if (u === "M") n *= 1e6; else if (u === "B") n *= 1e9;
    return { n: n, t: norm(t) };
  }
  $$("table.cmp").forEach(function (tbl) {
    var heads = $$("thead th", tbl);
    heads.forEach(function (th, ci) {
      if (!th.hasAttribute("data-sort")) return;
      th.tabIndex = 0;
      var sort = function () {
        var dir = th.getAttribute("aria-sort") === "ascending" ? "descending" : "ascending";
        heads.forEach(function (h) { h.removeAttribute("aria-sort"); }); th.setAttribute("aria-sort", dir);
        var tb = tbl.tBodies[0], rows = Array.prototype.slice.call(tb.rows);
        rows.sort(function (a, b) {
          var x = cellVal(a.cells[ci]), y = cellVal(b.cells[ci]), r;
          if (x.n != null && y.n != null) r = x.n - y.n; else if (x.n != null) r = -1; else if (y.n != null) r = 1; else r = x.t.localeCompare(y.t);
          return dir === "ascending" ? r : -r;
        });
        rows.forEach(function (r) { tb.appendChild(r); });
      };
      th.addEventListener("click", sort);
      th.addEventListener("keydown", function (ev) { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); sort(); } });
    });
  });
  var bar = $("[data-cmp-bar]"), sheet = $("[data-cmp-sheet]");
  if (bar) {
    var picked = function () { return $$("table.cmp input:checked"); };
    var update = function (changed) {
      var p = picked();
      if (changed && changed.checked) {
        var tid = changed.closest("table").dataset.cmp;
        p.forEach(function (i) { if (i !== changed && i.closest("table").dataset.cmp !== tid) i.checked = false; });
        p = picked();
        if (p.length > 2) { p.filter(function (i) { return i !== changed; })[0].checked = false; p = picked(); }
      }
      $$("table.cmp tr").forEach(function (tr) { var c = $("input", tr); tr.classList.toggle("picked", !!(c && c.checked)); });
      bar.hidden = !p.length;
      $("[data-cmp-count]", bar).textContent = p.length === 2 ? "2 / 2" : T.compare_pick + " · " + p.length + " / 2";
      $("[data-cmp-go]", bar).disabled = p.length !== 2;
      var u = new URL(location.href);
      if (p.length) { u.searchParams.set("t", p[0].closest("table").dataset.cmp); u.searchParams.set("r", p.map(function (i) { return i.value; }).join(",")); }
      else { u.searchParams.delete("t"); u.searchParams.delete("r"); }
      history.replaceState(null, "", u.pathname + u.search + u.hash);
    };
    document.addEventListener("change", function (ev) { if (ev.target.matches("table.cmp input[type=checkbox]")) update(ev.target); });
    $("[data-cmp-clear]", bar).addEventListener("click", function () { picked().forEach(function (i) { i.checked = false; }); update(); });
    $("[data-cmp-go]", bar).addEventListener("click", function () {
      var p = picked(); if (p.length !== 2) return;
      var tbl = p[0].closest("table"), heads = $$("thead th", tbl).slice(1);
      var rows = p.map(function (i) { return i.closest("tr"); });
      var cells = rows.map(function (r) { return Array.prototype.slice.call(r.cells, 1); });
      var h = '<div class="sheet-head"><h2>' + esc(stripTags(cells[0][0].innerHTML)) + " ↔ " + esc(stripTags(cells[1][0].innerHTML)) +
        '</h2><button class="icon-btn" type="button" data-sheet-close aria-label="' + esc(T.close) + '"><svg viewBox="0 0 20 20"><path d="M5 5l10 10M15 5 5 15"/></svg></button></div><div class="vs">';
      h += '<div class="k blank"></div><div class="hd">' + cells[0][0].innerHTML + '</div><div class="hd">' + cells[1][0].innerHTML + "</div>";
      heads.slice(1).forEach(function (th, k) {
        var a = cells[0][k + 1], b = cells[1][k + 1], diff = a && b && a.textContent.trim() !== b.textContent.trim();
        h += '<div class="k">' + th.innerHTML + '</div><div' + (diff ? ' class="diff"' : "") + ">" + (a ? a.innerHTML : "—") + "</div><div" + (diff ? ' class="diff"' : "") + ">" + (b ? b.innerHTML : "—") + "</div>";
      });
      $("[data-cmp-body]", sheet).innerHTML = h + "</div>";
      sheet.showModal();
    });
    sheet.addEventListener("click", function (ev) { if (ev.target === sheet || ev.target.closest("[data-sheet-close]")) sheet.close(); });
    var qs = new URLSearchParams(location.search);
    if (qs.get("t") && qs.get("r")) {
      var tbl = $('table.cmp[data-cmp="' + qs.get("t").replace(/"/g, "") + '"]');
      if (tbl) {
        qs.get("r").split(",").slice(0, 2).forEach(function (r) { var c = $('input[value="' + r.replace(/\D/g, "") + '"]', tbl); if (c) c.checked = true; });
        update(); tbl.scrollIntoView({ block: "center" });
      }
    }
  }

  /* ---------------- chronicle ---------------- */
  var tlChips = $$("[data-tl-filter]");
  tlChips.forEach(function (c) {
    c.addEventListener("click", function () {
      var f = c.dataset.tlFilter;
      tlChips.forEach(function (x) { x.setAttribute("aria-pressed", x === c ? "true" : "false"); });
      $$(".chron li").forEach(function (li) { li.hidden = !!f && (" " + li.dataset.cat + " ").indexOf(" " + f + " ") < 0; });
      $$(".month").forEach(function (m) { m.hidden = !$(".chron li:not([hidden])", m); });
    });
  });
  var scrub = $$(".scrubber a");
  if (scrub.length && "IntersectionObserver" in window) {
    var mvis = {};
    var mio = new IntersectionObserver(function (es) {
      es.forEach(function (en) { mvis[en.target.id] = en.isIntersecting; });
      var first = scrub.filter(function (a) { return mvis[a.getAttribute("href").slice(1)]; })[0];
      if (first) scrub.forEach(function (a) { a.classList.toggle("active", a === first); if (a === first && a.parentNode.scrollTo) a.parentNode.scrollTo({ left: a.offsetLeft - 40, behavior: reduce ? "auto" : "smooth" }); });
    }, { rootMargin: "-130px 0px -60% 0px" });
    scrub.forEach(function (a) { var s = document.getElementById(a.getAttribute("href").slice(1)); if (s) mio.observe(s); });
  }

  /* ---------------- live: new edition + repo pulse ---------------- */
  function checkEdition() {
    if (document.hidden) return;
    fetch(BASE + "edition.json", { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (j && j.commit && SHA && j.commit !== SHA && SHA !== "local") {
        toast("<span>" + esc(T.new_edition) + '</span><button class="btn" type="button" onclick="location.reload()">' + esc(T.reload) + "</button>");
      }
    }).catch(function () {});
  }
  setTimeout(checkEdition, 4000);
  setInterval(checkEdition, 10 * 60e3);
  document.addEventListener("visibilitychange", function () { if (!document.hidden) checkEdition(); });
  (function repoPulse() {
    var live = $("[data-live]"), starsEl = $("[data-repo-stars]");
    var show = function (j) {
      if (!j) return;
      if (starsEl && j.s != null) starsEl.textContent = stars(j.s);
      if (live && j.p) {
        var mins = Math.max(1, Math.round((Date.now() - Date.parse(j.p)) / 60000));
        var rel = typeof Intl !== "undefined" && Intl.RelativeTimeFormat ? new Intl.RelativeTimeFormat(document.documentElement.lang, { numeric: "auto" }) : null;
        var txt = mins < 60 ? (rel ? rel.format(-mins, "minute") : mins + "m") : mins < 2880 ? (rel ? rel.format(-Math.round(mins / 60), "hour") : Math.round(mins / 60) + "h") : (rel ? rel.format(-Math.round(mins / 1440), "day") : Math.round(mins / 1440) + "d");
        live.textContent = "main · " + txt; live.title = j.p; live.hidden = false;
      }
    };
    var c = store.get("repo-pulse", true);
    if (c) { try { c = JSON.parse(c); if (Date.now() - c.t < 15 * 60e3) return show(c); } catch (_) {} }
    if (!REPO) return;
    fetch("https://api.github.com/repos/" + REPO).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (!j) return;
      var o = { t: Date.now(), s: j.stargazers_count, p: j.pushed_at };
      store.set("repo-pulse", JSON.stringify(o), true); show(o);
    }).catch(function () {});
  })();

  /* ---------------- deep links ---------------- */
  var qp = new URLSearchParams(location.search);
  if (qp.get("item")) {
    var row0 = document.getElementById(qp.get("item"));
    if (row0) row0.scrollIntoView({ block: "center" });
    openEntry(qp.get("item"));
  } else {
    if (qp.get("q")) openPalette(qp.get("q"));
    if (location.hash) setTimeout(onHash, 60);
  }
})();
