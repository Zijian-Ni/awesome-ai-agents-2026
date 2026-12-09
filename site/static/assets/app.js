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
    // Keep feedback in the top layer when the action came from a modal.
    var host = document.activeElement.closest("dialog[open]") || body;
    if (el.parentNode !== host) host.appendChild(el);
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

  /* ---------------- fuzzy matching ----------------
     One engine for the palette and every on-page filter.
     prep() folds a name (NFKC, lower case, no accents) and records word starts and
     initials, so "sd" finds Seedance / Stable Diffusion, "cc" finds Claude Code and
     "cluade" (a typo) still finds Claude. */
  var CJK = /[⺀-⿿぀-ヿ㐀-䶿一-鿿가-힯豈-﫿]/;
  var LETTER = /[\p{L}\p{N}]/u;
  function fold(x) { return String(x == null ? "" : x).normalize("NFKC").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  function prep(str) {
    var chars = Array.from(String(str == null ? "" : str)), P = { s: "", map: [], ws: [], ini: "", iniPos: [], words: [] };
    var prev = 0, word = null;
    for (var i = 0; i < chars.length; i++) {
      var c = chars[i], f = fold(c);
      var type = CJK.test(c) ? 4 : /[0-9]/.test(c) ? 3 : LETTER.test(c) ? (c !== c.toLowerCase() ? 2 : 1) : 5;
      var start = type !== 5 && (prev === 0 || prev === 5 || type === 4 || prev === 4 || (type === 2 && prev === 1) || ((type === 3) !== (prev === 3)));
      if (start) { word = { at: P.s.length, w: "" }; P.words.push(word); P.ini += f.charAt(0); P.iniPos.push(P.s.length); }
      if (type === 5) word = null;
      for (var k = 0; k < f.length; k++) {
        P.ws.push(start && k === 0); P.map.push(i); P.s += f.charAt(k);
        if (word) word.w += f.charAt(k);
      }
      prev = type;
    }
    P.chars = chars;
    return P;
  }
  function dl(a, b, max) { // Damerau-Levenshtein distance, early exit above max
    if (Math.abs(a.length - b.length) > max) return max + 1;
    var d = [], i, j;
    for (i = 0; i <= a.length; i++) { d[i] = [i]; }
    for (j = 0; j <= b.length; j++) d[0][j] = j;
    for (i = 1; i <= a.length; i++) {
      var rowMin = Infinity;
      for (j = 1; j <= b.length; j++) {
        var cost = a.charAt(i - 1) === b.charAt(j - 1) ? 0 : 1;
        d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + cost);
        if (i > 1 && j > 1 && a.charAt(i - 1) === b.charAt(j - 2) && a.charAt(i - 2) === b.charAt(j - 1)) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
        if (d[i][j] < rowMin) rowMin = d[i][j];
      }
      if (rowMin > max) return max + 1;
    }
    return d[a.length][b.length];
  }
  function range(a, n) { var r = []; for (var i = 0; i < n; i++) r.push(a + i); return r; }
  /* Score one query term against a prepared name. Higher is better; null = no match. */
  function scoreName(t, P) {
    if (!t || !P.s) return null;
    var s = P.s, i = s.indexOf(t);
    if (i >= 0) {
      if (i === 0) return { s: t.length === s.length ? 170 : 115, hit: range(0, t.length) };
      // a one- or two-letter term inside a later word ("sd" in "Agent SDK") is weak evidence
      return { s: P.ws[i] ? (t.length <= 2 ? 58 : 88) : CJK.test(t) ? 80 : 52, hit: range(i, t.length) };
    }
    if (CJK.test(t)) { // characters in order, close together
      var pc = [], from = 0;
      for (var a = 0; a < t.length; a++) { var q = s.indexOf(t.charAt(a), from); if (q < 0) return null; pc.push(q); from = q + 1; }
      return pc[pc.length - 1] - pc[0] < t.length * 3 ? { s: 34, hit: pc } : null;
    }
    if (t.length >= 2) {
      var k = P.ini.indexOf(t);
      if (k >= 0) return { s: k === 0 ? 80 : 64, hit: P.iniPos.slice(k, k + t.length) };
      var best = null;
      for (var w = 0; w < s.length; w++) {
        if (!P.ws[w] || s.charAt(w) !== t.charAt(0)) continue;
        var pos = [w], at = w + 1, ok = true;
        for (var b = 1; b < t.length; b++) { var x = s.indexOf(t.charAt(b), at); if (x < 0) { ok = false; break; } pos.push(x); at = x + 1; }
        if (!ok) break;
        var span = pos[pos.length - 1] - pos[0] + 1;
        if (span <= Math.max(t.length * 5, 12) && (!best || span < best.span)) best = { span: span, pos: pos };
      }
      // abbreviation-like: starts the name ("sd" → Seedance) ranks above starting a later word
      if (best) return { s: Math.max(16, (best.pos[0] === 0 ? 72 : 46) - (best.span - t.length) * 3), hit: best.pos };
    }
    if (t.length >= 4) {
      var max = t.length >= 8 ? 2 : 1;
      for (var m = 0; m < P.words.length; m++) {
        var wd = P.words[m].w; if (wd.length < 3) continue;
        var d = Math.min(dl(t, wd, max), wd.length > t.length ? dl(t, wd.slice(0, t.length), max) : max + 1);
        if (d <= max) return { s: 34 - d * 8, hit: range(P.words[m].at, Math.min(wd.length, t.length)) };
      }
    }
    return null;
  }
  function wordAt(s, i) { return i === 0 || !LETTER.test(s.charAt(i - 1)); }
  function num(v) { var m = /^(\d+(?:\.\d+)?)([km]?)$/.exec(v); if (!m) return NaN; return +m[1] * (m[2] === "k" ? 1e3 : m[2] === "m" ? 1e6 : 1); }
  function cmpNum(spec, n) {
    if (n == null || isNaN(n)) return false;
    var m = /^(>=|<=|>|<|=)?(.+)$/.exec(spec), r = /^(.+)\.\.(.+)$/.exec(spec);
    if (r) return n >= num(r[1]) && n <= num(r[2]);
    var v = num(m[2]); if (isNaN(v)) return true;
    switch (m[1]) { case ">": return n > v; case ">=": return n >= v; case "<": return n < v; case "<=": return n <= v; default: return n === v; }
  }
  var OPS = { tag: "is", is: "is", status: "is", cat: "in", in: "in", chapter: "in", stars: "stars", star: "stars",
    after: "after", since: "after", before: "before", until: "before", year: "date", date: "date", lang: "lang", language: "lang",
    license: "license", licence: "license", lic: "license", has: "has", type: "type", kind: "type", sort: "sort" };
  /* Query language: words AND, "phrase", -exclude, a|b, key:value operators (see help). */
  function parseQuery(q) {
    var Q = { groups: [], phrases: [], not: [], ops: [], sort: "", type: "", raw: q, hl: [] };
    var re = /(-?)"([^"]*)"|(\S+)/g, m;
    while ((m = re.exec(q))) {
      if (m[2] != null) { var ph = fold(m[2]).trim(); if (ph) (m[1] ? Q.not : Q.phrases).push(ph); continue; }
      var w = m[3], neg = w.charAt(0) === "-" && w.length > 1; if (neg) w = w.slice(1);
      var op = /^([a-z]+):(.+)$/i.exec(w);
      if (op && OPS[op[1].toLowerCase()]) {
        var key = OPS[op[1].toLowerCase()], val = fold(op[2]);
        if (key === "sort") Q.sort = val; else if (key === "type") Q.type = val; else Q.ops.push({ k: key, v: val, neg: neg });
        continue;
      }
      var f = fold(w).replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}+#.]+$/gu, "");
      if (!f) continue;
      if (neg) Q.not.push(f); else { Q.groups.push(f.split("|").filter(Boolean)); Q.hl.push(f); }
    }
    Q.empty = !Q.groups.length && !Q.phrases.length && !Q.ops.length && !Q.not.length;
    return Q;
  }
  function tagMatch(tags, t) {
    return tags.some(function (k) { return k.indexOf(t) === 0 || fold(A.tags[k] || "").indexOf(t) === 0; });
  }
  /* item: { P: prep(name), text: folded body, tags, stars, date, lang, license, repo, ch: folded chapter id+title } */
  function opsMatch(item, ops) {
    for (var i = 0; i < ops.length; i++) {
      var o = ops[i], v = o.v, ok;
      switch (o.k) {
        case "is": ok = tagMatch(item.tags || [], v); break;
        case "in": ok = item.ch != null && item.ch.indexOf(v) >= 0; break;
        case "stars": ok = cmpNum(v, item.stars); break;
        case "after": ok = !!item.date && item.date >= v; break;
        case "before": ok = !!item.date && item.date < v; break;
        case "date": ok = !!item.date && item.date.indexOf(v) === 0; break;
        case "lang": ok = !!item.lang && fold(item.lang).indexOf(v) === 0; break;
        case "license": ok = !!item.license && fold(item.license).indexOf(v) >= 0; break;
        case "has": ok = v === "repo" ? !!item.repo : v === "stars" ? item.stars != null : v === "date" ? !!item.date : !!item[v]; break;
        default: ok = true;
      }
      if (ok === o.neg) return false;
    }
    return true;
  }
  /* Returns { s, hit } or null. Every word group must match the name or the text. */
  function match(item, Q) {
    if (Q.ops.length && !opsMatch(item, Q.ops)) return null;
    var all = item.all || (item.all = item.P.s + " " + item.text);
    for (var n = 0; n < Q.not.length; n++) if (all.indexOf(Q.not[n]) >= 0) return null;
    var total = 1, hits = [];
    for (var p = 0; p < Q.phrases.length; p++) { if (all.indexOf(Q.phrases[p]) < 0) return null; total += 25; }
    for (var g = 0; g < Q.groups.length; g++) {
      var best = 0, bh = null, alts = Q.groups[g];
      for (var a = 0; a < alts.length; a++) {
        var t = alts[a], r = scoreName(t, item.P);
        if (r && r.s > best) { best = r.s; bh = r.hit; }
        if (best < 60) {
          if (item.repo && item.repo.indexOf(t) >= 0) best = Math.max(best, 40);
          var ti = item.text.indexOf(t);
          if (ti >= 0) best = Math.max(best, wordAt(item.text, ti) ? 14 : CJK.test(t) ? 12 : 7);
        }
      }
      if (!best) return null;
      total += best; if (bh) hits = hits.concat(bh);
    }
    if (item.P.s && Q.groups.length === 1 && Q.groups[0][0] === item.P.s) total += 80;
    return { s: total, hit: hits };
  }
  function mark(P, hits) {
    if (!hits || !hits.length) return esc(P.chars.join(""));
    var on = {}; hits.forEach(function (h) { if (P.map[h] != null) on[P.map[h]] = 1; });
    var out = "", open = false;
    P.chars.forEach(function (c, i) {
      if (on[i] && !open) { out += "<mark>"; open = true; } else if (!on[i] && open) { out += "</mark>"; open = false; }
      out += esc(c);
    });
    return out + (open ? "</mark>" : "");
  }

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
        var gh = e.gh || [];
        e.m = { P: prep(e.name), text: fold(e.plain + " " + e.sec + " " + (e.dateLabel || "")), tags: e.tags, stars: gh[0], date: e.date || "",
          lang: gh[3], license: gh[2], repo: fold(e.repo || ""), ch: fold(e.chId + " " + e.ch[3]) };
        byId[e.id] = e;
        return e;
      });
      d.byId = byId;
      d.scen = d.scenarios.map(function (sc) { return { sc: sc, m: { P: prep(sc[1]), text: fold(sc[2]), ch: fold(sc[3] || "") } }; });
      d.ev = d.events.map(function (ev) { return { ev: ev, m: { P: prep(ev[2].slice(0, 160)), text: fold(ev[2] + " " + ev[3] + " " + ev[1]), date: ev[0] || "" } }; });
      d.chs = d.chapters.map(function (c) { return { c: c, m: { P: prep(c[3]), text: fold(c[0]), ch: fold(c[0] + " " + c[3]) } }; });
      d.tbl = {}; d.rowsByEid = {};
      d.tbls = (d.tables || []).map(function (tb) {
        d.tbl[tb[0]] = tb;
        tb[4].forEach(function (row, r) { if (row[0]) (d.rowsByEid[row[0]] = d.rowsByEid[row[0]] || []).push([tb[0], r]); });
        return { tb: tb, m: { P: prep(tb[1]), text: fold(tb[3].join(" ") + " " + tb[4].map(function (row) { return stripTags(row[1][0] || ""); }).join(" ")) } };
      });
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
      '<button class="btn ghost" type="button" data-copy-md>' + esc(T.copy_md) + "</button>" +
      '<button class="btn ghost" type="button" data-cmp-add="e:' + esc(e.id) + '" aria-pressed="' + inTray("e:" + e.id) + '">' + esc(inTray("e:" + e.id) ? T.in_compare : T.add_compare) + "</button></div>" +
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
    else if (b.hasAttribute("data-cmp-add")) {
      trayOrigin = lastFocus;
      toggleTray({ k: "e:" + current.id, eid: current.id });
    }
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
  var pTabs = $("[data-pal-tabs]"), pHelpBtn = $("[data-pal-help]"), pHelp = $("[data-pal-help-body]");
  var results = [], all = [], sel = 0, composing = false, shown = 0, tab = "", lastQ = null;
  var KINDS = [["", "kind_all"], ["entry", "kind_entry"], ["scenario", "kind_scenario"], ["table", "kind_table"], ["event", "kind_event"], ["chapter", "kind_chapter"]];
  function openPalette(q) {
    if (!pal) return;
    if (!pal.open) pal.showModal();
    if (q != null) pIn.value = q;
    pIn.focus(); pIn.select && q == null && pIn.select();
    loadData().then(function () { search(); }, function () {});
  }
  function closePalette() { if (pal && pal.open) pal.close(); }
  function setHelp(open) { if (!pHelp) return; pHelp.hidden = !open; pHelpBtn.setAttribute("aria-expanded", open ? "true" : "false"); }
  if (pal) {
    pal.addEventListener("click", function (ev) { if (ev.target === pal || ev.target.closest("[data-pal-close]")) closePalette(); });
    pIn.addEventListener("compositionstart", function () { composing = true; });
    pIn.addEventListener("compositionend", function () { composing = false; search(); });
    pIn.addEventListener("input", function () { if (!composing) search(); });
    pIn.addEventListener("keydown", function (ev) {
      if (ev.isComposing || composing) return;
      if (ev.key === "ArrowDown") { move(1); ev.preventDefault(); }
      else if (ev.key === "ArrowUp") { move(-1); ev.preventDefault(); }
      else if (ev.key === "Enter") { choose(results[sel]); ev.preventDefault(); }
      else if (ev.key === "?" && !pIn.value) { setHelp(pHelp.hidden); ev.preventDefault(); }
    });
    pList.addEventListener("click", function (ev) {
      var li = ev.target.closest("li[data-i]"); if (li) choose(results[+li.dataset.i]);
    });
    pList.addEventListener("scroll", function () {
      if (pList.scrollTop + pList.clientHeight > pList.scrollHeight - 80 && shown < results.length) renderResults(shown + 20);
    });
    if (pTabs) pTabs.addEventListener("click", function (ev) {
      var b = ev.target.closest("[data-k]"); if (!b) return;
      tab = b.dataset.k; render(); pIn.focus();
    });
    if (pHelpBtn) pHelpBtn.addEventListener("click", function () { setHelp(pHelp.hidden); });
    if (pHelp) pHelp.addEventListener("click", function (ev) {
      var c = ev.target.closest("button"); if (!c) return;
      pIn.value = c.textContent.split(/\s{2,}| · /)[0]; setHelp(false); search(); pIn.focus();
    });
  }
  function search() {
    if (!DATA) return;
    var q = pIn.value.trim(), Q = parseQuery(q), out = [];
    if (q !== lastQ) { tab = Q.type ? (Q.type.indexOf("sc") === 0 || Q.type === "q" ? "scenario" : Q.type.indexOf("ta") === 0 ? "table" : Q.type.indexOf("ev") === 0 ? "event" : Q.type.indexOf("ch") === 0 ? "chapter" : "entry") : ""; lastQ = q; }
    if (Q.empty) {
      out = DATA.chs.filter(function (x) { return x.c[1]; }).map(function (x) { return { k: "chapter", c: x.c, s: 0 }; });
    } else {
      DATA.list.forEach(function (e) {
        var r = match(e.m, Q); if (!r) return;
        var s = r.s;
        if (e.date) s += Math.max(0, (+e.date.slice(0, 4) - 2024)) + (+e.date.slice(5, 7) || 0) / 12;
        if (e.tags.indexOf("archived") >= 0) s -= 10;
        out.push({ k: "entry", e: e, s: s, hit: r.hit });
      });
      // operators exclude kinds that lack the field (a scenario has no stars, an event no chapter)
      DATA.chs.forEach(function (x) { var r = x.c[3] && match(x.m, Q); if (r) out.push({ k: "chapter", c: x.c, s: r.s + 30, hit: r.hit }); });
      DATA.scen.forEach(function (x) { var r = match(x.m, Q); if (r) out.push({ k: "scenario", sc: x.sc, s: r.s * 0.9, hit: r.hit, P: x.m.P }); });
      DATA.tbls.forEach(function (x) { var r = match(x.m, Q); if (r) out.push({ k: "table", tb: x.tb, s: r.s * 0.8, hit: r.hit, P: x.m.P }); });
      DATA.ev.forEach(function (x) { var r = match(x.m, Q); if (r) out.push({ k: "event", ev: x.ev, s: Math.min(r.s, 30) * 0.5, hit: r.hit, P: x.m.P }); });
      var key = Q.sort;
      out.sort(function (a, b) {
        if (key && a.k === "entry" && b.k === "entry") {
          if (key.indexOf("star") === 0) return ((b.e.gh || [])[0] || 0) - ((a.e.gh || [])[0] || 0);
          if (key === "new" || key.indexOf("date") === 0 || key === "recent") return (b.e.date || "").localeCompare(a.e.date || "");
          if (key === "name" || key === "az") return a.e.name.localeCompare(b.e.name);
        }
        if (key && (a.k === "entry") !== (b.k === "entry")) return a.k === "entry" ? -1 : 1;
        return b.s - a.s;
      });
    }
    all = out; sel = 0;
    render();
    pList.scrollTop = 0;
  }
  function render() {
    var q = pIn.value.trim();
    results = tab ? all.filter(function (r) { return r.k === tab; }) : all;
    sel = Math.min(sel, Math.max(0, results.length - 1));
    if (pTabs) {
      var counts = {}; all.forEach(function (r) { counts[r.k] = (counts[r.k] || 0) + 1; });
      pTabs.innerHTML = q ? KINDS.filter(function (k) { return !k[0] || counts[k[0]]; }).map(function (k) {
        var n = k[0] ? counts[k[0]] : all.length;
        return '<button type="button" role="tab" data-k="' + k[0] + '" aria-selected="' + (tab === k[0]) + '">' + esc(T[k[1]]) + " <span>" + n + "</span></button>";
      }).join("") : "";
    }
    pMeta.textContent = q ? (all.length ? fmt(T.results, { n: results.length }) : fmt(T.no_results, { q: q })) : T.search_tips;
    renderResults(20);
  }
  function renderResults(n) {
    shown = Math.min(n, results.length);
    if (!results.length) {
      pList.innerHTML = pIn.value.trim() ? '<li class="pal-empty" role="presentation">' + esc(fmt(T.no_results, { q: pIn.value.trim() })) + "</li>" : "";
      pIn.removeAttribute("aria-activedescendant"); pIn.setAttribute("aria-expanded", "false"); return;
    }
    pIn.setAttribute("aria-expanded", "true");
    pList.innerHTML = results.slice(0, shown).map(function (r, i) {
      var kind, title, sub;
      if (r.k === "entry") {
        var e = r.e, gh = e.gh || [];
        kind = T.kind_entry; title = mark(e.m.P, r.hit) + e.tags.slice(0, 2).map(function (k) { return '<span class="stamp s-' + k + '">' + esc(A.tags[k] || k) + "</span>"; }).join("");
        sub = esc(e.ch[3] + (e.dateLabel ? " · " + e.dateLabel : "") + (gh[0] != null ? " · ★ " + stars(gh[0]) : "") + " — " + e.plain.slice(0, 140));
      } else if (r.k === "chapter") {
        kind = T.kind_chapter; title = esc(r.c[2] + " ") + (r.hit ? mark(prep(r.c[3]), r.hit) : esc(r.c[3])); sub = r.c[1] ? esc(fmt(A.chapterFmt, { n: ("0" + r.c[1]).slice(-2) })) : "";
      } else if (r.k === "scenario") {
        kind = T.kind_scenario; title = mark(r.P, r.hit); sub = esc(r.sc[2].slice(0, 150));
      } else if (r.k === "table") {
        kind = T.kind_table; title = esc(r.tb[2] ? r.tb[2] + " " : "") + mark(r.P, r.hit); sub = esc(r.tb[3].slice(1, 7).join(" · ") + " — " + r.tb[4].length + " ×");
      } else {
        kind = T.kind_event; title = mark(r.P, r.hit); sub = esc(r.ev[1] + " · " + r.ev[3]);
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
    else if (r.k === "table") { closePalette(); goTo(BASE + LANG + "/compare/#" + r.tb[0].replace(/-\d+$/, "")); }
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
    var tag = (ev.target.tagName || "").toLowerCase(), typing = tag === "input" || tag === "textarea" || tag === "select" || ev.target.isContentEditable;
    if ((ev.key === "k" || ev.key === "K") && (ev.metaKey || ev.ctrlKey)) { ev.preventDefault(); pal && pal.open ? closePalette() : openPalette(); }
    else if (ev.key === "/" && !typing && !(drawer && drawer.open) && !(cmpSheet && cmpSheet.open)) { ev.preventDefault(); openPalette(); }
  });

  /* ---------------- on-page filters (same engine as the palette) ----------------
     <input data-find=".item" data-find-group=".group" [data-find-rows="tr"] [data-find-open]>
     Hidden-by-filter uses classes, so a text filter and chip filters combine. */
  function itemOf(el) {
    if (el._m) return el._m;
    var t = el.querySelector(".e-name, summary .q-t, h2, .ev, th[scope=row]");
    var name = t ? t.textContent : "", id = el.dataset.id, e = id && DATA && DATA.byId[id], gh = e && e.gh || [], tm = el.querySelector("time");
    var m = { P: prep(name.trim()), text: fold(el.textContent), tags: (el.dataset.tags || el.dataset.cat || "").split(" ").filter(Boolean),
      stars: el.dataset.stars ? +el.dataset.stars || null : null, date: el.dataset.date || (tm && tm.getAttribute("datetime")) || "",
      lang: gh[3], license: gh[2], repo: e ? fold(e.repo || "") : "" };
    if (e || !id) el._m = m;
    return m;
  }
  function refreshGroups(input) {
    var gsel = input.dataset.findGroup; if (!gsel) return;
    var isel = input.dataset.find;
    $$(gsel).forEach(function (g) {
      var items = $$(isel, g);
      if (items.length) g.classList.toggle("f-empty", !items.some(function (el) { return !el.classList.contains("f-find") && !el.classList.contains("f-chip"); }));
    });
  }
  function applyFind(input) {
    var q = input.value.trim(), Q = parseQuery(q), n = 0, open = input.hasAttribute("data-find-open"), rows = input.dataset.findRows;
    $$(input.dataset.find).forEach(function (el) {
      var hit = Q.empty || !!match(itemOf(el), Q);
      el.classList.toggle("f-find", !hit);
      if (hit && !el.classList.contains("f-chip")) n++;
      if (open && el.tagName === "DETAILS") { if (q && hit) { el.dataset.wasOpen = el.dataset.wasOpen || String(el.open); el.open = true; } else if (!q && el.dataset.wasOpen) { el.open = el.dataset.wasOpen === "true"; delete el.dataset.wasOpen; } }
      if (rows) $$(rows, el).forEach(function (r) { r.classList.toggle("f-hit", !Q.empty && hit && !!match(itemOf(r), Q)); });
    });
    refreshGroups(input);
    var c = input.parentNode.querySelector("[data-find-count]");
    if (c) c.textContent = q ? fmt(T.n_shown, { n: n }) : "";
    var u = new URL(location.href);
    if (q) u.searchParams.set("f", q); else u.searchParams.delete("f");
    history.replaceState(history.state, "", u.pathname + u.search + u.hash);
  }
  $$("input[data-find]").forEach(function (input) {
    var composingF = false, timer = null;
    var run = function () {
      clearTimeout(timer);
      timer = setTimeout(function () {
        // operators such as lang:/license: need the catalogue data
        if (/\b(lang|language|license|licence|lic|has):/i.test(input.value) && !DATA) loadData().then(function () { $$(input.dataset.find).forEach(function (el) { el._m = null; }); applyFind(input); }, function () {});
        applyFind(input);
      }, 90);
    };
    input.addEventListener("compositionstart", function () { composingF = true; });
    input.addEventListener("compositionend", function () { composingF = false; run(); });
    input.addEventListener("input", function () { if (!composingF) run(); });
    input.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && input.value) { input.value = ""; applyFind(input); ev.stopPropagation(); } });
    var f0 = new URLSearchParams(location.search).get("f");
    if (f0) { input.value = f0; applyFind(input); }
  });

  /* ---------------- chapter pages: status chips, sort, view, sub-nav ---------------- */
  var parts = $("[data-parts]");
  if (parts && body.dataset.page === "chapter") {
    var chips = $$("[data-filter]");
    var findIn = $("input[data-find]");
    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        var f = c.dataset.filter;
        chips.forEach(function (x) { x.setAttribute("aria-pressed", x === c ? "true" : "false"); });
        $$(".entry", parts).forEach(function (el) { el.classList.toggle("f-chip", !!f && (" " + el.dataset.tags + " ").indexOf(" " + f + " ") < 0); });
        $$(".ledger > li:not(.entry)", parts).forEach(function (el) { el.classList.toggle("f-chip", !!f); });
        if (findIn) applyFind(findIn); else $$(".part", parts).forEach(function (p) { p.classList.toggle("f-empty", !!f && !$(".entry:not(.f-chip)", p)); });
      });
    });
    var sortSel = $("[data-sort-entries]");
    $$(".ledger", parts).forEach(function (ol) { $$(":scope > li", ol).forEach(function (li, i) { li.dataset.ord = i; }); });
    if (sortSel) sortSel.addEventListener("change", function () {
      var k = sortSel.value;
      $$(".ledger", parts).forEach(function (ol) {
        var lis = $$(":scope > li", ol);
        lis.sort(function (a, b) {
          var ea = a.classList.contains("entry"), eb = b.classList.contains("entry");
          if (!k || ea !== eb) return k && ea !== eb ? (ea ? 1 : -1) : a.dataset.ord - b.dataset.ord;
          if (k === "stars") return (+b.dataset.stars || 0) - (+a.dataset.stars || 0) || a.dataset.ord - b.dataset.ord;
          if (k === "new") return (b.dataset.date || "").localeCompare(a.dataset.date || "") || a.dataset.ord - b.dataset.ord;
          var na = $(".e-name", a), nb = $(".e-name", b);
          return (na ? na.textContent : "").localeCompare(nb ? nb.textContent : "", LANG);
        });
        lis.forEach(function (li) { ol.appendChild(li); });
      });
      store.set("almanac-sort", k);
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

  /* ---------------- decision desk / deep links ---------------- */
  function onHash() {
    var id = decodeURIComponent(location.hash.slice(1)); if (!id) return;
    var el = document.getElementById(id);
    if (!el) return;
    if (el.classList.contains("f-find") || el.closest(".f-empty")) { var fi = $("input[data-find]"); if (fi) { fi.value = ""; applyFind(fi); } }
    if (el.tagName === "DETAILS") { el.open = true; el.classList.add("flash"); setTimeout(function () { el.classList.remove("flash"); }, 2000); }
    el.scrollIntoView({ block: "start", behavior: reduce ? "auto" : "smooth" });
  }
  window.addEventListener("hashchange", onHash);

  /* ---------------- chronicle ---------------- */
  var tlChips = $$("[data-tl-filter]");
  tlChips.forEach(function (c) {
    c.addEventListener("click", function () {
      var f = c.dataset.tlFilter, fi = $("input[data-find]");
      tlChips.forEach(function (x) { x.setAttribute("aria-pressed", x === c ? "true" : "false"); });
      $$(".chron li").forEach(function (li) { li.classList.toggle("f-chip", !!f && (" " + li.dataset.cat + " ").indexOf(" " + f + " ") < 0); });
      if (fi) applyFind(fi);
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

  /* ---------------- compare tables: sorting ---------------- */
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

  /* ---------------- compare tray (up to five, any page) ----------------
     An item is a catalogue entry ("e:<id>") or a table row without an entry ("t:<table>:<row>").
     The sheet shows the overview, GitHub data and every comparison table the items appear in. */
  var MAXC = 5, bar = $("[data-cmp-bar]"), cmpSheet = $("[data-cmp-sheet]"), tray = [], trayOrigin = null;
  try { tray = JSON.parse(store.get("almanac-cmp") || "[]").filter(function (x) { return x && x.k; }).slice(0, MAXC); } catch (_) { tray = []; }
  function inTray(k) { return tray.some(function (x) { return x.k === k; }); }
  function saveTray() { store.set("almanac-cmp", JSON.stringify(tray)); syncTray(); }
  function restoreTrayFocus() {
    var target = $("[data-cmp-rm]", bar);
    if (!target && trayOrigin && trayOrigin !== body && trayOrigin.getClientRects().length) target = trayOrigin;
    (target || $(".mast [data-search]")).focus();
  }
  function toggleTray(item, force) {
    var has = inTray(item.k);
    if (has && force !== true) tray = tray.filter(function (x) { return x.k !== item.k; });
    else if (!has && force !== false) {
      if (tray.length >= MAXC) { toast(esc(T.compare_full), 2600); syncTray(); return false; }
      tray.push(item);
    }
    saveTray();
    return true;
  }
  function rowItem(tr) {
    var tbl = tr.closest("table"), eid = tr.dataset.eid;
    return eid ? { k: "e:" + eid, eid: eid, t: tbl.dataset.cmp, r: +tr.dataset.row } : { k: "t:" + tbl.dataset.cmp + ":" + tr.dataset.row, t: tbl.dataset.cmp, r: +tr.dataset.row };
  }
  function itemName(x, d) {
    if (x.eid && d && d.byId[x.eid]) return d.byId[x.eid].name;
    var tb = d && x.t && d.tbl[x.t], row = tb && tb[4][x.r];
    if (row) return stripTags(row[1][0]);
    return x.name || "…";
  }
  function syncTray() {
    $$("table.cmp tbody tr").forEach(function (tr) {
      var c = $("input", tr); if (!c) return;
      var on = inTray(rowItem(tr).k); c.checked = on; tr.classList.toggle("picked", on);
    });
    $$("[data-cmp-add]").forEach(function (b) {
      var on = inTray(b.dataset.cmpAdd); b.setAttribute("aria-pressed", on ? "true" : "false"); b.textContent = on ? T.in_compare : T.add_compare;
    });
    if (!bar) return;
    bar.hidden = !tray.length; body.classList.toggle("has-tray", !!tray.length);
    $("[data-cmp-count]", bar).textContent = tray.length >= 2 ? fmt(T.compare_n, { n: tray.length }) : T.compare_need;
    $("[data-cmp-go]", bar).disabled = tray.length < 2;
    var paint = function (d) {
      $("[data-cmp-tray]", bar).innerHTML = tray.map(function (x) {
        return '<li><span>' + esc(itemName(x, d)) + '</span><button type="button" data-cmp-rm="' + esc(x.k) + '" aria-label="' + esc(T.cmp_remove + ": " + itemName(x, d)) + '">×</button></li>';
      }).join("");
    };
    paint(DATA);
    if (tray.length && !DATA) loadData().then(paint, function () {});
  }
  function resolve(x, d) {
    var e = x.eid ? d.byId[x.eid] : null, rows = {};
    if (x.t && d.tbl[x.t]) rows[x.t] = x.r;
    if (e) (d.rowsByEid[e.id] || []).forEach(function (p) { if (!(p[0] in rows)) rows[p[0]] = p[1]; });
    return { x: x, e: e, rows: rows, name: itemName(x, d) };
  }
  function sheetHtml(d, highlight, onlyDiff) {
    var it = tray.map(function (x) { return resolve(x, d); }), n = it.length, groups = [];
    var row = function (label, vals) {
      var txt = vals.map(function (v) { return v == null || v === "" ? "" : norm(stripTags(String(v))).replace(/\s+/g, " ").trim(); });
      var filled = txt.filter(Boolean);
      if (!filled.length) return null;   // nothing known for any item: leave the row out
      // a difference means two known values disagree; "unknown" alone is not a difference
      var diff = filled.some(function (v) { return v !== filled[0]; });
      return { diff: diff, html: '<tr' + (diff ? ' class="diff"' : "") + '><th scope="row">' + label + "</th>" +
        vals.map(function (v) { return "<td>" + (v == null || v === "" ? '<span class="nil">—</span>' : v) + "</td>"; }).join("") + "</tr>" };
    };
    var group = function (title, rows) {
      rows = rows.filter(Boolean); if (!rows.length) return;
      var any = rows.some(function (r) { return r.diff; });
      groups.push('<tr class="grp' + (any ? " has-diff" : "") + '"><th colspan="' + (n + 1) + '" scope="rowgroup">' + title + "</th></tr>" + rows.map(function (r) { return r.html; }).join(""));
    };
    var ents = it.map(function (i) { return i.e; });
    if (ents.some(Boolean)) group(esc(T.cmp_overview), [
      row(esc(T.cmp_category), ents.map(function (e) { return e ? esc(e.ch[2] + " " + e.ch[3]) + (e.sec ? '<span class="sub"> / ' + esc(e.sec) + "</span>" : "") : ""; })),
      row(esc(T.cmp_status), ents.map(function (e) { return e ? e.tags.map(function (k) { return '<span class="stamp s-' + k + '">' + esc(A.tags[k] || k) + "</span>"; }).join("") : ""; })),
      row(esc(T.cmp_date), ents.map(function (e) { return e ? esc(e.dateLabel || "") : ""; })),
      row(esc(T.cmp_summary), ents.map(function (e) { return e ? '<div class="clip">' + e.html + "</div>" : ""; }))
    ]);
    var gh = ents.map(function (e) { return e && e.gh ? e.gh : null; });
    if (gh.some(Boolean)) group("GitHub", [
      row("★ " + esc(T.stars), gh.map(function (g) { return g && g[0] != null ? '<span class="num">' + stars(g[0]) + "</span>" : ""; })),
      row(esc(T.last_push), gh.map(function (g) { return g ? esc(g[1] || "") : ""; })),
      row(esc(T.license), gh.map(function (g) { return g ? esc(g[2] || "") : ""; })),
      row(esc(T.language), gh.map(function (g) { return g ? esc(g[3] || "") : ""; })),
      row(esc(T.cmp_archived), gh.map(function (g) { return g ? (g[4] ? esc(T.yes) : esc(T.no)) : ""; }))
    ]);
    var origin = tray.map(function (x) { return x.t; }).filter(Boolean);
    var tids = [];
    it.forEach(function (i) { Object.keys(i.rows).forEach(function (t) { if (tids.indexOf(t) < 0) tids.push(t); }); });
    tids = tids.map(function (t) { return [t, it.filter(function (i) { return t in i.rows; }).length]; })
      .filter(function (p) { return p[1] >= 2 || origin.indexOf(p[0]) >= 0; })
      .sort(function (a, b) { return (origin.indexOf(b[0]) >= 0) - (origin.indexOf(a[0]) >= 0) || b[1] - a[1]; });
    tids.forEach(function (p) {
      var tb = d.tbl[p[0]]; if (!tb) return;
      group('<a href="' + BASE + LANG + "/compare/#" + esc(tb[0].replace(/-\d+$/, "")) + '">' + esc((tb[2] ? tb[2] + " " : "") + tb[1]) + "</a>",
        tb[3].slice(1).map(function (h, c) {
          return row(esc(h), it.map(function (i) { var r = i.rows[p[0]]; return r == null ? "" : (tb[4][r][1][c + 1] || ""); }));
        }));
    });
    var heads = it.map(function (i) {
      var sub = i.e ? esc(i.e.ch[3]) : (d.tbl[i.x.t] ? esc(d.tbl[i.x.t][1]) : "");
      return '<th scope="col"><div class="cx-name">' + (i.e ? '<a href="' + esc(i.e.url) + '" target="_blank" rel="noopener">' + esc(i.name) + "</a>" : esc(i.name)) + "</div>" +
        '<div class="cx-sub">' + sub + '</div><div class="cx-act">' +
        (i.e ? '<button type="button" class="mini" data-open="' + esc(i.e.id) + '">' + esc(T.cmp_open) + "</button>" : "") +
        '<button type="button" class="mini" data-cmp-rm="' + esc(i.x.k) + '" aria-label="' + esc(T.cmp_remove + ": " + i.name) + '">' + esc(T.cmp_remove) + "</button></div></th>";
    }).join("");
    return '<div class="sheet-head"><h2 id="cmp-title">' + esc(T.compare_title) + " · " + n + "/" + MAXC + "</h2>" +
      '<div class="sheet-tools"><label class="tgl"><input type="checkbox" data-cmp-hl' + (highlight ? " checked" : "") + '> ' + esc(T.cmp_highlight) + "</label>" +
      '<label class="tgl"><input type="checkbox" data-cmp-only' + (onlyDiff ? " checked" : "") + '> ' + esc(T.cmp_only_diff) + "</label>" +
      '<button type="button" class="btn ghost" data-cmp-link>' + esc(T.copy_link) + "</button>" +
      '<button class="icon-btn" type="button" data-sheet-close aria-label="' + esc(T.close) + '"><svg viewBox="0 0 20 20"><path d="M5 5l10 10M15 5 5 15"/></svg></button></div></div>' +
      (n < 2 ? '<p class="fine cx-need">' + esc(T.compare_need) + "</p>" : "") +
      '<div class="cx-wrap"><table class="cx' + (highlight ? " hl" : "") + (onlyDiff ? " only-diff" : "") + '" style="--n:' + n + '"><thead><tr><td class="corner"></td>' + heads + "</tr></thead><tbody>" + groups.join("") + "</tbody></table></div>";
  }
  function openSheet(focusColumn) {
    if (!cmpSheet || !tray.length) return;
    loadData().then(function (d) {
      var highlight = !cmpSheet.open || $("[data-cmp-hl]", cmpSheet).checked;
      var onlyDiff = cmpSheet.open && $("[data-cmp-only]", cmpSheet).checked;
      $("[data-cmp-body]", cmpSheet).innerHTML = sheetHtml(d, highlight, onlyDiff);
      if (!cmpSheet.open) cmpSheet.showModal();
      else if (focusColumn != null) {
        var buttons = $$("[data-cmp-rm]", cmpSheet);
        buttons[Math.min(focusColumn, buttons.length - 1)].focus();
      }
    }, function () {});
  }
  if (bar) {
    if ("ResizeObserver" in window) new ResizeObserver(function () {
      document.documentElement.style.setProperty("--tray-h", bar.offsetHeight + "px");
    }).observe(bar);
    bar.addEventListener("click", function (ev) {
      var rm = ev.target.closest("[data-cmp-rm]");
      if (rm) {
        var index = $$("[data-cmp-rm]", bar).indexOf(rm);
        toggleTray({ k: rm.dataset.cmpRm }, false);
        var remaining = $$("[data-cmp-rm]", bar);
        if (remaining.length) remaining[Math.min(index, remaining.length - 1)].focus();
        else restoreTrayFocus();
      } else if (ev.target.closest("[data-cmp-go]")) openSheet();
      else if (ev.target.closest("[data-cmp-clear]")) { tray = []; saveTray(); restoreTrayFocus(); }
    });
  }
  if (cmpSheet) {
    cmpSheet.addEventListener("close", function () {
      if (document.activeElement === body || cmpSheet.contains(document.activeElement)) restoreTrayFocus();
    });
    cmpSheet.addEventListener("click", function (ev) {
      if (ev.target === cmpSheet || ev.target.closest("[data-sheet-close]")) { cmpSheet.close(); return; }
      var rm = ev.target.closest("[data-cmp-rm]");
      if (rm) {
        var column = $$("[data-cmp-rm]", cmpSheet).indexOf(rm);
        toggleTray({ k: rm.dataset.cmpRm }, false);
        if (tray.length) openSheet(column); else cmpSheet.close();
        return;
      }
      if (ev.target.closest("[data-cmp-link]")) copy(location.origin + BASE + LANG + "/compare/?cmp=" + encodeURIComponent(tray.map(function (x) { return x.k; }).join(",")));
    });
    cmpSheet.addEventListener("change", function (ev) {
      var tb = $("table.cx", cmpSheet); if (!tb) return;
      if (ev.target.matches("[data-cmp-hl]")) tb.classList.toggle("hl", ev.target.checked);
      if (ev.target.matches("[data-cmp-only]")) tb.classList.toggle("only-diff", ev.target.checked);
    });
  }
  document.addEventListener("change", function (ev) {
    if (!ev.target.matches("table.cmp input[type=checkbox]")) return;
    trayOrigin = ev.target;
    var tr = ev.target.closest("tr"), item = rowItem(tr);
    if (!toggleTray(item, ev.target.checked)) ev.target.checked = false;
  });
  (function fromUrl() {
    var qs = new URLSearchParams(location.search), keys = [];
    if (qs.get("cmp")) keys = qs.get("cmp").split(",");
    else if (qs.get("t") && qs.get("r")) keys = qs.get("r").split(",").map(function (r) { return "t:" + qs.get("t") + ":" + r.replace(/\D/g, ""); });
    if (!keys.length) { syncTray(); return; }
    tray = keys.slice(0, MAXC).map(function (k) {
      var m = /^e:(.+)$/.exec(k), t = /^t:(.+):(\d+)$/.exec(k);
      if (m) return { k: k, eid: m[1] };
      if (!t) return null;
      var tr = $('table.cmp[data-cmp="' + t[1].replace(/"/g, "") + '"] tr[data-row="' + t[2] + '"]');
      return tr ? rowItem(tr) : { k: k, t: t[1], r: +t[2] };
    }).filter(Boolean);
    saveTray();
    var u = new URL(location.href); u.searchParams.delete("cmp"); u.searchParams.delete("t"); u.searchParams.delete("r");
    history.replaceState(history.state, "", u.pathname + u.search + u.hash);
    if (tray.length >= 2) openSheet();
  })();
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
