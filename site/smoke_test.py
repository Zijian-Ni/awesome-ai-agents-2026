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
        self.passed = 0

    def check(self, name: str, ok: bool, detail: str = "") -> None:
        if ok:
            self.passed += 1
        else:
            self.failures.append(f"{name}: {detail}")
            print(f"  ✗ {name} {detail}")

    def page(self, path: str, viewport: dict, dark: bool = False):
        ctx = self.browser.new_context(viewport=viewport, color_scheme="dark" if dark else "light",
                                       is_mobile=viewport is PHONE, has_touch=viewport is PHONE)
        # live GitHub calls are decoration; keep the test hermetic
        ctx.route("https://api.github.com/**", lambda r: r.fulfill(status=503, body=""))
        ctx.route("https://fonts.googleapis.com/**", lambda r: r.fulfill(status=200, body="", content_type="text/css"))
        page = ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda e: errors.append(str(e)))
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
        pages = ["en/", "zh/", "ja/", "en/c/agent-frameworks/", "zh/c/coding-agents/", "ja/decide/",
                 "en/compare/", "zh/timeline/", "ja/changelog/", "en/about/"]
        for path in pages:  # every page type, phone width
            with self.scenario(path, PHONE) as (page, errors):
                self.no_overflow(f"phone {path}", page)
                self.check(f"phone {path}: no JS errors", not errors, "; ".join(errors))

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

        # compare: two rows -> side-by-side sheet inside the viewport
        with self.scenario("en/compare/", PHONE) as (page, _):
            boxes = page.locator("table.cmp").first.locator("input[type=checkbox]")
            boxes.nth(0).check()
            boxes.nth(1).check()
            bar = page.locator("[data-cmp-bar]").bounding_box()
            self.check("compare: bar inside viewport", bool(bar and bar["x"] >= 0 and bar["x"] + bar["width"] <= PHONE["width"]), str(bar))
            page.click("[data-cmp-go]")
            sheet = page.locator("[data-cmp-sheet]").bounding_box()
            self.check("compare: sheet inside viewport", bool(sheet and sheet["x"] >= 0 and sheet["x"] + sheet["width"] <= PHONE["width"]), str(sheet))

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
