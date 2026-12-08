"""Parse the tri-lingual READMEs (and CHANGELOG) into a structured catalogue.

Only the Python standard library is used so the site builds anywhere.

The three README files are kept in structural lockstep by
``scripts/sync_audit.py``: same headings in the same order and the same list
entries (identified by their first link) inside each section. The parser
relies on that guarantee to align languages by position, and then derives
language-neutral, insertion-stable IDs from the English text.
"""
from __future__ import annotations

import hashlib
import html
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "Zijian-Ni/awesome-ai-agents-2026"
REPO_URL = f"https://github.com/{REPO}"
SOURCES = {"en": "README.md", "zh": "README.zh-CN.md", "ja": "README.ja.md"}

# Status tags, in display order. Keys are stable identifiers used by the UI.
TAGS = [
    ("new", "🆕"), ("hot", "🔥"), ("updated", "⚡"), ("unverified", "⚠️"),
    ("experimental", "🧪"), ("freemium", "💰"), ("audited", "🔐"),
    ("cn", "🇨🇳"), ("stale", "💤"), ("archived", "📦"),
]
TAG_BY_EMOJI = {e: k for k, e in TAGS}
TAG_EMOJI_RE = "|".join(re.escape(e) for _, e in sorted(TAGS, key=lambda t: -len(t[1])))
LEADING_TAGS_RE = re.compile(rf"^\s*((?:(?:{TAG_EMOJI_RE})️?\s*)+)")

