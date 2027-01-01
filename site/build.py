#!/usr/bin/env python3
"""Build the Agent Almanac GitHub Pages site from the repository's READMEs.

    python site/build.py                       # -> _site/, base path /awesome-ai-agents/
    python site/build.py --base / --out _preview   # local preview at http://localhost:8000/

Standard library only. When GITHUB_TOKEN is set, GitHub repository metadata
(stars, last push, licence, archived) is fetched in batched GraphQL queries.
The build fails if the languages drift apart structurally.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import math
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from parse import (  # noqa: E402
    REPO, REPO_URL, ROOT, TAGS, Block, Catalogue, Chapter, Linker, Release, build_catalogue,
    inline, norm_url, parse_changelog, parse_en_date, plain, slugify,
)

SITE_DIR = ROOT / "site"
LANGS = ["en", "zh", "ja"]
HTML_LANG = {"en": "en", "zh": "zh-CN", "ja": "ja"}
OG_LOCALE = {"en": "en_US", "zh": "zh_CN", "ja": "ja_JP"}
CHAPTER_FMT = {"en": "Chapter {n}", "zh": "第 {n} 章", "ja": "第 {n} 章"}
SERIF_CJK = {"zh": "Noto+Serif+SC:wght@600;700", "ja": "Noto+Serif+JP:wght@600;700"}
ASK = ["open-source self-hosted coding agent", "voice / conversational agent",
       "build a RAG application", "multi-agent orchestration"]
CHANGELOG_FILES = {"en": "CHANGELOG.md", "zh": "CHANGELOG.zh-CN.md", "ja": "CHANGELOG.ja.md"}
e = html.escape


def align_releases(en: list[Release], tr: list[Release]) -> list[tuple[Release, bool]]:
    """Pair each English release with its translation (same date, same order within that date).

    The English anchor is kept so links are identical in every language; a release
    without a translation falls back to the English original."""
    pool: dict[str, list[Release]] = {}
    for r in tr:
        pool.setdefault(r.date, []).append(r)
    seen: dict[str, int] = {}
    out = []
    for r in en:
        k = seen.get(r.date, 0)
        seen[r.date] = k + 1
        cands = pool.get(r.date, [])
        if k < len(cands) and cands[k].blocks:
            t = cands[k]
            out.append((Release(r.date, t.title or r.title, r.anchor, t.blocks, t.added), True))
        else:
            out.append((r, False))
    return out


def load_i18n() -> dict[str, dict]:
    return {l: json.loads((SITE_DIR / "i18n" / f"{l}.json").read_text(encoding="utf-8")) for l in LANGS}


def git(*args: str) -> str:
    try:
        return subprocess.check_output(["git", *args], cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return ""


def fmt_stars(n: int | None) -> str:
    if n is None:
        return ""
    if n >= 1000:
        return f"{n / 1000:.1f}k".replace(".0k", "k")
    return str(n)


# --------------------------------------------------------------------------- #
# GitHub metadata (build time, batched, optional)
# --------------------------------------------------------------------------- #
def fetch_github_meta(repos: list[str], token: str) -> dict[str, dict]:
    meta: dict[str, dict] = {}
    repos = sorted(set(repos))
    for start in range(0, len(repos), 60):
        chunk = repos[start:start + 60]
        fields = []
        for i, r in enumerate(chunk):
            owner, name = r.split("/", 1)
            fields.append(f'r{i}: repository(owner: {json.dumps(owner)}, name: {json.dumps(name)}) '
                          '{ nameWithOwner stargazerCount pushedAt isArchived '
                          'licenseInfo { spdxId } primaryLanguage { name } }')
        query = "query {" + "\n".join(fields) + "}"
        req = urllib.request.Request(
            "https://api.github.com/graphql", data=json.dumps({"query": query}).encode(),
            headers={"Authorization": f"bearer {token}", "User-Agent": "agent-almanac-build"})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.load(resp).get("data") or {}
        except Exception as exc:  # metadata is decoration; never fail the build on it
            print(f"  ! GitHub metadata batch failed: {exc}", file=sys.stderr)
            continue
        for i, r in enumerate(chunk):
            node = data.get(f"r{i}")
            if not node:
                continue
            lic = (node.get("licenseInfo") or {}).get("spdxId")
            meta[r.lower()] = {
                "stars": node["stargazerCount"], "pushed": (node.get("pushedAt") or "")[:10],
                "archived": node["isArchived"], "license": None if lic in (None, "NOASSERTION") else lic,
                "language": (node.get("primaryLanguage") or {}).get("name"),
            }
    return meta


# --------------------------------------------------------------------------- #
# Builder
# --------------------------------------------------------------------------- #
class Site:
    def __init__(self, out: Path, base: str, site_url: str, meta: dict[str, dict]):
        self.out, self.base, self.site_url = out, base, site_url.rstrip("/")
        self.meta = meta
        self.t = load_i18n()
        self.cat: Catalogue = build_catalogue()
        if self.cat.problems:
            raise SystemExit("Translation drift detected:\n  " + "\n  ".join(self.cat.problems))
        self.releases = parse_changelog()
        self.rel: dict[str, list[tuple[Release, bool]]] = {"en": [(r, True) for r in self.releases]}
        for lang in ("zh", "ja"):
            path = ROOT / CHANGELOG_FILES[lang]
            self.rel[lang] = align_releases(self.releases, parse_changelog(path) if path.exists() else [])
        self.sha = os.environ.get("GITHUB_SHA") or git("rev-parse", "HEAD") or "local"
        self.sha7 = self.sha[:7]
        self.built = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
        self.revised = self.releases[0].date if self.releases else self.built[:10]
        self.chapters: dict[str, list[Chapter]] = self.cat.langs
        self.ch_ids = self.cat.chapters
        self.linkers: dict[str, Linker] = {}
        self.scen: dict[str, list[dict]] = {}
        self.events: dict[str, list[dict]] = {}
        self.refs: dict[str, dict[str, list[str]]] = {}
        self.names: dict[str, dict[str, str]] = {}
        self.url_ids: dict[str, dict[str, str]] = {}
        self.tables: dict[str, list] = {}
        self._name_keys: dict[str, list[str]] = {}
        self.pages: list[tuple[str, str]] = []   # (lang, route) for the sitemap
        for lang in LANGS:
            self._prepare(lang)

    # ---------------------------------------------------------------- routes
    def url(self, lang: str, route: str = "") -> str:
        return f"{self.base}{lang}/{route}"

    def abs(self, path: str) -> str:
        return self.site_url + path

    def chapter(self, lang: str, kind: str) -> Chapter | None:
        return next((c for c in self.chapters[lang] if c.kind == kind), None)

    def entries_in(self, lang: str, chapter_id: str):
        return [x for x in self.cat.entries[lang] if x.chapter == chapter_id]

    def _prepare(self, lang: str) -> None:
        link = Linker()
        link.base = self.base
        route_of = {"chapter": None, "start": "decide/", "scenarios": "decide/", "recipes": "decide/",
                    "antipicks": "decide/", "compare": "compare/", "timeline": "timeline/",
                    "notable": "timeline/", "contributing": "about/", "license": "about/",
                    "nav": "", "toc": ""}
        for ch in self.chapters[lang]:
            route = f"c/{ch.id}/" if ch.kind == "chapter" else route_of.get(ch.kind, "")
            link.anchors[ch.anchor] = self.url(lang, route) + ("" if ch.kind == "chapter" else f"#{ch.kind}")
            for p in ch.parts:
                link.anchors[p.anchor] = self.url(lang, route) + f"#{p.id}"
        for l, fn in (("en", "README.md"), ("zh", "README.zh-CN.md"), ("ja", "README.ja.md")):
            link.anchors[f"__file__{fn}"] = self.url(l)
        self.linkers[lang] = link

        # names -> entry ids, for cross references inside scenarios and recipes
        names: dict[str, str] = {}
        for src in (self.cat.entries["en"], self.cat.entries[lang]):
            for x in src:
                if x.chapter.startswith("notable"):
                    continue
                label = plain(x.label)
                variants = {label, re.sub(r"\s*\(.*?\)\s*", "", label)}
                variants |= {v.strip() for v in re.split(r"\s+/\s+", label)}
                for v in variants:
                    k = v.lower().strip()
                    if len(k) >= 2 and k not in names:
                        names[k] = x.id
        self.names[lang] = names
        self.url_ids[lang] = {}
        for x in self.cat.entries[lang]:
            if not x.chapter.startswith("notable"):
                self.url_ids[lang].setdefault(norm_url(x.url), x.id)
        self.refs[lang] = {}
        self.scen[lang] = self._scenarios(lang)
        self.events[lang] = self._events(lang)

    # --------------------------------------------------------------- content
    def _xref(self, lang: str, frag: str, ref: str | None = None, ref_title: str = "") -> str:
        """Link <strong>Name</strong> to catalogue entries."""
        names, idx = self.names[lang], self.cat.entry_index[lang]

        def repl(m: re.Match) -> str:
            inner = m.group(1)
            if "<a " in inner:
                return m.group(0)
            key = re.sub(r"<[^>]+>", "", inner).lower().strip()
            eid = names.get(key)
            if not eid:
                return m.group(0)
            if ref:
                lst = self.refs[lang].setdefault(eid, [])
                if (ref, ref_title) not in lst:
                    lst.append((ref, ref_title))
            target = idx[eid]
            href = self.url(lang, f"c/{target.chapter}/") + f"#{eid}"
            return f'<strong><a class="xref" href="{href}" data-open="{eid}">{inner}</a></strong>'

        return re.sub(r"<strong>(.+?)</strong>", repl, frag)

    def entry_for(self, lang: str, md: str) -> str:
        """Catalogue entry id for a table cell / product name, or ''.

        Exact label variants win. A link target or a label prefix is accepted only when every
        word and version number of the cell also appears in the entry label, so a vendor-wide
        URL cannot turn "Claude Haiku 5.5" into the Haiku 4.5 entry."""
        txt = plain(md).lower().strip()
        names, idx = self.names[lang], self.cat.entry_index[lang]
        cands = [txt, re.sub(r"\s*\(.*?\)\s*", " ", txt).strip(), re.sub(r"[*_`]", "", txt)]
        cands += [v.strip() for v in re.split(r"\s+/\s+|\s*,\s*", txt)]
        for v in cands:
            if v and v in names:
                return names[v]
        words = re.findall(r"[\w.+#-]{2,}", cands[1])

        def fits(eid: str) -> bool:
            label = plain(idx[eid].label).lower()
            return bool(words) and all(w.strip(".-") in label for w in words)

        for u in re.findall(r"\]\((https?://[^)\s]+)\)", md):
            eid = self.url_ids[lang].get(norm_url(u))
            if eid and fits(eid):
                return eid
        keys = self._name_keys.get(lang)
        if keys is None:
            keys = self._name_keys[lang] = sorted((k for k in names if len(k) >= 4), key=len, reverse=True)
        base = cands[1]
        if len(base) >= 4:
            for k in keys:   # longest label that the cell extends: "Portkey Gateway" -> Portkey
                if base.startswith(k + " ") and fits(names[k]):
                    return names[k]
            if " " in base:  # shortest label extending a multi-word cell: "Cloudflare Agents" -> … SDK
                for k in reversed(keys):
                    if k.startswith(base + " ") and fits(names[k]):
                        return names[k]
        return ""

    def _scenarios(self, lang: str) -> list[dict]:
        """Bold question + '→' answer, optionally followed by a list of options.

        **I want …**
        → Default pick in one sentence.
        - **Product** — Pick if …. Watch out ….
        """
        ch = self.chapter(lang, "scenarios")
        ch_en = self.chapter("en", "scenarios")
        out: list[dict] = []
        if not ch:
            return out
        en_prompts = []
        for p in ch_en.parts:
            for b in p.blocks:
                if b.kind == "p":
                    en_prompts += [l for l in b.lines if re.fullmatch(r"\*\*.+\*\*", l)]
        k = 0
        for p in ch.parts:
            last = None
            for b in p.blocks:
                if b.kind in ("list", "olist") and last is not None:
                    last["opts"] += b.lines
                    continue
                if b.kind != "p":
                    last = None
                    continue
                prompt, ans = None, []
                for line in b.lines + ["**"]:
                    if re.fullmatch(r"\*\*.+\*\*", line) or line == "**":
                        if prompt:
                            en_p = en_prompts[k] if k < len(en_prompts) else prompt
                            sid = "q-" + slugify(en_p.strip("*"))
                            last = {"id": sid, "group": p.id, "prompt": prompt.strip("*"),
                                    "answer": " ".join(ans), "en": en_p.strip("*"), "opts": []}
                            out.append(last)
                            k += 1
                        prompt, ans = (line if line != "**" else None), []
                    elif prompt:
                        ans.append(line)
                if prompt is None and not any(re.fullmatch(r"\*\*.+\*\*", l) for l in b.lines):
                    last = None   # a plain note paragraph ends the previous scenario
        link = self.linkers[lang]
        for s in out:
            s["html"] = self._xref(lang, inline(re.sub(r"^→\s*", "", s["answer"]), link), s["id"], s["prompt"])
            s["opts_html"] = [self._xref(lang, inline(o, link), s["id"], s["prompt"]) for o in s["opts"]]
            s["text"] = plain(re.sub(r"^→\s*", "", s["answer"])) + " " + " ".join(plain(o) for o in s["opts"])
        return out

    def _events(self, lang: str) -> list[dict]:
        rows: list[list[str]] = []
        en_rows: list[list[str]] = []
        for l, dest in ((lang, rows), ("en", en_rows)):
            ch = self.chapter(l, "timeline")
            for part in [ch.lead, *ch.parts]:
                for b in part.blocks:
                    if b.kind == "table" and len(b.rows) > 1:
                        dest += b.rows[1:]
        out = []
        for i, r in enumerate(rows):
            en_r = en_rows[i] if i < len(en_rows) else r
            date = parse_en_date(plain(en_r[0])) or ""
            out.append({"date": date, "month": date[:7], "label": plain(r[0]),
                        "html": inline(r[1], self.linkers[lang]) if len(r) > 1 else "",
                        "cat": plain(r[2]) if len(r) > 2 else "",
                        "cat_en": slugify(plain(en_r[2])) if len(en_r) > 2 else "other",
                        "cats": self._split_cats(plain(en_r[2]) if len(en_r) > 2 else "Other",
                                                 plain(r[2]) if len(r) > 2 else "")})
        return out

    @staticmethod
    def _split_cats(en: str, local: str) -> list[tuple[str, str]]:
        """'Tools / Industry' -> two filterable categories; 'Release / update' stays one."""
        en_parts = re.split(r"\s*/\s*", en)
        loc_parts = re.split(r"\s*/\s*", local)
        if len(en_parts) > 1 and len(en_parts) == len(loc_parts) and all(p[:1].isupper() for p in en_parts):
            return [(slugify(a), b) for a, b in zip(en_parts, loc_parts)]
        return [(slugify(en), local)]

    # ------------------------------------------------------------- rendering
    def stamps(self, lang: str, tags: list[str]) -> str:
        names = self.t[lang]["tags"]
        return "".join(f'<span class="stamp s-{k}">{e(names[k])}</span>' for k in tags if k in names)

    def entry_html(self, lang: str, x) -> str:
        m = self.meta.get((x.repo or "").lower(), {})
        stars = fmt_stars(m.get("stars"))
        tags = list(x.tags)
        if m.get("archived") and "archived" not in tags:
            tags.append("archived")
        side = []
        if x.date_label:
            side.append(f'<time class="e-date"{f" datetime={x.date!r}" if x.date else ""}>{e(x.date_label)}</time>')
        if stars:
            side.append(f'<span class="e-stars" title="GitHub stars">★ {stars}</span>')
        label = inline(x.label, self.linkers[lang])
        num = f"{x.num:04d}" if x.num else "✦"
        return (
            f'<li class="entry" id="{x.id}" data-id="{x.id}" data-tags="{" ".join(tags)}"'
            f' data-date="{x.date or ""}" data-stars="{m.get("stars") or 0}">'
            f'<span class="e-acc" aria-hidden="true">{num}</span>'
            f'<div class="e-main"><div class="e-head">'
            f'<a class="e-name" href="{e(x.url)}" target="_blank" rel="noopener">{label}</a>'
            f'{self.stamps(lang, tags)}</div>'
            f'<p class="e-desc">{inline(x.rest, self.linkers[lang])}</p></div>'
            f'<div class="e-side">{"".join(side)}'
            f'<button class="e-open" type="button" data-open="{x.id}" aria-label="{e(self.t[lang]["open_note"])}: {e(plain(x.label))}">'
            f'<svg viewBox="0 0 16 16" aria-hidden="true"><rect x="2" y="3" width="12" height="10" rx="1.5"/><path d="M9.5 3v10"/></svg></button></div></li>'
        )

    def table_html(self, lang: str, b: Block, tid: str = "", selectable: bool = False) -> str:
        link = self.linkers[lang]
        head, *body = b.rows
        cls = "tbl" + (" cmp" if selectable else "")
        h = [f'<div class="tbl-wrap"><table class="{cls}"{f" data-cmp={tid!r}" if tid else ""}><thead><tr>']
        if selectable:
            h.append('<th class="pick" scope="col"><span class="vh">✓</span></th>')
        for i, c in enumerate(head):
            h.append(f'<th scope="col"{" data-sort" if selectable else ""}>{inline(c, link)}</th>')
        h.append("</tr></thead><tbody>")
        for r, row in enumerate(body):
            eid = self.entry_for(lang, row[0]) if selectable and row else ""
            h.append(f'<tr data-row="{r}"{f" data-eid={eid!r}" if eid else ""}>')
            if selectable:
                h.append(f'<td class="pick"><label><input type="checkbox" aria-label="{e(plain(row[0]))}" value="{r}"></label></td>')
            for i, c in enumerate(row):
                cell = self._xref(lang, inline(c, link))
                tag = "th scope=\"row\"" if i == 0 else "td"
                h.append(f"<{tag}>{cell}</{tag.split()[0]}>")
            h.append("</tr>")
        h.append("</tbody></table></div>")
        return "".join(h)

    def blocks_html(self, lang: str, blocks: list[Block], entries=None, tid_prefix: str = "",
                    selectable: bool = False) -> str:
        link = self.linkers[lang]
        out: list[str] = []
        tcount = 0
        for b in blocks:
            if b.kind == "p":
                out.append(f"<p>{self._xref(lang, inline(' '.join(b.lines), link))}</p>")
            elif b.kind == "h4":
                out.append(f"<h4>{inline(b.lines[0], link)}</h4>")
            elif b.kind == "quote":
                out.append(f"<blockquote>{self.blocks_html(lang, b.children)}</blockquote>")
            elif b.kind == "table" and b.rows:
                tcount += 1
                out.append(self.table_html(lang, b, f"{tid_prefix}{tcount}" if tid_prefix else "", selectable))
            elif b.kind in ("list", "olist"):
                items, plain_items = [], []
                from parse import parse_entry
                for it in b.lines:
                    if entries is not None and parse_entry(it):
                        x = next(entries)
                        if plain_items:
                            items.append(f'<li class="note">{"".join(plain_items)}</li>')
                            plain_items = []
                        items.append(self.entry_html(lang, x))
                    else:
                        items.append(f"<li>{self._xref(lang, inline(it, link))}</li>")
                is_ledger = any(i.startswith('<li class="entry"') for i in items)
                tag = "ol" if b.kind == "olist" or is_ledger else "ul"
                cls = ' class="ledger"' if is_ledger else ""
                out.append(f"<{tag}{cls}>{''.join(items)}</{tag}>")
        return "\n".join(out)

    # ----------------------------------------------------------------- shell
    def head(self, lang: str, route: str, title: str, desc: str, og: str = "og/home") -> str:
        t = self.t[lang]
        path = self.url(lang, route)
        alts = "".join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{self.abs(self.url(l, route))}">'
                       for l in LANGS)
        alts += f'<link rel="alternate" hreflang="x-default" href="{self.abs(self.url("en", route))}">'
        fonts = ("https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..700;"
                 "1,9..144,400..600&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600"
                 + (f"&family={SERIF_CJK[lang]}" if lang in SERIF_CJK else "") + "&display=swap")
        og_img = self.abs(f"{self.base}{og}.{lang}.png")
        full_title = title if title == t["site_title"] else f"{title} · {t['site_name']} {t['site_year']}"
        return f"""<!doctype html>
