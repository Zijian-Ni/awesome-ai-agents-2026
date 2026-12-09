#!/usr/bin/env python3
"""Real-browser smoke test for the built site (phone and desktop viewports).

    python site/smoke_test.py _site                # base path read from _site/edition.json
    python site/smoke_test.py _site --base /awesome-ai-agents-2026/

Needs `pip install playwright` and `python -m playwright install chromium`.
Exercises what static tests cannot see: stacking, sticky headers, the mobile
menu, search, the entry drawer, filters, compare sheet, horizontal overflow
and JavaScript errors. Exit code 1 on any failure, so CI blocks the deploy.
"""
from __future__ import annotations

import argparse
import contextlib
import functools
import http.server
import socketserver
import sys
import tempfile
import threading
from pathlib import Path

PHONE = {"width": 380, "height": 760}
NARROW = {"width": 320, "height": 800}
DESKTOP = {"width": 1440, "height": 900}


def serve(root: Path, base: str) -> tuple[socketserver.TCPServer, str]:
    """Serve `root` mounted at `base`, like GitHub Pages does for a project site."""
    mount = Path(tempfile.mkdtemp())
    target = mount / base.strip("/") if base.strip("/") else mount
    target.parent.mkdir(parents=True, exist_ok=True)
    if target != mount:
        try:
            target.symlink_to(root.resolve(), target_is_directory=True)
        except OSError:  # Windows without symlink rights
            import shutil
            shutil.copytree(root, target)
    else:
        mount = root
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

    handler = functools.partial(Quiet, directory=str(mount))
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    httpd.daemon_threads = True
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, f"http://127.0.0.1:{httpd.server_address[1]}{base}"