ENTRY_RE = re.compile(r"^\[(?P<label>[^\]]+)\]\((?P<url>[^)\s]+)\)\s*(?:[-–—:]\s*)?(?P<rest>.*)$")
BADGE_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
MONTHS = {m: i + 1 for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"])}
EN_DATE_RE = re.compile(
    r"(?:(?:early|mid|late)\s+)?(?P<mon>jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?"
    r"(?:\s+(?P<day>\d{1,2})(?:\s*[–-]\s*\d{1,2})?)?,?\s+(?P<year>20\d\d)", re.I)
ISO_DATE_RE = re.compile(r"(?P<year>20\d\d)-(?P<mon>\d\d)(?:-(?P<day>\d\d))?")


# --------------------------------------------------------------------------- #
# Small helpers
# --------------------------------------------------------------------------- #
def slugify(text: str, fallback: str = "x") -> str:
    text = BADGE_RE.sub("", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"[^A-Za-z0-9]+", "-", text.lower()).strip("-")
    return text[:64].rstrip("-") or fallback


def github_anchor(title: str) -> str:
    """Reproduce GitHub's heading anchor algorithm (used by in-README links)."""
    out = []
    for ch in title.strip().lower():
        cat = unicodedata.category(ch)
        if ch in " -" or cat[0] in "LMN" or cat == "Pc":
            out.append("-" if ch == " " else ch)
    return "".join(out)


def norm_url(url: str) -> str:
    u = url.strip().rstrip("/")
    u = re.sub(r"^https?://", "", u)
    u = re.sub(r"^www\.", "", u)
    return u.lower()


def short_hash(text: str, n: int = 4) -> str:
    return hashlib.sha1(text.encode()).hexdigest()[:n]


def split_emoji(title: str) -> tuple[str, str]:
    """'🧠 Foundation Models 2026' -> ('🧠', 'Foundation Models 2026')."""
    m = re.match(r"^([^\w\s(（\[「]+)\s*(.*)$", title.strip())
    if m and not re.match(r"^[#*_`]", m.group(1)):
        return m.group(1).strip(), m.group(2).strip()
    return "", title.strip()


def parse_en_date(text: str) -> str | None:
    """Return 'YYYY-MM' or 'YYYY-MM-DD' for the first English date found."""
    m = ISO_DATE_RE.search(text)
    e = EN_DATE_RE.search(text)
    if e and (not m or e.start() <= m.start()):
        mon = MONTHS[e.group("mon")[:3].lower()]
        day = e.group("day")
        return f"{e.group('year')}-{mon:02d}" + (f"-{int(day):02d}" if day else "")
    if m:
        return m.group(0)
    return None


def github_repo(url: str) -> str | None:
    m = re.match(r"https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)/?(?:$|[#?])", url)
    if not m or m.group(1) in {"topics", "orgs", "features", "marketplace", "sponsors"}:
        return None
    return f"{m.group(1)}/{m.group(2).removesuffix('.git')}"


# --------------------------------------------------------------------------- #
# Inline markdown
# --------------------------------------------------------------------------- #
class Linker:
    """Rewrites in-README links to site routes; set per language by the builder."""

    def __init__(self) -> None:
        self.anchors: dict[str, str] = {}
        self.base = "/"

    def __call__(self, url: str) -> tuple[str, bool]:
        if url.startswith("#"):
            target = self.anchors.get(url[1:])
            return (target or f"{REPO_URL}#{url[1:]}"), False
        if re.match(r"^[a-z][a-z0-9+.-]*:", url, re.I):
            return (url, True) if SAFE_SCHEME_RE.match(url) else ("#", False)
        path = url.lstrip("./")
        if path.startswith("README"):
            return (self.anchors.get(f"__file__{path}") or f"{REPO_URL}/blob/main/{path}"), False
        return f"{REPO_URL}/blob/main/{path}", True


SAFE_SCHEME_RE = re.compile(r"^(https?:|mailto:)", re.I)


def safe_url(url: str) -> str:
    """Entry targets: http(s)/mailto as-is, repo-relative paths to GitHub, anything else neutralised."""
    url = url.strip()
    if SAFE_SCHEME_RE.match(url):
        return url
    if re.match(r"^[a-z][a-z0-9+.-]*:", url, re.I) or url.startswith("//"):
        return "#"
    return f"{REPO_URL}/blob/main/{url.lstrip('./')}"


LINK_RE = re.compile(r"\[((?:[^\[\]]|\[[^\]]*\])+)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
AUTOLINK_RE = re.compile(r"(?<![\"'=(>/])\bhttps?://[^\s<>()]+[^\s<>().,;:!?'\"]")


def inline(md: str, link: Linker | None = None) -> str:
    """Render one line of inline markdown to HTML (escaping everything else)."""
    link = link or Linker()
    parts = re.split(r"(`[^`]+`)", md)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) > 1:
            out.append(f"<code>{html.escape(part[1:-1])}</code>")
            continue
        part = BADGE_RE.sub("", part)
        stash: list[str] = []

        def keep(s: str) -> str:
            stash.append(s)
            return f"\x00{len(stash) - 1}\x00"

        def repl_link(m: re.Match) -> str:
            href, external = link(m.group(2))
            label = _emph(html.escape(m.group(1), quote=False))
            attrs = ' target="_blank" rel="noopener"' if external else ""
            return keep(f'<a href="{html.escape(href)}"{attrs}>{label}</a>')

        part = LINK_RE.sub(repl_link, part)
        part = html.escape(part, quote=False)
        part = AUTOLINK_RE.sub(lambda m: keep(
            f'<a href="{m.group(0).replace(chr(34), "&quot;")}" target="_blank" rel="noopener">{m.group(0)}</a>'), part)
        part = _emph(part)
        part = part.replace("&lt;br&gt;", "<br>").replace("&lt;br/&gt;", "<br>")
        part = re.sub(r"\x00(\d+)\x00", lambda m: stash[int(m.group(1))], part)
        out.append(part)
    return "".join(out).strip()


def _emph(s: str) -> str:
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*(?![\s*])(.+?)(?<![\s*])\*(?![*\w])", r"<em>\1</em>", s)
    s = re.sub(r"(?<![\w])_(?![\s_])([^_]+?)(?<![\s_])_(?![\w])", r"<em>\1</em>", s)
    s = re.sub(r"~~(.+?)~~", r"<del>\1</del>", s)
    return s


def plain(md: str) -> str:
    """Markdown -> plain text (for search, meta descriptions and feeds)."""
    s = BADGE_RE.sub("", md)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[*_`~]+", "", s)
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", " ", s).strip()


# --------------------------------------------------------------------------- #
# Block markdown
# --------------------------------------------------------------------------- #
@dataclass
class Block:
    kind: str                     # p | list | olist | table | quote | h4
    lines: list[str] = field(default_factory=list)
    rows: list[list[str]] = field(default_factory=list)  # tables: header first
    children: list["Block"] = field(default_factory=list)  # quotes


def split_row(line: str) -> list[str]:
    line = line.strip().replace("\\|", "\x01")
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip().replace("\x01", "|") for c in line.split("|")]


def parse_blocks(lines: list[str]) -> list[Block]:
    blocks: list[Block] = []
    cur: Block | None = None

    def flush() -> None:
        nonlocal cur
        if cur is not None:
            blocks.append(cur)
        cur = None

    i = 0
    while i < len(lines):
        raw = lines[i]
        line = raw.rstrip()
        s = line.strip()
        i += 1
        if not s or s in ("---", "***") or re.match(r"^</?div\b", s):
            if cur is not None and cur.kind in ("list", "olist") and s == "":
                # a blank line may separate items of the same list
                nxt = next((l for l in lines[i:i + 2] if l.strip()), "")
                if re.match(r"^\s*([-*]|\d+\.)\s", nxt) and (
                        (cur.kind == "list") == bool(re.match(r"^\s*[-*]\s", nxt))):
                    continue
            flush()
            continue
        if s.startswith("#### "):
            flush()
            blocks.append(Block("h4", [s[5:].strip()]))
            continue
        if s.startswith(">"):
            quote = [re.sub(r"^>\s?", "", s)]
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            flush()
            blocks.append(Block("quote", children=parse_blocks(quote)))
            continue
        if s.startswith("|"):
            if cur is None or cur.kind != "table":
                flush()
                cur = Block("table")
            if re.match(r"^\|?\s*:?-{2,}", s):
                continue
            cur.rows.append(split_row(s))
            continue
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", line)
        if m:
            kind = "olist" if m.group(2)[0].isdigit() else "list"
            if cur is None or cur.kind != kind:
                flush()
                cur = Block(kind)
            cur.lines.append(m.group(3))
            continue
        if cur is not None and cur.kind in ("list", "olist") and raw.startswith((" ", "\t")):
            cur.lines[-1] += " " + s
            continue
        if cur is None or cur.kind != "p":
            flush()
            cur = Block("p")
        cur.lines.append(s)
    flush()
    return blocks


# --------------------------------------------------------------------------- #
# Document model
# --------------------------------------------------------------------------- #
@dataclass
class Entry:
    id: str = ""
    label: str = ""
    url: str = ""
    rest: str = ""               # markdown after the link
    tags: list[str] = field(default_factory=list)
    date_label: str = ""         # localized leading bold date, if any
    date: str | None = None      # ISO-ish date (from English)
    repo: str | None = None
    chapter: str = ""
    section: str = ""
    num: int = 0


@dataclass
class Part:
    """A heading (h2 lead or h3) with its blocks."""
    title: str
    emoji: str
    level: int
    anchor: str                  # GitHub anchor in this language
    blocks: list[Block] = field(default_factory=list)
    id: str = ""                 # language-neutral id (from English)


@dataclass
class Chapter:
    title: str
    emoji: str
    anchor: str
    lead: Part
    parts: list[Part]
    id: str = ""
    kind: str = "chapter"


def parse_entry(item: str) -> Entry | None:
    m = ENTRY_RE.match(item.strip())
    if not m:
        return None
    rest = m.group("rest").strip()
    tags: list[str] = []
    lt = LEADING_TAGS_RE.match(rest)
    if lt:
        for e in re.findall(TAG_EMOJI_RE, lt.group(1)):
            k = TAG_BY_EMOJI[e]
            if k not in tags:
                tags.append(k)
        rest = rest[lt.end():]
    date_label = ""
    dm = re.match(r"^\*\*([^*]{3,60})\*\*\s*[.。．,，:：]?\s*", rest)
    if dm and re.search(r"\d", dm.group(1)):
        date_label = dm.group(1).strip()
        rest = rest[dm.end():]
    return Entry(label=m.group("label").strip(), url=safe_url(m.group("url")), rest=rest.strip(),
                 tags=tags, date_label=date_label, repo=github_repo(m.group("url")))


def parse_readme(path: Path) -> tuple[list[str], list[Chapter]]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    header: list[str] = []
    chapters: list[Chapter] = []
    cur_ch: Chapter | None = None
    cur_part: Part | None = None
    buf: list[str] = []
    seen_anchors: dict[str, int] = {}

    def anchor(title: str) -> str:
        """GitHub de-duplicates repeated heading anchors as -1, -2, …"""
        a = github_anchor(title)
        n = seen_anchors.get(a, 0)
        seen_anchors[a] = n + 1
        return a if n == 0 else f"{a}-{n}"

    def close_part() -> None:
        nonlocal buf
        if cur_part is not None:
            cur_part.blocks = parse_blocks(buf)
        buf = []

    for line in lines:
        h = re.match(r"^(#{2,3})\s+(.*?)\s*$", line)
        if h and len(h.group(1)) == 2:
            close_part()
            title = h.group(2)
            emoji, name = split_emoji(title)
            lead = Part(name, emoji, 2, anchor(title))
            cur_ch = Chapter(name, emoji, lead.anchor, lead, [])
            chapters.append(cur_ch)
            cur_part = lead
            continue
        if h and len(h.group(1)) == 3 and cur_ch is not None:
            close_part()
            title = h.group(2)
            emoji, name = split_emoji(title)
            cur_part = Part(name, emoji, 3, anchor(title))
            cur_ch.parts.append(cur_part)
            continue
        if cur_ch is None:
            header.append(line)
        else:
            buf.append(line)
    close_part()
    return header, chapters


SPECIAL = {
    "start-here": "start", "quick-navigation": "nav", "contents": "toc",
    "compare-side-by-side-tables": "compare", "stack-recipes-curated-tool-combinations": "recipes",
    "anti-picks-what-not-to-use-for": "antipicks", "notable-agent-projects-of-2026": "notable",
    "2026-ai-timeline": "timeline", "contributing": "contributing", "license": "license",
}


def classify(en_title: str) -> tuple[str, str]:
    slug = slugify(en_title)
    if slug.startswith("scenario-guide"):
        return "scenarios", slug
    kind = SPECIAL.get(slug, "chapter")
    slug = re.sub(r"-2026$", "", slug) if kind == "chapter" else slug
    return kind, slug


def iter_entries(ch: Chapter):
    for part in [ch.lead, *ch.parts]:
        for b in part.blocks:
            if b.kind == "list":
                for item in b.lines:
                    yield part, b, item


@dataclass
class Catalogue:
    langs: dict[str, list[Chapter]]
    headers: dict[str, list[str]]
    entries: dict[str, list[Entry]]          # per language, in order
    entry_index: dict[str, dict[str, Entry]]  # lang -> id -> entry
    chapters: list[str]                       # ids of catalogue chapters, in order
    problems: list[str]


def build_catalogue(root: Path = ROOT) -> Catalogue:
    langs, headers = {}, {}
    for lang, fn in SOURCES.items():
        headers[lang], langs[lang] = parse_readme(root / fn)
    problems: list[str] = []
    en = langs["en"]
    for lang, chs in langs.items():
        if len(chs) != len(en):
            problems.append(f"{lang}: {len(chs)} level-2 sections vs {len(en)} in English")
        for a, b in zip(en, chs):
            if len(a.parts) != len(b.parts):
                problems.append(f"{lang}: '{b.title}' has {len(b.parts)} subsections vs {len(a.parts)}")

    # Language-neutral ids from English headings
    chapter_ids: list[str] = []
    for i, ch in enumerate(en):
        kind, slug = classify(ch.title)
        seen: set[str] = set()
        part_ids = []
        for p in ch.parts:
            pid = slugify(p.title, f"s{len(part_ids) + 1}")
            while pid in seen:
                pid += "-2"
            seen.add(pid)
            part_ids.append(pid)
        for lang in langs:
            if i >= len(langs[lang]):
                continue
            other = langs[lang][i]
            other.id, other.kind = slug, kind
            other.lead.id = "lead"
            for p, pid in zip(other.parts, part_ids):
                p.id = pid
        if kind == "chapter":
            chapter_ids.append(slug)

    # Entries: aligned by position across languages, ids from English label
    entries: dict[str, list[Entry]] = {l: [] for l in langs}
    used: dict[str, str] = {}

    def base_id(ch: Chapter, label: str) -> str:
        return ("notable-" if ch.kind == "notable" else "") + slugify(label)

    # Candidate ids from least to most specific. Each entry takes the first level
    # at which its id is unique across the whole catalogue, so ids never depend on
    # the order of entries: inserting or moving a sibling cannot retarget a link.
    def candidates(ch: Chapter, part: Part, e: Entry) -> list[str]:
        b = base_id(ch, e.label)
        scope = b if ch.kind == "notable" else f"{b}--{ch.id}"
        return [b, scope, f"{scope}--{part.id}", f"{scope}--{part.id}-{short_hash(e.label + '|' + norm_url(e.url))}"]

    level_counts: list[dict[str, int]] = [{}, {}, {}, {}]
    for ch in en:
        if ch.kind in ("chapter", "notable"):
            for part, _, item in iter_entries(ch):
                pe = parse_entry(item)
                if pe:
                    for lvl, cand in enumerate(candidates(ch, part, pe)):
                        level_counts[lvl][cand] = level_counts[lvl].get(cand, 0) + 1
    for ci, ch in enumerate(en):
        if ch.kind not in ("chapter", "notable"):
            continue
        en_items = list(iter_entries(ch))
        per_lang = {l: list(iter_entries(langs[l][ci])) for l in langs if ci < len(langs[l])}
        for lang, items in per_lang.items():
            if len(items) != len(en_items):
                problems.append(f"{lang}: '{langs[lang][ci].title}' has {len(items)} list items vs {len(en_items)}")
        for k, (part, _, item) in enumerate(en_items):
            e_en = parse_entry(item)
            if e_en is None:
                continue
            cands = candidates(ch, part, e_en)
            eid = next((c for lvl, c in enumerate(cands) if level_counts[lvl][c] == 1), cands[-1])
            n = 2
            while eid in used:  # only for byte-identical duplicates in one subsection
                eid = f"{cands[-1]}-{n}"
                n += 1
            used[eid] = norm_url(e_en.url)
            date = parse_en_date(e_en.date_label) if e_en.date_label else None
            keep_label = bool(date)
            for lang, items in per_lang.items():
                if k >= len(items):
                    continue
                lpart, _, litem = items[k]
                e = parse_entry(litem)
                if e is None:
                    problems.append(f"{lang}: item {k} of '{ch.title}' is not an entry in translation")
                    continue
                if norm_url(e.url) != norm_url(e_en.url):
                    problems.append(f"{lang}: '{e.label}' link differs from English ({e.url} vs {e_en.url})")
                e.id, e.date, e.chapter, e.section = eid, date, ch.id, lpart.id
                if e.date_label and not keep_label:
                    e.rest = f"**{e.date_label}** {e.rest}".strip()
                    e.date_label = ""
                if not e.tags:
                    e.tags = list(e_en.tags)
                entries[lang].append(e)
    for lang, lst in entries.items():
        num = 0
        for e in lst:
            if e.chapter != "notable-agent-projects-of-2026":
                num += 1
                e.num = num
    index = {l: {e.id: e for e in lst} for l, lst in entries.items()}
    return Catalogue(langs, headers, entries, index, chapter_ids, problems)


# --------------------------------------------------------------------------- #
# CHANGELOG
# --------------------------------------------------------------------------- #
@dataclass
class Release:
    date: str
    title: str
    anchor: str
    blocks: list[Block]
    added: list[str]


def parse_changelog(path: Path = ROOT / "CHANGELOG.md") -> list[Release]:
    out: list[Release] = []
    cur: list[str] | None = None
    head = None
    lines = path.read_text(encoding="utf-8").splitlines()

    def close() -> None:
        if head and cur is not None:
            blocks = parse_blocks(cur)
            added, in_added = [], False
            for b in blocks:
                if b.kind == "p":
                    t = " ".join(b.lines)
                    in_added = bool(re.match(r"^\*\*\+\s*Added", t))
                elif b.kind == "list" and in_added:
                    for item in b.lines:
                        mm = re.match(r"^\*\*(.+?)\*\*", item)
                        added.append(plain(mm.group(1) if mm else item)[:120])
                    in_added = False
            date, title = head
            anchor = f"r-{date}-{slugify(title)[:48]}"
            while any(r.anchor == anchor for r in out):
                anchor += "-x"
            out.append(Release(date, title, anchor, blocks, added))

    for line in lines:
        m = re.match(r"^#{2,3}\s+(20\d\d-\d\d-\d\d)\s*[—–-]?\s*(.*)$", line)
        if m:
            close()
            head = (m.group(1), m.group(2).strip())
            cur = []
        elif cur is not None:
            cur.append(line)
    close()
    return out