<html lang="{HTML_LANG[lang]}" data-lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{self.abs(path)}">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(t['site_name'])} {t['site_year']}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{self.abs(path)}">
<meta property="og:image" content="{og_img}">
<meta property="og:locale" content="{OG_LOCALE[lang]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F6F3EC" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111315" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{self.base}icon.svg" type="image/svg+xml">
<link rel="manifest" href="{self.base}manifest.webmanifest">
<link rel="alternate" type="application/atom+xml" title="{e(t['latest_additions'])}" href="{self.base}{lang}/feed.xml">
<link rel="alternate" type="application/atom+xml" title="{e(t['changelog_title'])}" href="{self.base}feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}">
<link rel="stylesheet" href="{self.base}assets/app.css?v={self.sha7}">
<script>try{{var m=localStorage.getItem('almanac-theme');if(m)document.documentElement.dataset.theme=m}}catch(_){{}}</script>
</head>"""

    def masthead(self, lang: str, route: str, page: str) -> str:
        t = self.t[lang]
        nav = [("decide", "decide/", t["nav_decide"]), ("compare", "compare/", t["nav_compare"]),
               ("timeline", "timeline/", t["nav_timeline"]), ("changelog", "changelog/", t["nav_changelog"]),
               ("about", "about/", t["nav_about"])]
        nav_html = f'<a href="{self.url(lang)}#atlas"{" aria-current=page" if page == "chapter" else ""}>{e(t["nav_chapters"])}</a>'
        nav_html += "".join(f'<a href="{self.url(lang, r)}"{" aria-current=page" if page == k else ""}>{e(lbl)}</a>'
                            for k, r, lbl in nav)
        langs = "".join(
            f'<a href="{self.url(l, route)}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}" data-lang-link'
            f'{" aria-current=true" if l == lang else ""}>{ {"en": "EN", "zh": "中", "ja": "日"}[l] }</a>'
            for l in LANGS)
        repo_meta = self.meta.get(REPO.lower(), {})
        return f"""<body data-base="{self.base}" data-lang="{lang}" data-sha="{self.sha}" data-page="{page}" data-repo="{REPO}">