class Smoke:
    def __init__(self, browser, root_url: str):
        self.browser, self.root = browser, root_url
        self.failures: list[str] = []
        self.chapters: list[str] = []
        self.translated: dict[str, bool] = {}
        self.passed = 0

    def check(self, name: str, ok: bool, detail: str = "") -> None:
        if ok:
            self.passed += 1
        else:
            self.failures.append(f"{name}: {detail}")
            print(f"  ✗ {name} {detail}")

    def page(self, path: str, viewport: dict, dark: bool = False):
        ctx = self.browser.new_context(viewport=viewport, color_scheme="dark" if dark else "light",
                                       is_mobile=viewport["width"] <= 380, has_touch=viewport["width"] <= 380)
        # live GitHub calls are decoration; keep the test hermetic
        ctx.route("https://api.github.com/**", lambda r: r.fulfill(json={}))
        ctx.route("https://fonts.googleapis.com/**", lambda r: r.fulfill(status=200, body="", content_type="text/css"))
        page = ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        page.goto(self.root + path, wait_until="load")
        page.wait_for_timeout(250)
        return ctx, page, errors

    @contextlib.contextmanager
    def scenario(self, path: str, viewport: dict, dark: bool = False):
        """A fresh page; a crash inside counts as a failure instead of aborting the run."""
        ctx, page, errors = self.page(path, viewport, dark)
        try:
            yield page, errors
        except Exception as exc:  # noqa: BLE001 - report and continue
            self.check(f"{path} @{viewport['width']}px", False, "crashed: " + str(exc).splitlines()[0])
        finally:
            ctx.close()

    def no_overflow(self, name: str, page) -> None:
        sw, cw = page.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
        self.check(f"{name}: no horizontal overflow", sw <= cw, f"scrollWidth {sw} > {cw}")

    def topmost_inside(self, page, container: str, x: int, y: int) -> bool:
        return page.evaluate("([sel,x,y]) => document.querySelector(sel).contains(document.elementFromPoint(x,y))",
                             [container, x, y])

    def run(self) -> None:
        pages = [f"{l}/{r}" for l in ("en", "zh", "ja") for r in
                 ["", "decide/", "compare/", "timeline/", "changelog/", "about/", *(f"c/{c}/" for c in self.chapters)]]
        for path in pages:  # every page, every language, phone width
            with self.scenario(path, PHONE) as (page, errors):
                self.no_overflow(f"phone {path}", page)
                self.check(f"phone {path}: no JS errors", not errors, "; ".join(errors))

        for path in ("en/", "ja/about/"):
            with self.scenario(path, NARROW) as (page, _):
                self.no_overflow(f"320px {path}", page)
                self.check(f"320px {path}: legend fits its container", page.locator(".legend").evaluate(
                    "e => e.scrollWidth <= e.clientWidth"))

        with self.scenario("ja/", {"width": 561, "height": 800}) as (page, _):
            self.check("Japanese masthead: tools fit when the brand name reappears",
                       page.locator(".mast-tools").evaluate("e => e.getBoundingClientRect().right <= innerWidth"))
        with self.scenario("404.html", NARROW, True) as (page, errors):
            self.check("404: standalone page renders all three language links", page.locator(".nf-main a").count() == 3)
            self.check("404: no browser errors", not errors, "; ".join(errors))

        # mobile menu: opens above content, closes on outside tap and Escape
        for home, dark in (("zh/", False), ("en/", True), ("ja/", False)):
            with self.scenario(home, PHONE, dark) as (page, _):
                page.click("[data-menu]")
                box = page.locator("#mast-nav").bounding_box()
                self.check(f"menu ({'dark' if dark else 'light'}): visible", bool(box and box["height"] > 100), str(box))
                if box:
                    self.check(f"menu ({'dark' if dark else 'light'}): drawn above page content",
                               self.topmost_inside(page, "#mast-nav", 150, int(box["y"] + box["height"] / 2)))
                bg = page.evaluate("getComputedStyle(document.querySelector('#mast-nav')).backgroundColor")
                self.check("menu: opaque background", "rgba" not in bg or bg.endswith(", 1)"), bg)
                # tap a page link below the menu: it must only dismiss the menu, not navigate
                below = int(box["y"] + box["height"]) + 8 if box else 400
                link = page.evaluate("""y => { const a = [...document.querySelectorAll('main a')].find(a => {
                    const r = a.getBoundingClientRect(); return r.top > y && r.bottom < innerHeight && r.width > 20; });
                    if (!a) return null; const r = a.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }""", below)
                before = page.url
                if link:
                    page.mouse.click(link[0], link[1])
                else:
                    page.mouse.click(150, PHONE["height"] - 10)
                page.wait_for_timeout(300)
                self.check("menu: outside tap does not follow the link underneath", page.url == before and link is not None,
                           f"{before} -> {page.url}, link={link}")
                self.check("menu: outside tap closes", not page.evaluate(
                    "document.querySelector('#mast-nav').classList.contains('open')"))
                page.click("[data-menu]")
                page.keyboard.press("Escape")
                self.check("menu: Escape closes", not page.evaluate(
                    "document.querySelector('#mast-nav').classList.contains('open')"))
                page.click("[data-menu]")
                page.locator("#mast-nav a").last.click()
                page.wait_for_load_state("load")
                self.check("menu: a menu link navigates", page.url != self.root + home, page.url)

        # sticky masthead and sub-navigation stay on top while scrolling
        for vp, label in ((PHONE, "phone"), (DESKTOP, "desktop")):
            with self.scenario("zh/c/coding-agents/", vp) as (page, _):
                page.mouse.wheel(0, 2500)
                page.wait_for_timeout(300)
                top = page.evaluate("document.querySelector('.mast').getBoundingClientRect().top")
                self.check(f"{label}: masthead sticks", abs(top) < 1, f"top={top}")
                self.check(f"{label}: masthead above content", self.topmost_inside(page, ".mast", 20, 20))
                sub = page.evaluate("document.querySelector('.subnav').getBoundingClientRect().top")
                mast = page.evaluate("document.querySelector('.mast').getBoundingClientRect().bottom")
                self.check(f"{label}: sub-navigation sticks under masthead", abs(sub - mast) <= 2, f"{sub} vs {mast}")
                if vp is DESKTOP:
                    tabs = page.locator(".thumb a")
                    self.check("thumb index: all chapter tabs fit against the right edge",
                               tabs.count() == len(self.chapters) and tabs.evaluate_all(
                                   """a => a.every(e => { const r = e.getBoundingClientRect();
                                       return r.right === document.documentElement.clientWidth && r.top >= 0 && r.bottom <= innerHeight; })"""))

        # search palette with a CJK query
        with self.scenario("zh/", PHONE) as (page, errors):
            page.click(".mast [data-search]")
            page.fill("[data-pal-input]", "语音")
            page.wait_for_selector(".pal-list li[data-i]", timeout=5000)
            n = page.locator(".pal-list li[data-i]").count()
            self.check("palette: CJK query returns results", n > 0, str(n))
            box = page.locator("[data-palette]").bounding_box()
            self.check("palette: fills the phone screen", bool(box and box["width"] >= PHONE["width"] - 1), str(box))
            page.keyboard.press("Escape")

        # entry drawer: bottom sheet on phone, Back closes it
        with self.scenario("en/c/agent-memory/", PHONE) as (page, errors):
            page.locator(".e-open").first.click()
            page.wait_for_selector("[data-drawer][open]")
            page.wait_for_timeout(300)
            box = page.locator("[data-drawer]").bounding_box()
            self.check("drawer: bottom sheet", bool(box and abs(box["y"] + box["height"] - PHONE["height"]) < 2), str(box))
            self.check("drawer: ?item= in URL", "item=" in page.url, page.url)
            page.go_back()
            page.wait_for_timeout(400)
            self.check("drawer: Back closes it", not page.evaluate("document.querySelector('[data-drawer]').open"))
            self.check("drawer: Back stays on the chapter", "/c/agent-memory/" in page.url, page.url)
            self.check("drawer: no JS errors", not errors, "; ".join(errors))

        # status filter
        with self.scenario("en/c/agent-memory/", PHONE) as (page, _):
            chip = page.locator("[data-filter]:not([data-filter=''])").first
            key = chip.get_attribute("data-filter")
            chip.click()
            shown = page.evaluate("[...document.querySelectorAll('.entry')].filter(e => e.offsetParent !== null).length")
            tagged = page.evaluate("k => [...document.querySelectorAll('.entry')].filter(e => (' '+e.dataset.tags+' ').includes(' '+k+' ')).length", key)
            self.check("filter: shows exactly the tagged entries", shown == tagged and shown > 0, f"{shown} vs {tagged}")

        # compare: up to five rows -> side-by-side sheet inside the viewport; a sixth is refused
        for vp, label in ((NARROW, "320px"), (DESKTOP, "desktop")):
            with self.scenario("en/compare/", vp) as (page, _):
                if vp is NARROW:
                    self.check("compare: sortable headings have phone-sized hit areas", page.locator(".cmp [data-sort]").evaluate_all(
                        "heads => heads.every(h => h.offsetHeight >= 40 && h.offsetWidth >= 40)"))
                boxes = page.locator("table.cmp").first.locator("input[type=checkbox]")
                n = min(6, boxes.count())
                for i in range(n):
                    boxes.nth(i).evaluate("e => e.scrollIntoView({block: 'center'})")
                    boxes.nth(i).click()
                tray = page.locator(".cmp-tray li").count()
                self.check(f"compare {label}: tray holds at most five", tray == min(5, n), f"{tray} of {n} clicked")
                bar = page.locator("[data-cmp-bar]").bounding_box()
                self.check(f"compare {label}: bar inside viewport",
                           bool(bar and bar["x"] >= 0 and bar["x"] + bar["width"] <= vp["width"] and bar["y"] + bar["height"] <= vp["height"]), str(bar))
                page.click("[data-cmp-go]")
                page.wait_for_selector("table.cx")
                cols = page.locator("table.cx thead th").count()
                self.check(f"compare {label}: one column per item", cols == tray, f"{cols} vs {tray}")
                sheet = page.locator("[data-cmp-sheet]").bounding_box()
                self.check(f"compare {label}: sheet inside viewport", bool(sheet and sheet["x"] >= 0 and sheet["x"] + sheet["width"] <= vp["width"]), str(sheet))
                self.check(f"compare {label}: labels stay in view at the last column", page.locator(".cx-wrap").evaluate(
                    """e => { e.scrollLeft = e.scrollWidth;
                        return Math.abs(e.querySelector('.corner').getBoundingClientRect().left - e.getBoundingClientRect().left) < 2; }"""))
                before = page.evaluate("[...document.querySelectorAll('table.cx tbody tr')].filter(r => r.offsetParent).length")
                page.check("[data-cmp-only]")
                after = page.evaluate("[...document.querySelectorAll('table.cx tbody tr')].filter(r => r.offsetParent).length")
                self.check(f"compare {label}: 'only differences' hides rows", 0 < after <= before, f"{before} -> {after}")
                page.locator("table.cx [data-cmp-rm]").first.click()
                self.check(f"compare {label}: remove from sheet", page.locator("table.cx thead th").count() == tray - 1)
                self.check(f"compare {label}: removing a column keeps the filter and keyboard position",
                           page.is_checked("[data-cmp-only]") and page.evaluate("document.activeElement.matches('.cx [data-cmp-rm]')"))
                page.keyboard.press("Escape")
                self.check(f"compare {label}: Escape closes sheet", not page.is_visible("[data-cmp-sheet]"))
                if vp is NARROW:
                    page.click("[data-cmp-go]")
                    for _column in range(tray - 1):
                        remove = page.locator("table.cx [data-cmp-rm]").first
                        remove.focus()
                        page.keyboard.press("Enter")
                    page.wait_for_selector("[data-cmp-sheet]", state="hidden")
                    self.check("compare: removing the last item returns focus to the page",
                               page.evaluate("document.activeElement.matches('table.cmp input:focus-visible')"))

        with self.scenario("en/", NARROW, True) as (page, _):
            page.keyboard.press("/")
            page.fill("[data-pal-input]", "a" * 180)
            page.wait_for_selector(".pal-empty")
            help_btn = page.locator("[data-pal-help]")
            self.check("palette: long query keeps help on screen", help_btn.evaluate(
                "e => e.getBoundingClientRect().right <= document.documentElement.clientWidth"))
            help_btn.click()
            example = page.locator(".pal-help dt button").first
            example.focus()
            page.keyboard.press("Enter")
            self.check("palette: keyboard activates syntax example",
                       bool(page.input_value("[data-pal-input]")) and not page.is_visible("[data-pal-help-body]"))
            page.click("[data-pal-close]")
            self.check("palette: touch close", not page.is_visible("[data-palette]"))

        # the tray follows the reader: add from a chapter's drawer, still there on another page
        with self.scenario("en/c/coding-agents/", PHONE) as (page, errors):
            page.locator(".e-open").first.click()
            page.wait_for_selector("[data-drawer][open]")
            page.click("[data-cmp-add]")
            self.check("tray: drawer adds to compare", page.get_attribute("[data-cmp-add]", "aria-pressed") == "true")
            page.keyboard.press("Escape")
            page.goto(self.root + "en/c/agent-memory/")
            page.wait_for_timeout(300)
            self.check("tray: persists across pages", page.locator(".cmp-tray li").count() == 1)
            self.no_overflow("tray visible", page)
            self.check("tray: no JS errors", not errors, "; ".join(errors))

        # fuzzy + advanced search
        with self.scenario("en/", DESKTOP) as (page, errors):
            page.click(".mast [data-search]")
            names = page.evaluate("fetch(document.body.dataset.base + 'data/search.en.json').then(r => r.json()).then(d => d.entries.map(e => e[1]))")
            def top(q, k=10):
                page.fill("[data-pal-input]", q)
                page.wait_for_timeout(200)
                return page.eval_on_selector_all(".pal-list li[data-i] .pal-title", f"els => els.slice(0,{k}).map(e => e.textContent)")
            if any(n.lower().startswith("seedance") for n in names):
                self.check("search: 'sd' finds Seedance in the top 10", any("Seedance" in t for t in top("sd")))
            self.check("search: typo 'cluade' finds Claude first", (top("cluade", 1) or [""])[0].startswith("Claude"))
            page.fill("[data-pal-input]", "is:new")
            page.wait_for_timeout(200)
            ok = page.evaluate("[...document.querySelectorAll('.pal-list li[data-i]')].slice(0,20).every(li => li.querySelector('.s-new'))")
            self.check("search: is:new returns only new listings", ok)
            page.fill("[data-pal-input]", "type:table vector")
            page.wait_for_timeout(200)
            sel = page.get_attribute(".pal-tabs [aria-selected=true]", "data-k")
            self.check("search: type:table selects the table tab", sel == "table", str(sel))
            page.fill("[data-pal-input]", "")
            page.click("[data-pal-help]")
            self.check("search: syntax help opens", page.is_visible("[data-pal-help-body]"))
            self.check("search: no JS errors", not errors, "; ".join(errors))

        # on-page filter + sort (chapter), filter (decision desk, chronicle, revisions)
        with self.scenario("en/c/agent-frameworks/", PHONE) as (page, _):
            total = page.locator(".entry").count()
            page.fill("input[data-find]", "zzzzqqqq")
            page.wait_for_timeout(250)
            vis = page.evaluate("[...document.querySelectorAll('.entry')].filter(e => e.offsetParent).length")
            self.check("chapter filter: nonsense hides everything", vis == 0, str(vis))
            page.fill("input[data-find]", "")
            page.wait_for_timeout(250)
            vis = page.evaluate("[...document.querySelectorAll('.entry')].filter(e => e.offsetParent).length")
            self.check("chapter filter: clearing restores all", vis == total, f"{vis}/{total}")
            page.select_option("[data-sort-entries]", "stars")
            st = page.evaluate("[...document.querySelectorAll('.ledger')][0] ? [...document.querySelectorAll('.ledger')[0].querySelectorAll(':scope > li.entry')].map(e => +e.dataset.stars || 0) : []")
            self.check("chapter sort: most stars first", st == sorted(st, reverse=True), str(st[:8]))
        for path in ("en/decide/", "zh/timeline/", "ja/changelog/"):
            with self.scenario(path, PHONE) as (page, errors):
                if path == "en/decide/":
                    page.locator(".sg-chips a").last.click()
                    page.wait_for_function("""() => location.hash &&
                        document.getElementById(location.hash.slice(1)).getBoundingClientRect().top < innerHeight / 2""")
                    self.check("decision desk: group heading clears the sticky filter", page.evaluate(
                        """() => document.getElementById(location.hash.slice(1)).getBoundingClientRect().top >=
                            document.querySelector('.scen-filter').getBoundingClientRect().bottom"""))
                page.fill("input[data-find]", "zzzzqqqq")
                page.wait_for_timeout(250)
                sel = page.get_attribute("input[data-find]", "data-find")
                vis = page.evaluate("s => [...document.querySelectorAll(s)].filter(e => e.offsetParent).length", sel)
                self.check(f"{path}: filter hides non-matches", vis == 0, str(vis))
                self.check(f"{path}: no JS errors", not errors, "; ".join(errors))

        # revisions are shown in the reader's language when a translation exists
        for lang in ("zh", "ja"):
            with self.scenario(f"{lang}/changelog/", DESKTOP) as (page, _):
                total = page.locator(".release").count()
                orig = page.locator(".release .orig-en").count()
                self.check(f"{lang} revisions: rendered", total > 0)
                if self.translated.get(lang):
                    self.check(f"{lang} revisions: translated", orig < total * 0.2, f"{orig}/{total} still English")

        # language switch keeps the page
        with self.scenario("en/decide/", DESKTOP) as (page, _):
            page.click(".lang-switch a[hreflang=ja]")
            page.wait_for_load_state("load")
            self.check("language switch keeps the route", page.url.endswith("/ja/decide/"), page.url)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("site", nargs="?", default="_site")
    ap.add_argument("--base", help="URL path the site is served under (default: from the build)")
    args = ap.parse_args()
    root = Path(args.site)
    base = args.base
    if not base:
        html = (root / "en" / "index.html").read_text(encoding="utf-8")
        import re
        base = re.search(r'data-base="([^"]*)"', html).group(1)
    base = "/" + base.strip("/") + "/" if base.strip("/") else "/"
    from playwright.sync_api import sync_playwright

    httpd, url = serve(root, base)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        smoke = Smoke(browser, url)
        smoke.chapters = sorted(p.name for p in (root / "en" / "c").iterdir() if p.is_dir())
        repo = Path(__file__).resolve().parent.parent
        smoke.translated = {"zh": (repo / "CHANGELOG.zh-CN.md").exists(), "ja": (repo / "CHANGELOG.ja.md").exists()}
        try:
            smoke.run()
        finally:
            browser.close()
            httpd.shutdown()
    print(f"smoke: {smoke.passed} passed, {len(smoke.failures)} failed")
    if smoke.failures:
        print("\n".join(" - " + f for f in smoke.failures))
        sys.exit(1)


if __name__ == "__main__":
    main()