<a class="skip" href="#main">{e(t['skip'])}</a>
<header class="mast">
  <div class="mast-in">
    <a class="brand" href="{self.url(lang)}" aria-label="{e(t['site_name'])} {t['site_year']}">
      <span class="seal" aria-hidden="true">鑑</span>
      <span class="brand-name">{e(t['site_name'])}</span><span class="brand-year">{t['site_year']}</span>
    </a>
    <nav class="mast-nav" id="mast-nav" aria-label="{e(t['menu'])}">{nav_html}</nav>
    <div class="mast-tools">
      <button class="tool search-btn" type="button" data-search aria-label="{e(t['search_hint'])}">
        <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5"/><path d="m13 13 4.5 4.5"/></svg>
        <kbd>/</kbd></button>
      <div class="lang-switch" role="group" aria-label="{e(t['language'])}">{langs}</div>
      <button class="tool theme-btn" type="button" data-theme-toggle aria-label="{e(t['toggle_theme'])}">
        <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="6.5"/><path d="M10 3.5a6.5 6.5 0 0 1 0 13z" class="fill"/></svg></button>
      <a class="tool gh" href="{REPO_URL}" target="_blank" rel="noopener" aria-label="GitHub">
        <svg viewBox="0 0 16 16" aria-hidden="true"><path class="fill" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>
        <span data-repo-stars>{fmt_stars(repo_meta.get('stars'))}</span></a>
      <button class="tool menu-btn" type="button" data-menu aria-expanded="false" aria-controls="mast-nav" aria-label="{e(t['menu'])}">
        <svg viewBox="0 0 20 20" aria-hidden="true"><path class="bars" d="M3 6h14M3 10h14M3 14h14"/><path class="x" d="M5 5l10 10M15 5 5 15"/></svg></button>
    </div>
  </div>
  <div class="edition-strip">
    <span>{e(t['content_revised'])} <time datetime="{self.revised}">{self.revised}</time></span>
    <span class="dot" aria-hidden="true">·</span>
    <span>{e(t['built'])} <time datetime="{self.built}">{self.built[:10]}</time> · <a href="{REPO_URL}/commit/{self.sha}" target="_blank" rel="noopener"><code>{self.sha7}</code></a></span>
    <span class="live" data-live hidden></span>
  </div>
</header>"""

    def thumb(self, lang: str, current: str | None) -> str:
        items = []
        for i, cid in enumerate(self.ch_ids, 1):
            ch = next(c for c in self.chapters[lang] if c.id == cid)
            cur = ' aria-current="page"' if cid == current else ""
            items.append(f'<a href="{self.url(lang, f"c/{cid}/")}"{cur}><span class="n">{i:02d}</span>'
                         f'<span class="t">{e(ch.emoji)} {e(ch.title)}</span></a>')
        return f'<nav class="thumb" aria-label="{e(self.t[lang]["nav_chapters"])}">{"".join(items)}</nav>'

    def footer(self, lang: str) -> str:
        t = self.t[lang]
        return f"""<footer class="foot">
  <div class="foot-in">
    <div class="foot-brand"><span class="seal" aria-hidden="true">鑑</span><div><strong>{e(t['site_name'])} {t['site_year']}</strong><p>{e(t['footer_note'])}</p></div></div>
    <div class="foot-links">
      <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub</a>
      <a href="{REPO_URL}/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">{e(t['about_contribute'])}</a>
      <a href="{self.url(lang, 'about/')}#data">{e(t['about_data'])}</a>
      <a href="{self.base}{lang}/feed.xml">RSS / Atom</a>
    </div>
  </div>
</footer>
<div class="toast" data-toast role="status" aria-live="polite" hidden></div>
<div class="cmp-bar" data-cmp-bar hidden><ul class="cmp-tray" data-cmp-tray></ul>
<span class="cmp-count" data-cmp-count></span>
<button type="button" class="btn" data-cmp-go>{e(t['compare_selected'])}</button>
<button type="button" class="btn ghost" data-cmp-clear>{e(t['clear'])}</button></div>
<dialog class="sheet" data-cmp-sheet aria-labelledby="cmp-title"><div data-cmp-body></div></dialog>
<dialog class="drawer" data-drawer aria-labelledby="drawer-title"><div class="drawer-in" data-drawer-body></div></dialog>
<dialog class="palette" data-palette aria-label="{e(t['search_hint'])}">
  <div class="pal-in">
    <div class="pal-field">
      <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5"/><path d="m13 13 4.5 4.5"/></svg>
      <input type="search" data-pal-input autocomplete="off" spellcheck="false" role="combobox" aria-expanded="false"
        aria-label="{e(t['search_hint'])}"
        aria-controls="pal-list" aria-autocomplete="list" placeholder="{e(t['search_placeholder'].format(n=self.n_listings()))}">
      <button type="button" class="icon-btn" data-pal-close aria-label="{e(t['close'])}" title="{e(t['close'])} (Esc)"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 5l10 10M15 5 5 15"/></svg></button>
    </div>
    <div class="pal-tabs" role="tablist" data-pal-tabs></div>
    <p class="pal-meta"><span data-pal-meta aria-live="polite">{e(t['search_tips'])}</span>
      <button type="button" class="pal-help-btn" data-pal-help aria-expanded="false">?<span class="vh"> {e(t['search_help'])}</span></button></p>
    <div class="pal-help" data-pal-help-body hidden><h3>{e(t['search_help'])}</h3><dl>{"".join(f"<div><dt><button type='button'><code>{e(a)}</code></button></dt><dd>{e(b)}</dd></div>" for a, b in t['help_rows'])}</dl></div>
    <ul class="pal-list" id="pal-list" role="listbox" data-pal-list></ul>
  </div>
</dialog>
<script>window.ALMANAC={json.dumps(self.client_strings(lang), ensure_ascii=False)}</script>
<script src="{self.base}assets/app.js?v={self.sha7}" defer></script>
</body>
</html>"""

    def client_strings(self, lang: str) -> dict:
        t = self.t[lang]
        keys = ["open_note", "visit", "copy_link", "copy_md", "copied", "close", "prev", "next", "stars",
                "license", "last_push", "language", "repo_archived", "mentioned_in", "no_results",
                "results", "search_tips", "kind_entry", "kind_scenario", "kind_event", "kind_chapter",
                "new_edition", "reload", "compare_pick", "compare_selected", "clear", "chapter",
                "n_shown", "kind_all", "kind_table", "search_help", "help_rows", "add_compare", "in_compare",
                "compare_n", "compare_need", "compare_full", "cmp_overview", "cmp_category", "cmp_status",
                "cmp_date", "cmp_summary", "cmp_archived", "cmp_only_diff", "cmp_highlight", "cmp_remove",
                "cmp_open", "yes", "no", "cmp_from_tables", "compare_title"]
        return {"t": {k: t[k] for k in keys}, "tags": t["tags"], "chapterFmt": CHAPTER_FMT[lang]}

    def n_listings(self) -> int:
        return sum(1 for x in self.cat.entries["en"] if x.num)

    def write(self, lang: str, route: str, html_doc: str) -> None:
        path = self.out / lang / route / "index.html"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html_doc, encoding="utf-8")
        self.pages.append((lang, route))

    def page(self, lang: str, route: str, page: str, title: str, desc: str, body: str,
             current_chapter: str | None = None, og: str = "og/home") -> None:
        doc = (self.head(lang, route, title, desc, og) + self.masthead(lang, route, page)
               + self.thumb(lang, current_chapter)
               + f'<main id="main" class="main main-{page}">{body}</main>' + self.footer(lang))
        self.write(lang, route, doc)

    # ------------------------------------------------------------------ home
    def home(self, lang: str) -> None:
        t = self.t[lang]
        n = self.n_listings()
        scen = self.scen[lang]
        asks = []
        for key in ASK:
            s = next((s for s in scen if key.lower() in s["en"].lower()), None)
            if s:
                asks.append(s)
        ask_html = "".join(
            f'<li><a href="{self.url(lang, "decide/")}#{s["id"]}"><span class="q-n">Q.{i:02d}</span>'
            f'<span class="q-t">{e(s["prompt"])}</span><span class="q-arrow" aria-hidden="true">→</span></a></li>'
            for i, s in enumerate(asks, 1))
        dispatch = "".join(
            f'<li><a href="{self.url(lang, "changelog/")}#{r.anchor}"><time datetime="{r.date}">{r.date}</time>'
            f'<span>{e(plain(r.title))}</span></a></li>' for r, _ in self.rel[lang][:3])
        n_tables = sum(1 for p in self.chapter(lang, "compare").parts for b in p.blocks if b.kind == "table")
        stats = [(n, t["stat_listings"]), (len(self.ch_ids), t["stat_chapters"]),
                 (len(scen), t["stat_scenarios"]), (n_tables, t["stat_tables"])]
        stats_html = "".join(f'<div class="stat"><span class="stat-n" data-count="{v}">{v}</span>'
                             f'<span class="stat-l">{e(l)}</span></div>' for v, l in stats)

        # 2026 tape: dated entries + timeline events per month
        months = [0] * 12
        for x in self.cat.entries["en"]:
            if x.date and x.date.startswith("2026"):
                months[int(x.date[5:7]) - 1] += 1
        for ev in self.events["en"]:
            if ev["date"].startswith("2026"):
                months[int(ev["date"][5:7]) - 1] += 1
        peak = max(months) or 1
        cur_month = dt.date.today().month if dt.date.today().year == 2026 else 12
        tape = "".join(
            f'<li><a href="{self.url(lang, "timeline/")}#m-2026-{i + 1:02d}" style="--h:{max(4, round(c / peak * 100))}%"'
            f'{" class=now" if i + 1 == cur_month else ""} aria-label="{e(t["months_long"][i])}: {c}">'
            f'<span class="bar"></span><span class="m">{e(t["months"][i])}</span><span class="c">{c}</span></a></li>'
            for i, c in enumerate(months))

        fresh = sorted((x for x in self.cat.entries[lang] if x.date and x.num and len(x.date) == 10),
                       key=lambda x: x.date, reverse=True)[:8]
        fresh_html = "".join(
            f'<li><button type="button" class="spec" data-open="{x.id}">'
            f'<span class="spec-top"><span class="spec-acc">№{x.num:04d}</span><time>{e(x.date_label)}</time></span>'
            f'<span class="spec-name">{e(plain(x.label))}</span>'
            f'<span class="spec-ch">{e(self.ch_title(lang, x.chapter))}</span>'
            f'<span class="spec-desc">{e(plain(x.rest)[:150])}{"…" if len(plain(x.rest)) > 150 else ""}</span>'
            f'</button></li>' for x in fresh)

        # chapter atlas
        counts = {cid: len([x for x in self.entries_in(lang, cid)]) for cid in self.ch_ids}
        cmax = max(counts.values()) or 1
        blurbs = self.chapter_blurbs(lang)
        atlas = []
        for i, cid in enumerate(self.ch_ids, 1):
            ch = next(c for c in self.chapters[lang] if c.id == cid)
            pct = round(math.sqrt(counts[cid] / cmax) * 100)
            atlas.append(
                f'<li><a href="{self.url(lang, f"c/{cid}/")}"><span class="a-n">{i:02d}</span>'
                f'<span class="a-e" aria-hidden="true">{e(ch.emoji)}</span>'
                f'<span class="a-t">{e(ch.title)}</span>'
                f'<span class="a-d">{e(blurbs.get(cid, ""))}</span>'
                f'<span class="a-m"><span class="meter" style="--w:{pct}%"></span><span class="a-c">{counts[cid]}</span></span></a></li>')

        recipes = self.recipes(lang)
        recipe_html = "".join(self.recipe_card(lang, r) for r in recipes)
        anti = self.antipicks(lang)
        anti_html = "".join(self.anti_card(lang, a) for a in anti[:6])
        legend = self.legend(lang)

        body = f"""
<section class="hero">
  <div class="hero-main">
    <p class="kicker"><span class="rule" aria-hidden="true"></span>{e(t['hero_kicker'])}</p>
    <h1 class="hero-title">{t['hero_title']}</h1>
    <p class="lede">{e(t['hero_lede'])}</p>
    <form class="hero-search" role="search" data-hero-search>
      <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5"/><path d="m13 13 4.5 4.5"/></svg>
      <input type="search" name="q" data-hero-input aria-label="{e(t['search_hint'])}" placeholder="{e(t['search_placeholder'].format(n=n))}" autocomplete="off">
      <kbd>/</kbd>
    </form>
    <div class="ask">
      <h2 class="eyebrow">{e(t['ask_title'])}</h2>
      <ol class="ask-list">{ask_html}</ol>
    </div>
  </div>
  <aside class="hero-side">
    <div class="edition-card">
      <div class="ed-head"><span class="ed-label">{e(t['edition'])}</span><span class="ed-date">{self.revised}</span></div>
      <div class="stats">{stats_html}</div>
      <p class="fine">{e(t['counts_note'])}</p>
    </div>
    <div class="dispatch">
      <h2 class="eyebrow">{e(t['latest_dispatch'])}</h2>
      <ol>{dispatch}</ol>
      <a class="more" href="{self.url(lang, 'changelog/')}">{e(t['see_all'])} →</a>
    </div>
  </aside>
</section>

<section class="band tape-band" aria-labelledby="tape-h">
  <div class="band-head"><h2 id="tape-h" class="band-title">{e(t['tape_title'])}</h2><p>{e(t['tape_desc'])}</p></div>
  <ol class="tape">{tape}</ol>
</section>

<section class="band" aria-labelledby="fresh-h">
  <div class="band-head"><h2 id="fresh-h" class="band-title">{e(t['latest_additions'])}</h2>
  <a class="more" href="{self.url(lang, 'timeline/')}">{e(t['nav_timeline'])} →</a></div>
  <ol class="specimens">{fresh_html}</ol>
</section>

<section class="band" id="atlas" aria-labelledby="atlas-h">
  <div class="band-head"><h2 id="atlas-h" class="band-title">{e(t['atlas_title'])}</h2><p>{e(t['atlas_desc'].format(n=len(self.ch_ids)))}</p></div>
  <ol class="atlas">{''.join(atlas)}</ol>
</section>

<section class="band" aria-labelledby="recipes-h">
  <div class="band-head"><h2 id="recipes-h" class="band-title">{e(t['recipes_title'])}</h2>
  <a class="more" href="{self.url(lang, 'decide/')}#recipes">{e(t['nav_decide'])} →</a></div>
  <ol class="recipes">{recipe_html}</ol>
</section>

<section class="band" aria-labelledby="anti-h">
  <div class="band-head"><h2 id="anti-h" class="band-title">{e(t['antipicks_title'])}</h2><p>{e(t['antipicks_desc'])}</p>
  <a class="more" href="{self.url(lang, 'decide/')}#antipicks">{e(t['see_all'])} ({len(anti)}) →</a></div>
  <ol class="antis">{anti_html}</ol>
</section>

<section class="band" aria-labelledby="legend-h">
  <div class="band-head"><h2 id="legend-h" class="band-title">{e(t['status_legend'])}</h2></div>
  {legend}
</section>"""
        self.page(lang, "", "home", t["site_title"], t["site_desc"], body)

    def ch_title(self, lang: str, cid: str) -> str:
        ch = next((c for c in self.chapters[lang] if c.id == cid), None)
        return ch.title if ch else ""

    def chapter_blurbs(self, lang: str) -> dict[str, str]:
        nav = self.chapter(lang, "nav")
        out = {}
        link = self.linkers[lang]
        for b in nav.lead.blocks if nav else []:
            if b.kind != "table":
                continue
            for row in b.rows[1:]:
                m = re.search(r"\]\((#[^)]+)\)", row[0])
                if m and len(row) > 1:
                    target = link.anchors.get(m.group(1)[1:], "")
                    cm = re.search(r"/c/([^/]+)/", target)
                    if cm:
                        out[cm.group(1)] = plain(row[1])
        return out

    def legend(self, lang: str) -> str:
        names = self.t[lang]["tags"]
        lines = self.cat.headers[lang]
        desc = {}
        for line in lines:
            m = re.match(r"^- (\S+)\s+\*\*(.+?)\*\*\s*[—–-]\s*(.+)$", line.strip())
            if m:
                emo = m.group(1).replace("️", "")
                for k, em in TAGS:
                    if em.replace("️", "") == emo and k not in desc:
                        desc[k] = plain(m.group(3))
                        break
        items = "".join(f'<li><span class="stamp s-{k}">{e(names[k])}</span><span>{e(desc[k])}</span></li>'
                        for k, _ in TAGS if k in desc)
        return f'<ul class="legend">{items}</ul>'

    # ------------------------------------------------------------- chapters
    def chapter_page(self, lang: str, idx: int, cid: str) -> None:
        t = self.t[lang]
        ch = next(c for c in self.chapters[lang] if c.id == cid)
        ents = self.entries_in(lang, cid)
        it = iter(ents)
        parts_html = []
        cut = next((i for i, b in enumerate(ch.lead.blocks) if b.kind in ("list", "olist", "table")), len(ch.lead.blocks))
        lead_html = self.blocks_html(lang, ch.lead.blocks[:cut], it)
        if ch.lead.blocks[cut:]:
            parts_html.append(f'<section class="part part-lead" id="all">{self.blocks_html(lang, ch.lead.blocks[cut:], it)}</section>')
        sub = []
        for p in ch.parts:
            n_in = sum(1 for x in ents if x.section == p.id)
            sub.append(f'<a href="#{p.id}" data-sub="{p.id}">{e(p.title)}<span>{n_in or ""}</span></a>')
            parts_html.append(
                f'<section class="part" id="{p.id}" aria-labelledby="h-{p.id}">'
                f'<h2 class="part-title" id="h-{p.id}">{e(p.emoji + " " if p.emoji else "")}{e(p.title)}'
                f'{f"<span class=part-n>{n_in}</span>" if n_in else ""}</h2>'
                f'{self.blocks_html(lang, p.blocks, it)}</section>')
        tag_counts = {}
        for x in ents:
            for k in x.tags:
                tag_counts[k] = tag_counts.get(k, 0) + 1
        chips = f'<button type="button" class="chip" data-filter="" aria-pressed="true">{e(t["all"])} <span>{len(ents)}</span></button>'
        chips += "".join(f'<button type="button" class="chip" data-filter="{k}" aria-pressed="false">'
                         f'<span class="dot s-{k}"></span>{e(t["tags"][k])} <span>{tag_counts[k]}</span></button>'
                         for k, _ in TAGS if k in tag_counts)
        prev_id = self.ch_ids[idx - 2] if idx > 1 else None
        next_id = self.ch_ids[idx] if idx < len(self.ch_ids) else None
        pn = []
        if prev_id:
            pn.append(f'<a class="pn prev" href="{self.url(lang, f"c/{prev_id}/")}"><span>← {CHAPTER_FMT[lang].format(n=f"{idx - 1:02d}")}</span><strong>{e(self.ch_title(lang, prev_id))}</strong></a>')
        if next_id:
            pn.append(f'<a class="pn next" href="{self.url(lang, f"c/{next_id}/")}"><span>{CHAPTER_FMT[lang].format(n=f"{idx + 1:02d}")} →</span><strong>{e(self.ch_title(lang, next_id))}</strong></a>')
        blurb = self.chapter_blurbs(lang).get(cid, "")
        body = f"""
<header class="ch-head">
  <p class="ch-num"><span class="ch-tab">{idx:02d}</span>{e(CHAPTER_FMT[lang].format(n=f"{idx:02d}"))} · {len(ents)} {e(t['listings'])}</p>
  <h1 class="ch-title"><span class="ch-emoji" aria-hidden="true">{e(ch.emoji)}</span>{e(ch.title)}</h1>
  {f'<p class="ch-blurb">{e(blurb)}</p>' if blurb else ''}
  <div class="ch-lead">{lead_html}</div>
</header>
<div class="toolbar" data-toolbar>
  <div class="filter-row"><input type="search" class="find" data-find=".entry" data-find-group=".part" placeholder="{e(t['filter_chapter'].format(n=len(ents)))}" aria-label="{e(t['filter_chapter'].format(n=len(ents)))}"><span class="find-n" data-find-count aria-live="polite"></span>
  <label class="sort"><span>{e(t['sort'])}</span><select data-sort-entries aria-label="{e(t['sort'])}"><option value="">{e(t['sort_default'])}</option><option value="new">{e(t['sort_new'])}</option><option value="stars">{e(t['sort_stars'])}</option><option value="name">{e(t['sort_name'])}</option></select></label></div>
  <div class="chips" role="group" aria-label="{e(t['filter_by_status'])}">{chips}</div>
  <div class="view" role="group" aria-label="View">
    <button type="button" data-view="ledger" aria-pressed="true">{e(t['view_compact'])}</button>
    <button type="button" data-view="cards" aria-pressed="false">{e(t['view_cards'])}</button>
  </div>
</div>
{f'<nav class="subnav" aria-label="{e(t["in_this_chapter"])}"><div class="subnav-in">{"".join(sub)}</div></nav>' if sub else ''}
<div class="parts" data-parts>{''.join(parts_html)}</div>
<nav class="prevnext">{''.join(pn)}</nav>"""
        self.page(lang, f"c/{cid}/", "chapter", ch.title, blurb or t["site_desc"], body, cid, f"og/{cid}")

    # ---------------------------------------------------------- decide desk
    def recipes(self, lang: str) -> list[dict]:
        ch = self.chapter(lang, "recipes")
        out = []
        for b in [b for p in [ch.lead, *ch.parts] for b in p.blocks if b.kind == "table"][:1]:
            for row in b.rows[1:]:
                if len(row) >= 4:
                    out.append({"n": plain(row[0]), "name": plain(row[1]), "stack": row[2], "best": plain(row[3])})
        return out

    def recipe_card(self, lang: str, r: dict) -> str:
        parts = [p.strip() for p in re.split(r"\s+\+\s+", r["stack"]) if p.strip()]
        chips = "".join(f'<li>{self._xref(lang, "<strong>" + e(plain(p)) + "</strong>", "recipe-" + r["n"], r["name"])}</li>'
                        for p in parts)
        return (f'<li class="recipe"><span class="r-n">R{int(r["n"]) if r["n"].isdigit() else r["n"]}</span>'
                f'<h3>{e(r["name"])}</h3><ul class="r-stack">{chips}</ul><p>{e(r["best"])}</p></li>')

    def antipicks(self, lang: str) -> list[dict]:
        ch = self.chapter(lang, "antipicks")
        out = []
        for b in [b for p in [ch.lead, *ch.parts] for b in p.blocks if b.kind == "table"][:1]:
            for row in b.rows[1:]:
                if len(row) >= 4:
                    out.append({"dont": row[0], "for": row[1], "instead": row[2], "why": row[3]})
        return out

    def anti_card(self, lang: str, a: dict) -> str:
        link = self.linkers[lang]
        return (f'<li class="anti"><p class="a-dont"><span class="x" aria-hidden="true">✕</span>{inline(a["dont"], link)}</p>'
                f'<p class="a-for">{inline(a["for"], link)}</p>'
                f'<p class="a-ins"><span class="ok" aria-hidden="true">→</span>{self._xref(lang, inline(a["instead"], link))}</p>'
                f'<p class="a-why">{inline(a["why"], link)}</p></li>')

    def decide(self, lang: str) -> None:
        t = self.t[lang]
        start = self.chapter(lang, "start")
        scen_ch = self.chapter(lang, "scenarios")
        link = self.linkers[lang]
        groups = []
        by_group: dict[str, list[dict]] = {}
        for s in self.scen[lang]:
            by_group.setdefault(s["group"], []).append(s)
        k = 0
        for p in scen_ch.parts:
            items = by_group.get(p.id, [])
            if not items:
                continue
            notes = [b for b in p.blocks if b.kind == "p" and not any(re.fullmatch(r"\*\*.+\*\*", l) for l in b.lines)]
            notes_html = "".join(f'<p class="g-note">{inline(" ".join(b.lines), link)}</p>' for b in notes)
            qs = []
            for s in items:
                k += 1
                qs.append(f'<details class="scen" id="{s["id"]}" data-scen><summary><span class="q-n">Q.{k:02d}</span>'
                          f'<span class="q-t">{e(s["prompt"])}</span><span class="q-x" aria-hidden="true"></span></summary>'
                          f'<div class="scen-a"><p>{s["html"]}</p>'
                          + (f'<ul class="scen-opts">{"".join(f"<li>{o}</li>" for o in s["opts_html"])}</ul>' if s["opts_html"] else "") +
                          f'<a class="scen-link" href="#{s["id"]}" aria-label="{e(t["copy_link"])}">#</a></div></details>')
            groups.append(f'<section class="sgroup" id="{p.id}"><h3 class="sg-title">{e(p.emoji + " " if p.emoji else "")}{e(p.title)}</h3>'
                          f'{notes_html}{"".join(qs)}</section>')
        group_chips = "".join(
            f'<a href="#{p.id}">{e(p.emoji + " " if p.emoji else "")}{e(p.title)}<span>{len(by_group.get(p.id, []))}</span></a>'
            for p in scen_ch.parts if by_group.get(p.id))
        anti = self.antipicks(lang)
        recipes = self.recipes(lang)
        start_html = self.blocks_html(lang, start.lead.blocks) if start else ""
        recipes_lead = self.chapter(lang, "recipes").lead.blocks
        recipes_note = "".join(f"<p class='fine'>{inline(' '.join(b.lines), link)}</p>" for b in recipes_lead if b.kind == "p")
        anti_lead = self.chapter(lang, "antipicks").lead.blocks
        anti_note = "".join(f"<p class='fine'>{inline(' '.join(b.lines), link)}</p>" for b in anti_lead if b.kind == "p")
        body = f"""
<header class="page-head">
  <p class="kicker"><span class="rule" aria-hidden="true"></span>{len(self.scen[lang])} · {len(recipes)} · {len(anti)}</p>
  <h1 class="page-title">{e(t['decide_title'])}</h1>
  <p class="lede">{e(t['decide_lede'])}</p>
</header>
<div class="decide-grid">
  <aside class="start" id="start"><h2 class="eyebrow">{e(t['start_here'])}</h2>{start_html}</aside>
  <div class="scenarios" id="scenarios">
    <div class="scen-filter filter-row"><input type="search" class="find" data-find=".scen" data-find-group=".sgroup" data-find-open placeholder="{e(t['scenario_filter'].format(n=len(self.scen[lang])))}" aria-label="{e(t['scenario_filter'].format(n=len(self.scen[lang])))}"><span class="find-n" data-find-count aria-live="polite"></span></div>
    <nav class="toc-chips sg-chips" aria-label="{e(t['jump_group'])}">{group_chips}</nav>
    {''.join(groups)}
  </div>
</div>
<section class="band" id="recipes"><div class="band-head"><h2 class="band-title">{e(self.chapter(lang, 'recipes').title)}</h2>{recipes_note}</div>
<ol class="recipes">{''.join(self.recipe_card(lang, r) for r in recipes)}</ol></section>
<section class="band" id="antipicks"><div class="band-head"><h2 class="band-title">{e(self.chapter(lang, 'antipicks').title)}</h2>{anti_note}</div>
<ol class="antis">{''.join(self.anti_card(lang, a) for a in anti)}</ol></section>"""
        self.page(lang, "decide/", "decide", t["decide_title"], t["decide_lede"], body)

    # ------------------------------------------------------------- compare
    def compare(self, lang: str) -> None:
        t = self.t[lang]
        ch = self.chapter(lang, "compare")
        toc, secs = [], []
        intro = self.blocks_html(lang, ch.lead.blocks)
        for p in ch.parts:
            toc.append(f'<a href="#{p.id}">{e(p.emoji + " " if p.emoji else "")}{e(p.title)}</a>')
            secs.append(f'<section class="cmp-sec" id="{p.id}"><h2 class="part-title">{e(p.emoji + " " if p.emoji else "")}{e(p.title)}</h2>'
                        f'{self.blocks_html(lang, p.blocks, tid_prefix=p.id + "-", selectable=True)}</section>')
        body = f"""
<header class="page-head">
  <p class="kicker"><span class="rule" aria-hidden="true"></span>{sum(1 for p in ch.parts for b in p.blocks if b.kind == "table")} · {e(t['compare_pick'])}</p>
  <h1 class="page-title">{e(t['compare_title'])}</h1>
  <p class="lede">{e(t['compare_lede'])}</p>
  <div class="intro">{intro}</div>
</header>
<div class="filter-row"><input type="search" class="find" data-find=".cmp-sec" data-find-rows="tbody tr" placeholder="{e(t['filter_compare'])}" aria-label="{e(t['filter_compare'])}"><span class="find-n" data-find-count aria-live="polite"></span></div>
<nav class="toc-chips" aria-label="{e(t['in_this_chapter'])}">{''.join(toc)}</nav>
{''.join(secs)}"""
        self.page(lang, "compare/", "compare", t["compare_title"], t["compare_lede"], body)

    # ------------------------------------------------------------ timeline
    def timeline(self, lang: str) -> None:
        t = self.t[lang]
        evs = self.events[lang]
        by_month: dict[str, list[dict]] = {}
        for ev in evs:
            by_month.setdefault(ev["month"] or "undated", []).append(ev)
        order = sorted((m for m in by_month if m != "undated"), reverse=True) + (["undated"] if "undated" in by_month else [])
        cats: dict[str, str] = {}
        for ev in evs:
            if len({k for k, _ in ev["cats"]}) == len(ev["cats"]):
                for k, v in ev["cats"]:
                    cats.setdefault(k, v)
        scrub, secs = [], []
        for m in order:
            label = t["undated"] if m == "undated" else (
                f'{t["months_long"][int(m[5:7]) - 1]} {m[:4]}' if lang == "en" else f'{m[:4]}年{int(m[5:7])}月')
            short = t["undated"] if m == "undated" else t["months"][int(m[5:7]) - 1] + ("" if m.startswith("2026") else f" {m[2:4]}")
            scrub.append(f'<a href="#m-{m}">{e(short)}<span>{len(by_month[m])}</span></a>')
            rows = "".join(
                f'<li data-cat="{" ".join(k for k, _ in ev["cats"])}"><time{f" datetime={ev["date"]!r}" if ev["date"] else ""}>{e(ev["label"])}</time>'
                f'<div class="ev">{ev["html"]}</div><span class="ev-cat">{e(ev["cat"])}</span></li>'
                for ev in sorted(by_month[m], key=lambda v: v["date"], reverse=True))
            secs.append(f'<section class="month" id="m-{m}"><h2 class="month-title">{e(label)}</h2><ol class="chron">{rows}</ol></section>')
        chips = f'<button type="button" class="chip" data-tl-filter="" aria-pressed="true">{e(t["all"])}</button>'
        chips += "".join(f'<button type="button" class="chip" data-tl-filter="{k}" aria-pressed="false">{e(v)}</button>'
                         for k, v in sorted(cats.items(), key=lambda kv: kv[1]) if v)
        notable = self.chapter(lang, "notable")
        it = iter(self.entries_in(lang, notable.id))
        notable_html = self.blocks_html(lang, notable.lead.blocks, it) + "".join(
            self.blocks_html(lang, p.blocks, it) for p in notable.parts)
        body = f"""
<header class="page-head">
  <p class="kicker"><span class="rule" aria-hidden="true"></span>{len(evs)} {e(t['stat_events'])}</p>
  <h1 class="page-title">{e(t['timeline_title'])}</h1>
  <p class="lede">{e(t['timeline_lede'])}</p>
</header>
<nav class="scrubber" aria-label="{e(t['tape_title'])}"><div class="scrub-in">{''.join(scrub)}</div></nav>
<div class="filter-row"><input type="search" class="find" data-find=".chron li" data-find-group=".month" placeholder="{e(t['filter_timeline'])}" aria-label="{e(t['filter_timeline'])}"><span class="find-n" data-find-count aria-live="polite"></span></div>
<div class="chips tl-chips" role="group" aria-label="{e(t['category'])}">{chips}</div>
<div class="chronicle">{''.join(secs)}</div>
<section class="band" id="notable"><div class="band-head"><h2 class="band-title">{e(t['notable_title'])}</h2></div>
<div class="parts">{notable_html}</div></section>"""
        self.page(lang, "timeline/", "timeline", t["timeline_title"], t["timeline_lede"], body)

    # ----------------------------------------------------------- changelog
    def changelog(self, lang: str) -> None:
        t = self.t[lang]
        secs = []
        missing = 0
        for r, translated in self.rel[lang]:
            src = lang if translated else "en"
            missing += not translated
            badge = "" if translated else f'<span class="orig-en">{e(t["original_english"])}</span>'
            secs.append(f'<article class="release" id="{r.anchor}"{"" if translated or lang == "en" else " lang=en"}>'
                        f'<header><time datetime="{r.date}">{r.date}</time>{badge}'
                        f'<h2>{inline(r.title, self.linkers[src])}</h2></header>'
                        f'<div class="prose">{self.blocks_html(src, r.blocks)}</div></article>')
        note = f'<p class="note-en">{e(t["changelog_untranslated"].format(n=missing))}</p>' if missing and lang != "en" else ""
        body = f"""
<header class="page-head">
  <p class="kicker"><span class="rule" aria-hidden="true"></span>{len(self.releases)}</p>
  <h1 class="page-title">{e(t['changelog_title'])}</h1>
  <p class="lede">{e(t['changelog_lede'])}</p>{note}
</header>
<div class="filter-row"><input type="search" class="find" data-find=".release" placeholder="{e(t['filter_changelog'])}" aria-label="{e(t['filter_changelog'])}"><span class="find-n" data-find-count></span></div>
<div class="releases">{''.join(secs)}</div>"""
        self.page(lang, "changelog/", "changelog", t["changelog_title"], t["changelog_lede"], body)

    # --------------------------------------------------------------- about
    def about(self, lang: str) -> None:
        t = self.t[lang]
        b = self.base
        data_links = [
            (f"{b}api/v1/index.json", "api/v1/index.json"),
            (f"{b}api/v1/catalog.{lang}.json", f"api/v1/catalog.{lang}.json"),
            (f"{b}data/search.{lang}.json", f"data/search.{lang}.json"),
            (f"{b}{lang}/feed.xml", f"{lang}/feed.xml — {t['latest_additions']}"),
            (f"{b}feed.xml", f"feed.xml — {t['changelog_title']}"),
            (f"{b}llms.txt", "llms.txt"), (f"{b}sitemap.xml", "sitemap.xml"),
        ]
        dl = "".join(f'<li><a href="{h}"><code>{e(lbl)}</code></a></li>' for h, lbl in data_links)
        contrib = self.chapter(lang, "contributing")
        lic = self.chapter(lang, "license")
        body = f"""
<header class="page-head">
  <h1 class="page-title">{e(t['about_title'])}</h1>
  <p class="lede">{e(t['about_lede'])}</p>
</header>
<div class="about-grid">
  <section><h2 class="eyebrow">{e(t['about_how'])}</h2><p>{e(t['about_how_body'])}</p>
    <dl class="facts">
      <dt>{e(t['content_revised'])}</dt><dd>{self.revised}</dd>
      <dt>{e(t['built'])}</dt><dd>{self.built}</dd>
      <dt>Commit</dt><dd><a href="{REPO_URL}/commit/{self.sha}" target="_blank" rel="noopener"><code>{self.sha7}</code></a></dd>
      <dt>{e(t['stat_listings'])}</dt><dd>{self.n_listings()} · en = zh = ja ✓</dd>
    </dl></section>
  <section id="data"><h2 class="eyebrow">{e(t['about_data'])}</h2><p>{e(t['about_data_body'])}</p><ul class="data-links">{dl}</ul></section>
  <section><h2 class="eyebrow">{e(t['about_contribute'])}</h2><p>{e(t['about_contribute_body'])}</p>
    {self.blocks_html(lang, contrib.lead.blocks) if contrib else ''}{self.blocks_html(lang, lic.lead.blocks) if lic else ''}</section>
  <section><h2 class="eyebrow">{e(t['status_legend'])}</h2>{self.legend(lang)}</section>
</div>"""
        self.page(lang, "about/", "about", t["about_title"], t["about_lede"], body)

    # ---------------------------------------------------------- data files
    def search_data(self, lang: str) -> dict:
        chapters = [[cid, i, next(c for c in self.chapters[lang] if c.id == cid).emoji, self.ch_title(lang, cid)]
                    for i, cid in enumerate(self.ch_ids, 1)]
        chapters.append(["notable-agent-projects-of-2026", 0, "🌟", self.chapter(lang, "notable").title])
        cpos = {c[0]: i for i, c in enumerate(chapters)}
        secs = {}
        for ch in self.chapters[lang]:
            for p in ch.parts:
                secs[(ch.id, p.id)] = p.title
        entries = []
        for x in self.cat.entries[lang]:
            m = self.meta.get((x.repo or "").lower(), {})
            entries.append([
                x.id, plain(x.label), x.url, cpos.get(x.chapter, 0), secs.get((x.chapter, x.section), ""),
                " ".join(x.tags + (["archived"] if m.get("archived") and "archived" not in x.tags else [])),
                x.date_label, inline(x.rest, self.linkers[lang]), x.num,
                [m.get("stars"), m.get("pushed"), m.get("license"), m.get("language"), m.get("archived")] if m else None,
                x.repo, x.chapter, x.date,
            ])
        refs = {k: [[sid, title] for sid, title in v] for k, v in self.refs[lang].items()}
        return {
            "v": self.sha7, "chapters": chapters, "entries": entries,
            "scenarios": [[s["id"], s["prompt"], s["text"], s["group"]] for s in self.scen[lang]],
            "events": [[ev["month"], ev["label"], plain(re.sub(r"<[^>]+>", "", ev["html"])), ev["cat"]]
                       for ev in self.events[lang]],
            "refs": refs,
            "tables": self.compare_tables(lang),
        }

    def compare_tables(self, lang: str) -> list:
        """[tid, title, emoji, headers, [[entry_id, [cell html...]], ...]] — ids match the Compare page."""
        if lang in self.tables:
            return self.tables[lang]
        out = []
        ch = self.chapter(lang, "compare")
        link = self.linkers[lang]
        for p in ch.parts if ch else []:
            n = 0
            for b in p.blocks:
                if b.kind != "table" or not b.rows:
                    continue
                n += 1
                head, *body = b.rows
                rows = [[self.entry_for(lang, r[0]) if r else "", [self._xref(lang, inline(c, link)) for c in r]] for r in body]
                out.append([f"{p.id}-{n}", p.title, p.emoji, [plain(c) for c in head], rows])
        self.tables[lang] = out
        return out

    def write_json(self, rel: str, obj) -> None:
        p = self.out / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(obj, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    def api(self, lang: str) -> None:
        chapters = []
        for i, cid in enumerate(self.ch_ids, 1):
            chapters.append({"id": cid, "number": i, "title": self.ch_title(lang, cid),
                             "url": self.abs(self.url(lang, f"c/{cid}/"))})
        entries = []
        for x in self.cat.entries[lang]:
            m = self.meta.get((x.repo or "").lower())
            entries.append({"id": x.id, "name": plain(x.label), "url": x.url, "chapter": x.chapter,
                            "section": x.section, "tags": x.tags, "date": x.date, "date_label": x.date_label or None,
                            "description": plain(x.rest), "github": ({"repo": x.repo, **m} if m else None),
                            "permalink": self.abs(self.url(lang, f"c/{x.chapter}/") if not x.chapter.startswith("notable")
                                                  else self.url(lang, "timeline/")) + f"#{x.id}"})
        self.write_json(f"api/v1/catalog.{lang}.json", {
            "language": HTML_LANG[lang], "edition": {"revised": self.revised, "built": self.built, "commit": self.sha},
            "chapters": chapters, "entries": entries,
            "scenarios": [{"id": s["id"], "prompt": s["prompt"], "answer": plain(s["answer"].lstrip("→ "))}
                          for s in self.scen[lang]],
        })

    def feeds(self) -> None:
        now = self.built.replace("Z", ":00Z")
        # changelog feed (English source)
        items = []
        for r in self.releases[:25]:
            link = self.abs(self.url("en", "changelog/")) + f"#{r.anchor}"
            content = self.blocks_html("en", r.blocks)
            items.append(f"<entry><title>{xml_escape(r.date + ' — ' + plain(r.title))}</title>"
                         f'<link href="{link}"/><id>{link}</id><updated>{r.date}T00:00:00Z</updated>'
                         f'<content type="html">{xml_escape(content)}</content></entry>')
        self._atom("feed.xml", f"{self.t['en']['site_name']} {self.t['en']['site_year']} — {self.t['en']['changelog_title']}",
                   self.abs(self.url("en", "changelog/")), now, items)
        for lang in LANGS:
            t = self.t[lang]
            fresh = sorted((x for x in self.cat.entries[lang] if x.date and len(x.date) == 10),
                           key=lambda x: x.date, reverse=True)[:50]
            items = []
            for x in fresh:
                link = self.abs(self.url(lang, f"c/{x.chapter}/" if x.num else "timeline/")) + f"#{x.id}"
                items.append(f"<entry><title>{xml_escape(plain(x.label))}</title><link href=\"{link}\"/>"
                             f"<id>{link}</id><updated>{x.date}T00:00:00Z</updated>"
                             f"<summary>{xml_escape(plain(x.rest)[:400])}</summary></entry>")
            self._atom(f"{lang}/feed.xml", f"{t['site_name']} {t['site_year']} — {t['latest_additions']}",
                       self.abs(self.url(lang)), now, items)

    def _atom(self, rel: str, title: str, link: str, updated: str, items: list[str]) -> None:
        p = self.out / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text('<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">'
                     f"<title>{xml_escape(title)}</title><link href=\"{link}\"/><id>{link}</id>"
                     f"<updated>{updated}</updated><author><name>Awesome AI Agents</name></author>"
                     + "".join(items) + "</feed>\n", encoding="utf-8")

    def root_files(self) -> None:
        b = self.base
        langs_js = json.dumps(LANGS)
        en_brand = f"{self.t['en']['site_name']} {self.t['en']['site_year']}"
        root = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(en_brand)} · {e(self.t['zh']['site_name'])} · {e(self.t['ja']['site_name'])}</title>
<meta name="description" content="{e(self.t['en']['site_desc'])}">
<link rel="canonical" href="{self.abs(self.url('en'))}">
{''.join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{self.abs(self.url(l))}">' for l in LANGS)}
<link rel="icon" href="{b}icon.svg" type="image/svg+xml">
<meta property="og:image" content="{self.abs(b + 'og/home.en.png')}">
<script>(function(){{var L={langs_js},p=null;try{{p=localStorage.getItem('almanac-lang')}}catch(_){{}}
if(L.indexOf(p)<0){{var n=(navigator.languages||[navigator.language||'en']);p='en';for(var i=0;i<n.length;i++){{var c=(n[i]||'').toLowerCase();
if(c.indexOf('zh')===0){{p='zh';break}}if(c.indexOf('ja')===0){{p='ja';break}}if(c.indexOf('en')===0){{p='en';break}}}}}}
location.replace('{b}'+p+'/'+location.search+location.hash)}})()</script>
<style>body{{font:16px/1.6 system-ui,sans-serif;background:#F6F3EC;color:#171614;display:grid;place-items:center;min-height:100vh;margin:0}}a{{color:#C8432B;margin:0 .6em}}</style>
</head><body><p><a href="{b}en/">English</a><a href="{b}zh/">中文</a><a href="{b}ja/">日本語</a></p></body></html>"""
        (self.out / "index.html").write_text(root, encoding="utf-8")

        nf_t = {l: self.t[l] for l in LANGS}
        notfound = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 · {e(en_brand)}</title><meta name="robots" content="noindex">
<link rel="icon" href="{b}icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{b}assets/app.css?v={self.sha7}">
<script>try{{var m=localStorage.getItem('almanac-theme');if(m)document.documentElement.dataset.theme=m}}catch(_){{}}</script>
</head><body class="nf" data-base="{b}">
<main class="nf-main">
  <span class="seal big" aria-hidden="true">鑑</span>
  <p class="nf-code">404</p>
  {''.join(f'<section lang="{HTML_LANG[l]}"><h1>{e(nf_t[l]["notfound_title"])}</h1><p>{e(nf_t[l]["notfound_body"])} <a href="{b}{l}/">{e(nf_t[l]["site_name"])}</a></p></section>' for l in LANGS)}
</main>
<script>(function(){{var b='{b}',p=location.pathname;if(p.indexOf(b)!==0||p===b+'404.html')return;var r=p.slice(b.length).split('/');
var L={langs_js};if(L.indexOf(r[0])<0&&r[0]){{location.replace(b+'en/'+r.join('/')+location.search+location.hash);return}}
if(r[1]==='c'&&r[2]){{location.replace(b+r[0]+'/?q='+encodeURIComponent(r[2].replace(/-/g,' ')));}}}})()</script>
</body></html>"""
        (self.out / "404.html").write_text(notfound, encoding="utf-8")

        urls = []
        for lang, route in self.pages:
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{HTML_LANG[l]}" href="{self.abs(self.url(l, route))}"/>'
                           for l in LANGS)
            urls.append(f"<url><loc>{self.abs(self.url(lang, route))}</loc><lastmod>{self.revised}</lastmod>{alts}</url>")
        (self.out / "sitemap.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">' + "".join(urls) + "</urlset>\n", encoding="utf-8")
        (self.out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {self.abs(b + 'sitemap.xml')}\n",
                                             encoding="utf-8")
        self.write_json("edition.json", {"commit": self.sha, "revised": self.revised, "built": self.built})
        self.write_json("api/v1/index.json", {
            "name": en_brand, "source": REPO_URL, "edition": {"revised": self.revised, "built": self.built,
                                                              "commit": self.sha},
            "languages": {l: {"catalog": self.abs(f"{b}api/v1/catalog.{l}.json"), "site": self.abs(self.url(l)),
                              "feed": self.abs(f"{b}{l}/feed.xml")} for l in LANGS},
            "counts": {"listings": self.n_listings(), "chapters": len(self.ch_ids),
                       "scenarios": len(self.scen["en"]), "events": len(self.events["en"])},
        })
        llms = [f"# {en_brand} (Awesome AI Agents)", "",
                f"> {self.t['en']['site_desc']}", "",
                f"Edition: content revised {self.revised}, built {self.built}, commit {self.sha7}.", "",
                "## Machine-readable data", ""]
        for l in LANGS:
            llms.append(f"- [{self.t[l]['lang_name']} catalogue JSON]({self.abs(f'{b}api/v1/catalog.{l}.json')})")
        llms += ["", "## Chapters", ""]
        for i, cid in enumerate(self.ch_ids, 1):
            llms.append(f"- [{i:02d} {self.ch_title('en', cid)}]({self.abs(self.url('en', f'c/{cid}/'))}): "
                        f"{self.chapter_blurbs('en').get(cid, '')}")
        llms += ["", "## Guides", "",
                 f"- [Decision Desk — scenarios, stack recipes, anti-picks]({self.abs(self.url('en', 'decide/'))})",
                 f"- [Comparison tables]({self.abs(self.url('en', 'compare/'))})",
                 f"- [2026 Chronicle]({self.abs(self.url('en', 'timeline/'))})",
                 f"- [Revisions]({self.abs(self.url('en', 'changelog/'))})", ""]
        (self.out / "llms.txt").write_text("\n".join(llms), encoding="utf-8")
        manifest = {"name": en_brand, "short_name": "Almanac", "start_url": f"{b}",
                    "scope": b, "display": "standalone", "background_color": "#F6F3EC", "theme_color": "#C8432B",
                    "icons": [{"src": f"{b}icon.svg", "sizes": "any", "type": "image/svg+xml"},
                              {"src": f"{b}icon-512.png", "sizes": "512x512", "type": "image/png"}]}
        self.write_json("manifest.webmanifest", manifest)
        (self.out / ".nojekyll").write_text("", encoding="utf-8")

    # ---------------------------------------------------------------- run
    def verify(self) -> None:
        """Rendered output must contain every catalogue listing exactly once per language."""
        for lang in LANGS:
            seen: dict[str, int] = {}
            for path in (self.out / lang).rglob("index.html"):
                if "/changelog/" in path.as_posix():
                    continue
                for m in re.finditer(r'<li class="entry" id="([^"]+)"', path.read_text(encoding="utf-8")):
                    seen[m.group(1)] = seen.get(m.group(1), 0) + 1
            want = {x.id for x in self.cat.entries[lang]}
            missing = want - set(seen)
            dup = [k for k, v in seen.items() if v > 1]
            if missing or dup:
                raise SystemExit(f"{lang}: rendered output lost {len(missing)} and duplicated {len(dup)} entries: "
                                 f"{sorted(missing)[:5]} {dup[:5]}")
            if len(self.scen[lang]) != len(self.scen["en"]) or len(self.events[lang]) != len(self.events["en"]):
                raise SystemExit(f"{lang}: scenario/event counts differ from English")

    def run(self) -> None:
        marker = self.out / ".almanac-build"
        if self.out.exists() and any(self.out.iterdir()):
            if not marker.exists():
                raise SystemExit(f"Refusing to overwrite {self.out}: it is not empty and was not created by this "
                                 "builder. Choose an empty or new --out directory.")
            shutil.rmtree(self.out)
        self.out.mkdir(parents=True, exist_ok=True)
        marker.write_text("Generated by site/build.py; safe to delete.\n", encoding="utf-8")
        shutil.copytree(SITE_DIR / "static", self.out, dirs_exist_ok=True)
        for lang in LANGS:
            self.home(lang)
            for i, cid in enumerate(self.ch_ids, 1):
                self.chapter_page(lang, i, cid)
            self.decide(lang)
            self.compare(lang)
            self.timeline(lang)
            self.changelog(lang)
            self.about(lang)
        for lang in LANGS:  # after pages so cross-references are complete
            self.write_json(f"data/search.{lang}.json", self.search_data(lang))
            self.api(lang)
        self.feeds()
        self.root_files()
        self.verify()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(ROOT / "_site"))
    ap.add_argument("--base", default=os.environ.get("ALMANAC_BASE", "/awesome-ai-agents/"))
    ap.add_argument("--site-url", default=os.environ.get("ALMANAC_ORIGIN", "https://zijian-ni.github.io"))
    ap.add_argument("--meta", help="read GitHub metadata from this JSON file instead of the API")
    ap.add_argument("--save-meta", help="write fetched GitHub metadata to this JSON file")
    args = ap.parse_args()
    base = "/" + args.base.strip("/") + "/" if args.base.strip("/") else "/"

    meta: dict[str, dict] = {}
    if args.meta and Path(args.meta).exists():
        meta = json.loads(Path(args.meta).read_text(encoding="utf-8"))
    elif os.environ.get("GITHUB_TOKEN"):
        cat = build_catalogue()
        repos = {x.repo for x in cat.entries["en"] if x.repo} | {REPO}
        print(f"Fetching GitHub metadata for {len(repos)} repositories…")
        meta = fetch_github_meta(sorted(repos), os.environ["GITHUB_TOKEN"])
        print(f"  got {len(meta)}")
    if args.save_meta and meta:
        Path(args.save_meta).write_text(json.dumps(meta, indent=0), encoding="utf-8")

    site = Site(Path(args.out), base, args.site_url, meta)
    site.run()
    n_files = sum(1 for _ in Path(args.out).rglob("*") if _.is_file())
    size = sum(p.stat().st_size for p in Path(args.out).rglob("*") if p.is_file())
    print(f"Built {len(site.pages)} pages, {n_files} files, {size / 1e6:.1f} MB → {args.out} (base {base})")


if __name__ == "__main__":
    main()
