"""Automated firewall, KeyKeyWin `.cin` conformance, and multi-habit Cantonese tests."""

from __future__ import annotations

import hashlib
import pathlib
import re
import struct
import sys
import unicodedata
import unittest
import xml.etree.ElementTree as ET
import zlib

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import build_newyale_cin as builder  # noqa: E402

CIN_PATH = REPO_ROOT / "NewYale.cin"
BUILDER_PATH = REPO_ROOT / "build_newyale_cin.py"
NOTICES_PATH = REPO_ROOT / "THIRD_PARTY_NOTICES.md"
README_PATH = REPO_ROOT / "README.md"
README_EN_PATH = REPO_ROOT / "README.en.md"
ASSETS_DIR = REPO_ROOT / "docs" / "assets"

ALLOWED_LICENSES = frozenset({"MIT", "CC0-1.0", "CC-BY-4.0", "Apache-2.0"})
HEX40_RE = re.compile(r"^[0-9a-f]{40}$")
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
KEY_RE = re.compile(r"^[a-z]{1,12}$")

EXCLUDED_PROJECTS = (
    "cantonhk.cin",
    "chinese-opendesktop",
    "rime-cantonese-schemes",
    "rime-essay",
    "rime-stroke",
    "rime-cangjie",
    "jyut6ping3.maps",
    "essay-cantonese.txt",
    "jyut6ping3.words",
    "jyut6ping3.phrase",
    "wordshk.txt",
    "words.hk",
    "libchewing",
    "wikipedia",
)
EXCLUDED_LICENSES = (
    "gpl",
    "lgpl",
    "agpl",
    "odbl",
    "by-sa",
    "by-nc",
    "bsd-3-clause",
)
DISALLOWED_BRANDING = (
    "hkgov",
    "hkgcr",
    "港府",
)
REQUIRED_CREATOR_TOKENS = (
    "Keith Li",
    "https://www.linkedin.com/in/keithlihk/",
    "https://keithli.com",
    "https://github.com/keithligh/KeyKeyWin",
)
ASSET_REF_RE = re.compile(r"docs/assets/[A-Za-z0-9_.-]+\.(?:svg|png)")
HREF_ANCHOR_RE = re.compile(r'href="#([^"]+)"')
MD_ANCHOR_RE = re.compile(r"\]\(#([^)]+)\)")


def inspect_png_rgba(
    raw_bytes: bytes,
) -> tuple[
    int,
    int,
    int,
    dict[tuple[int, int], int],
    dict[tuple[int, int], tuple[int, int, int, int]],
    tuple[int, int, int, int],
    int,
    int,
]:
    """Pure-stdlib PNG IHDR/IDAT RGBA decoder checking dimensions, corners, mid-edges, top field, Jade accent, and tonal richness."""
    if not raw_bytes.startswith(b"\x89PNG\r\n\x1a\n"):
        raise AssertionError("Invalid PNG signature")
    pos = 8
    width = height = bit_depth = color_type = interlace = -1
    idat_chunks: list[bytes] = []
    while pos + 8 <= len(raw_bytes):
        chunk_len, chunk_type = struct.unpack(">I4s", raw_bytes[pos : pos + 8])
        data_start = pos + 8
        data_end = data_start + chunk_len
        chunk_data = raw_bytes[data_start:data_end]
        pos = data_end + 4  # skip CRC
        if chunk_type == b"IHDR":
            width, height, bit_depth, color_type, _comp, _filt, interlace = struct.unpack(">IIBBBBB", chunk_data)
        elif chunk_type == b"IDAT":
            idat_chunks.append(chunk_data)
        elif chunk_type == b"IEND":
            break
    if bit_depth != 8 or color_type != 6 or interlace != 0:
        raise AssertionError(
            f"Expected 8-bit non-interlaced RGBA PNG, got bit_depth={bit_depth}, "
            f"color_type={color_type}, interlace={interlace}"
        )
    bpp = 4
    stride = width * bpp
    raw_scanlines = zlib.decompress(b"".join(idat_chunks))
    expected_len = height * (1 + stride)
    if len(raw_scanlines) != expected_len:
        raise AssertionError(f"Unexpected PNG decompressed length: {len(raw_scanlines)} != {expected_len}")

    def paeth(a: int, b: int, c: int) -> int:
        p = a + b - c
        pa = abs(p - a)
        pb = abs(p - b)
        pc = abs(p - c)
        if pa <= pb and pa <= pc:
            return a
        return b if pb <= pc else c

    rows: list[bytearray] = []
    prev = bytearray(stride)
    idx = 0
    for _ in range(height):
        ftype = raw_scanlines[idx]
        idx += 1
        row = bytearray(raw_scanlines[idx : idx + stride])
        idx += stride
        if ftype == 1:  # Sub
            for i in range(bpp, stride):
                row[i] = (row[i] + row[i - bpp]) & 0xFF
        elif ftype == 2:  # Up
            for i in range(stride):
                row[i] = (row[i] + prev[i]) & 0xFF
        elif ftype == 3:  # Average
            for i in range(stride):
                left = row[i - bpp] if i >= bpp else 0
                row[i] = (row[i] + ((left + prev[i]) >> 1)) & 0xFF
        elif ftype == 4:  # Paeth
            for i in range(stride):
                left = row[i - bpp] if i >= bpp else 0
                up = prev[i]
                up_left = prev[i - bpp] if i >= bpp else 0
                row[i] = (row[i] + paeth(left, up, up_left)) & 0xFF
        elif ftype != 0:
            raise AssertionError(f"Unsupported PNG filter type: {ftype}")
        rows.append(row)
        prev = row

    corners = {
        (0, 0): rows[0][3],
        (width - 1, 0): rows[0][(width - 1) * 4 + 3],
        (0, height - 1): rows[height - 1][3],
        (width - 1, height - 1): rows[height - 1][(width - 1) * 4 + 3],
    }
    sample_x = width // 2
    sample_y = height // 2
    mid_edges = {
        (sample_x, 4): tuple(rows[4][sample_x * 4 : sample_x * 4 + 4]),
        (sample_x, height - 5): tuple(rows[height - 5][sample_x * 4 : sample_x * 4 + 4]),
        (4, sample_y): tuple(rows[sample_y][4 * 4 : 4 * 4 + 4]),
        (width - 5, sample_y): tuple(rows[sample_y][(width - 5) * 4 : (width - 5) * 4 + 4]),
    }
    center_sample = tuple(rows[sample_y][sample_x * 4 : sample_x * 4 + 4])

    jade_pixels = 0
    distinct_opaque_rgb: set[tuple[int, int, int]] = set()
    for row in rows:
        for offset in range(0, stride, 4):
            r, g, b, a = row[offset], row[offset + 1], row[offset + 2], row[offset + 3]
            if a == 255:
                distinct_opaque_rgb.add((r, g, b))
                if g >= 100 and (g - r) >= 25 and g >= (b - 15):
                    jade_pixels += 1

    return width, height, color_type, corners, mid_edges, center_sample, jade_pixels, len(distinct_opaque_rgb)


def github_heading_slugs(markdown_text: str) -> set[str]:
    """Computes GitHub-flavored Markdown heading slugs outside fenced code blocks."""
    slugs: set[str] = set()
    counts: dict[str, int] = {}
    in_fence = False
    for line in markdown_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if not match:
            continue
        no_html = re.sub(r"<[^>]+>", "", match.group(1))
        raw_title = no_html.replace("`", "").replace("*", "").strip().lower()
        cleaned = re.sub(r"[^\w\s-]", "", raw_title)
        base = re.sub(r"\s", "-", cleaned)
        seen = counts.get(base, 0)
        counts[base] = seen + 1
        slugs.add(base if seen == 0 else f"{base}-{seen}")
    return slugs


def parse_keykeywin_cin(raw_bytes: bytes) -> dict:
    """Replicates KeyKeyWin `EngineRust/src/cin.rs` and `CinHelper.cs` strict `.cin` parsing."""
    if not raw_bytes:
        raise AssertionError("Empty .cin file")
    if raw_bytes.startswith(b"\xef\xbb\xbf"):
        raise AssertionError("Expected UTF-8 without BOM")
    if b"\x00" in raw_bytes:
        raise AssertionError("Binary NUL byte detected in .cin file")
    if b"\r" in raw_bytes:
        raise AssertionError("Expected LF (\\n) line endings without CR")

    text = raw_bytes.decode("utf-8", errors="strict")
    directives: dict[str, str] = {}
    comments: list[str] = []
    keynames: dict[str, str] = {}
    entries: dict[str, list[str]] = {}
    seen_gen_inp = False
    section = "header"

    for raw_line in text.split("\n"):
        if section == "header":
            line = raw_line.strip()
            if not line:
                continue
            if line.startswith("#"):
                comments.append(line)
                continue
            if line.lower() == "%gen_inp":
                seen_gen_inp = True
                continue
            parts = re.split(r"[ \t]+", line, maxsplit=1)
            first = parts[0]
            rest = parts[1].strip() if len(parts) > 1 else ""
            low = first.lower()
            if low == "%keyname":
                if rest.lower() == "begin":
                    section = "keyname"
                elif rest.lower() == "end":
                    section = "header"
                continue
            if low == "%chardef":
                if rest.lower() == "begin":
                    section = "chardef"
                elif rest.lower() == "end":
                    section = "header"
                continue
            if first.startswith("%"):
                directives[low] = rest.strip('"')
            continue

        body_line = raw_line.lstrip(" \t")
        if not body_line:
            continue
        parts = re.split(r"[ \t]+", body_line, maxsplit=1)
        first = parts[0]
        rest = parts[1].strip() if len(parts) > 1 else ""
        if section == "keyname" and first.lower() == "%keyname" and rest.lower() == "end":
            section = "header"
            continue
        if section == "chardef" and first.lower() == "%chardef" and rest.lower() == "end":
            section = "header"
            continue
        if not rest or (first.startswith("#") and len(first) > 1):
            continue
        key = first.lower()
        if section == "keyname":
            keynames[key] = rest
        elif section == "chardef":
            entries.setdefault(key, []).append(rest)

    if section != "header":
        raise AssertionError(f"Unclosed section at EOF: {section}")
    if not seen_gen_inp:
        raise AssertionError("Missing %gen_inp directive")

    return {
        "directives": directives,
        "comments": "\n".join(comments),
        "keynames": keynames,
        "entries": entries,
    }


def is_cjk_or_han_char(ch: str) -> bool:
    if len(ch) != 1:
        return False
    code = ord(ch)
    if 0xE000 <= code <= 0xF8FF or code >= 0xF0000:
        return False
    return (
        0x3400 <= code <= 0x4DBF       # CJK Unified Ideographs Extension A
        or 0x4E00 <= code <= 0x9FFF    # CJK Unified Ideographs
        or 0xF900 <= code <= 0xFAFF    # CJK Compatibility Ideographs
        or 0x2E80 <= code <= 0x2FFF    # CJK Radicals / Kangxi
        or 0x3005 <= code <= 0x3007    # 々 〆 〇
        or 0x20000 <= code <= 0x3FFFF  # CJK Extensions B..I
    )


class TestNewYaleCin(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        if not CIN_PATH.is_file():
            raise AssertionError(f"Expected generated table at {CIN_PATH}")
        cls.raw_bytes = CIN_PATH.read_bytes()
        cls.parsed = parse_keykeywin_cin(cls.raw_bytes)

    def test_license_firewall_and_no_excluded_credits_in_cin(self) -> None:
        self.assertGreaterEqual(len(builder.PINNED_SOURCES), 2)
        for name, spec in builder.PINNED_SOURCES.items():
            with self.subTest(source=name):
                self.assertIn(spec["license"], ALLOWED_LICENSES)
                self.assertRegex(spec["commit"], HEX40_RE)
                self.assertRegex(spec["sha256"], HEX64_RE)
                self.assertTrue(
                    spec["url"].startswith("https://raw.githubusercontent.com/"),
                    f"URL must point to raw.githubusercontent.com: {spec['url']}",
                )
                self.assertIn(spec["commit"], spec["url"])

        notices_text = NOTICES_PATH.read_text(encoding="utf-8")
        comments_text = self.parsed["comments"]
        required_attribution = (
            "CC-BY-4.0",
            "https://creativecommons.org/licenses/by/4.0/",
            "https://github.com/rime/rime-cantonese",
            "CanCLID",
            "No endorsement",
            "KeyKeyWin Contributors",
            builder.RIME_CANTONESE_COMMIT,
            builder.PINNED_SOURCES["rime_cantonese_chars"]["sha256"],
            "CC0-1.0",
            builder.YUETYAM_COMMIT,
            builder.PINNED_SOURCES["yuetyam_jyutping"]["sha256"],
        )
        for item in required_attribution:
            self.assertIn(item, notices_text, f"Missing attribution in THIRD_PARTY_NOTICES.md: {item}")
            self.assertIn(item, comments_text, f"Missing attribution in NewYale.cin header: {item}")

        # Excluded projects must never be mentioned/credited in builder, NewYale.cin, or README.md
        builder_src = BUILDER_PATH.read_text(encoding="utf-8")
        readme_text = README_PATH.read_text(encoding="utf-8")
        cin_text = self.raw_bytes.decode("utf-8")

        builder_low = builder_src.lower()
        readme_low = readme_text.lower()
        cin_low = cin_text.lower()
        comments_low = comments_text.lower()

        for token in EXCLUDED_PROJECTS:
            tok_low = token.lower()
            self.assertNotIn(tok_low, builder_low, f"Excluded project found in builder: {token}")
            self.assertNotIn(tok_low, cin_low, f"Excluded project found in NewYale.cin: {token}")
            self.assertNotIn(tok_low, readme_low, f"Excluded project found in README.md: {token}")

        for lic in EXCLUDED_LICENSES:
            lic_low = lic.lower()
            self.assertNotIn(lic_low, builder_low, f"Excluded license found in builder: {lic}")
            self.assertNotIn(lic_low, comments_low, f"Excluded license found in NewYale.cin header: {lic}")
            self.assertNotIn(lic_low, readme_low, f"Excluded license found in README.md: {lic}")

        # Detailed license page keeps exclusions strictly inside its dedicated Section 4
        self.assertIn("## 4. Excluded Upstream Sources (Not Used)", notices_text)
        before_sec4, sec4 = notices_text.split("## 4. Excluded Upstream Sources (Not Used)", 1)
        before_sec4_low = before_sec4.lower()
        sec4_low = sec4.lower()
        for token in EXCLUDED_PROJECTS:
            tok_low = token.lower()
            self.assertNotIn(tok_low, before_sec4_low, f"Excluded project leaked above §4: {token}")
            self.assertIn(tok_low, sec4_low, f"Expected excluded project listed in §4: {token}")
        for lic in EXCLUDED_LICENSES:
            lic_low = lic.lower()
            self.assertNotIn(lic_low, before_sec4_low, f"Excluded license leaked above §4: {lic}")

        # Active files carry zero legacy/government-name branding
        for brand in DISALLOWED_BRANDING:
            b_low = brand.lower()
            self.assertNotIn(b_low, builder_low, f"Disallowed branding found in builder: {brand}")
            self.assertNotIn(b_low, cin_low, f"Disallowed branding found in NewYale.cin: {brand}")
            self.assertNotIn(b_low, readme_low, f"Disallowed branding found in README.md: {brand}")
            self.assertNotIn(b_low, before_sec4_low, f"Disallowed branding found above §4: {brand}")

        # Mandatory Keith Li creator credit, links, and sister-project reference across all surfaces
        readme_top = readme_text.split("\n---\n", 1)[0]
        creator_surfaces = (
            ("README.md (top)", readme_top),
            ("THIRD_PARTY_NOTICES.md", before_sec4),
            ("build_newyale_cin.py", builder_src),
            ("NewYale.cin header", comments_text),
        )
        for surface_name, text in creator_surfaces:
            with self.subTest(creator_surface=surface_name):
                self.assertIn(
                    "created by",
                    text.lower(),
                    f"Missing 'created by' creator credit in {surface_name}",
                )
                for token in REQUIRED_CREATOR_TOKENS:
                    self.assertIn(
                        token,
                        text,
                        f"Missing required creator attribution {token!r} in {surface_name}",
                    )

        # Zero em-dashes across THIRD_PARTY_NOTICES.md, build_newyale_cin.py, NewYale.cin header, tests, and LICENSE
        for dash_surface, dash_text in (
            ("THIRD_PARTY_NOTICES.md", notices_text),
            ("build_newyale_cin.py", builder_src),
            ("NewYale.cin header", comments_text),
            ("tests/test_newyale_cin.py", pathlib.Path(__file__).read_text(encoding="utf-8")),
            ("LICENSE", (REPO_ROOT / "LICENSE").read_text(encoding="utf-8")),
        ):
            with self.subTest(dash_surface=dash_surface):
                self.assertNotIn("\u2014", dash_text, f"Em-dash (U+2014) found in {dash_surface}")
                self.assertNotIn("\u2015", dash_text, f"Horizontal bar (U+2015) found in {dash_surface}")

    def test_keykeywin_cin_format_conformance(self) -> None:
        directives = self.parsed["directives"]
        self.assertEqual(directives.get("%ename"), "NewYale")
        self.assertEqual(directives.get("%cname"), "新耶魯")
        self.assertEqual(directives.get("%tcname"), "新耶魯")
        self.assertEqual(directives.get("%scname"), "新耶鲁")
        self.assertEqual(directives.get("%encoding"), "UTF-8")
        self.assertEqual(directives.get("%selkey"), "1234567890")
        self.assertEqual(directives.get("%auto_compose"), "true")
        self.assertEqual(directives.get("%max_keystroke"), "12")
        self.assertNotIn("%endkey", directives)

        expected_keynames = {chr(c): chr(c) for c in range(ord("a"), ord("z") + 1)}
        self.assertEqual(self.parsed["keynames"], expected_keynames)

        entries: dict[str, list[str]] = self.parsed["entries"]
        unique_chars: set[str] = set()
        total_pairs = 0
        for key, vals in entries.items():
            self.assertRegex(key, KEY_RE, f"Invalid .cin key: {key!r}")
            self.assertEqual(len(vals), len(set(vals)), f"Duplicate candidate under key {key!r}")
            total_pairs += len(vals)
            for ch in vals:
                self.assertEqual(len(ch), 1, f"Expected single character under {key!r}, got {ch!r}")
                self.assertEqual(ch, unicodedata.normalize("NFC", ch), f"Non-NFC char {ch!r}")
                self.assertTrue(
                    is_cjk_or_han_char(ch),
                    f"Unexpected non-CJK/PUA char {ch!r} (U+{ord(ch):04X}) under {key!r}",
                )
                unique_chars.add(ch)

        self.assertGreater(len(unique_chars), 25_000)
        self.assertLessEqual(total_pairs, 250_000)

    def test_ngo_or_ngoh_identical_candidates(self) -> None:
        entries = self.parsed["entries"]
        ngo_list = entries.get("ngo", [])
        self.assertTrue(ngo_list, "Expected non-empty candidate list for 'ngo'")
        for sibling in ("or", "ngoh", "ngor", "oh"):
            with self.subTest(sibling=sibling):
                self.assertEqual(
                    entries.get(sibling, []),
                    ngo_list,
                    f"Key {sibling!r} candidates differ from 'ngo'",
                )
        for expected_char in ("我", "餓", "鵝", "哦", "柯", "屙", "傲"):
            with self.subTest(char=expected_char):
                self.assertIn(expected_char, ngo_list, f"{expected_char} missing from 'ngo'")

    def test_seven_benchmark_characters_across_schemes(self) -> None:
        entries = self.parsed["entries"]
        benchmarks = [
            ("關", ("kwan", "gwaan", "gwan")),
            ("柏", ("pak", "paak")),
            ("志", ("chi", "ji", "zi")),
            ("家", ("ka", "ga", "gaa")),
            ("賓", ("pan", "ban")),
            ("傑", ("kit", "git", "giht")),
            ("俊", ("chun", "jeun", "zeon", "jun")),
        ]
        for ch, keys in benchmarks:
            for key in keys:
                with self.subTest(char=ch, key=key):
                    self.assertIn(ch, entries.get(key, []), f"{ch} missing from key {key!r}")

        # Aspirated Yale counterparts named in the original request remain present
        yale_counterparts = [
            ("kwan", ("昆", "坤")),
            ("pak", ("拍", "魄")),
            ("chi", ("癡", "次", "慈")),
            ("ka", ("卡",)),
            ("pan", ("貧", "噴")),
            ("kit", ("揭", "潔")),
            ("chun", ("春",)),
        ]
        for key, chars in yale_counterparts:
            vals = entries.get(key, [])
            for ch in chars:
                with self.subTest(counterpart_key=key, char=ch):
                    self.assertIn(ch, vals, f"Yale counterpart {ch} missing from {key!r}")

    def test_all_hk_spelling_habits_schemes_and_lazy_sounds(self) -> None:
        entries = self.parsed["entries"]
        cases = [
            # 6 explicitly requested secondary HKID surname variants
            ("choy", "蔡"), ("tsoy", "蔡"),
            ("yum", "任"), ("yum", "飲"),
            ("lum", "林"),
            ("yow", "丘"), ("yow", "邱"),
            ("soo", "蘇"),
            ("or", "柯"), ("or", "餓"),
            # LSHK Jyutping
            ("zoeng", "張"), ("coeng", "長"), ("hoeng", "香"),
            ("heoi", "去"), ("keoi", "佢"), ("seoi", "水"), ("ceot", "出"),
            ("jau", "有"), ("jan", "人"), ("jat", "一"),
            ("jyu", "魚"), ("jyun", "元"), ("jyut", "月"),
            # Sidney Lau / HK broadcaster
            ("boh", "波"), ("doh", "多"), ("goh", "哥"), ("gwoh", "過"),
            ("hoh", "何"), ("loh", "羅"), ("goo", "古"), ("booi", "杯"),
            ("gooi", "攰"), ("boon", "本"), ("goon", "觀"), ("boot", "撥"),
            ("dui", "對"), ("jui", "最"), ("dun", "敦"), ("jun", "俊"),
            ("duen", "段"), ("juen", "轉"), ("guen", "娟"),
            ("duet", "奪"), ("juet", "絕"), ("jue", "豬"), ("ju", "主"),
            # EduHK / ILE
            ("dzoeng", "張"), ("tsoeng", "長"), ("hoey", "去"), ("soey", "水"),
            ("dzoen", "俊"), ("tsoet", "出"), ("sy", "書"), ("syn", "孫"),
            ("syt", "雪"), ("y", "魚"), ("yn", "元"), ("yt", "月"),
            # Traditional HK / HKID / Kongish habitual spellings
            ("cheung", "張"), ("tseung", "將"), ("cheong", "張"), ("leong", "梁"),
            ("young", "楊"), ("chor", "楚"), ("jor", "咗"), ("gor", "個"),
            ("lor", "囉"), ("wor", "喎"), ("sor", "傻"), ("ngor", "我"),
            ("dee", "啲"), ("d", "啲"), ("yup", "入"),
            ("gum", "咁"), ("hur", "靴"), ("kwun", "觀"), ("sze", "施"),
            ("tsz", "慈"), ("ip", "葉"), ("law", "羅"), ("chow", "周"),
            ("poon", "潘"), ("fook", "福"), ("woo", "胡"), ("koo", "古"),
            ("shum", "岑"), ("loo", "盧"), ("too", "杜"),
            # Yale low-register -h, HKSCS glyphs & pure-scheme ligatures
            ("ngoh", "我"), ("haih", "係"), ("giht", "傑"), ("mh", "唔"), ("ngh", "吳"),
            ("lip", "𨋢"), ("tsuen", "邨"), ("chyun", "邨"), ("cyun", "邨"),
            ("po", "埗"), ("bou", "埗"),
            ("yingchek", "呎"), ("chek", "呎"), ("galeun", "嗧"), ("kalun", "嗧"),
            # 1-step HK spoken lazy-sounds (懶音): initials across Layer B renderers
            ("lei", "你"), ("li", "你"), ("lee", "你"),
            ("laam", "男"), ("lam", "男"), ("lam", "南"), ("lui", "女"),
            ("gok", "國"), ("kok", "國"), ("gong", "廣"),
            ("go", "過"), ("gor", "過"), ("kor", "過"),
            ("ng", "唔"), ("o", "我"), ("ngoi", "愛"), ("ngon", "安"),
            ("au", "牛"), ("ow", "牛"), ("up", "噏"),
            # Guangdong / Pinyin-influenced Cantonese
            ("guan", "關"), ("guang", "廣"), ("gua", "瓜"), ("kuai", "葵"),
            ("qi", "次"), ("qing", "青"), ("xi", "思"), ("xu", "書"),
            ("bao", "包"), ("mao", "貓"), ("gao", "搞"), ("chao", "炒"),
            # English-style & Meyer-Wempe habitual spellings
            ("may", "美"), ("kay", "琪"), ("gay", "基"), ("fay", "飛"),
            ("lay", "嚟"), ("day", "哋"), ("tay", "睇"), ("way", "偉"),
            ("yew", "姚"), ("chew", "趙"), ("lew", "廖"), ("siew", "蕭"),
            ("haw", "何"), ("jaw", "咗"), ("choeng", "張"), ("yoeng", "楊"),
            # 1-step HK spoken lazy-sounds (懶音): codas (-ng<->-n, -k<->-t)
            ("han", "恒"), ("saan", "生"), ("min", "明"),
            ("sin", "成"), ("sit", "識"), ("dat", "得"),
            # Sidney Lau / everyday HK single -o for [ou] across voiced & voiceless initials
            ("ho", "好"), ("go", "高"), ("go", "告"), ("do", "都"), ("do", "到"),
            ("bo", "部"), ("bo", "報"), ("bo", "保"), ("jo", "做"), ("jo", "早"),
            # Voiced-initial single-a collapse ([aː] -> a*)
            ("gwan", "關"), ("dai", "大"), ("gai", "街"), ("gai", "解"),
            ("dan", "但"), ("dan", "單"), ("dan", "蛋"), ("ban", "班"), ("ban", "辦"),
            ("bat", "八"), ("bak", "白"), ("bak", "百"), ("bau", "包"),
            ("dam", "啖"), ("dap", "答"), ("gan", "間"),
            # Habitual -ueng / -uek metathesis
            ("shueng", "想"), ("sueng", "想"), ("chueng", "張"), ("chueng", "長"),
            ("jueng", "張"), ("lueng", "兩"), ("yueng", "樣"), ("yueng", "楊"),
            ("hueng", "香"), ("yuek", "約"), ("juek", "着"),
            # Acoustic [oŋ]/[ok] (-ong/-ok) & HK street-sign -ck codas
            ("dong", "東"), ("gong", "工"), ("gong", "公"), ("long", "龍"),
            ("hong", "紅"), ("jong", "中"), ("yong", "用"),
            ("fok", "服"), ("fok", "福"), ("lok", "六"), ("dok", "讀"), ("ok", "屋"),
            ("tuck", "德"), ("lock", "樂"), ("kwock", "郭"),
            # Kongish spoken rimes (-er, -ea)
            ("jer", "啫"), ("chea", "謝"),
        ]
        for key, ch in cases:
            with self.subTest(key=key, char=ch):
                self.assertIn(ch, entries.get(key, []), f"{ch} missing from key {key!r}")

    def test_noise_floor_benzi_and_archaic_hygiene(self) -> None:
        entries = self.parsed["entries"]
        # 0% phantom readings excluded (including YuetYam alphabetical-tail imports)
        self.assertNotIn("家", entries.get("je", []))
        self.assertNotIn("家", entries.get("tse", []))
        self.assertNotIn("家", entries.get("ze", []))
        self.assertNotIn("排", entries.get("bik", []))
        self.assertNotIn("排", entries.get("pik", []))
        self.assertNotIn("足", entries.get("jyu", []))
        self.assertNotIn("足", entries.get("chu", []))
        self.assertNotIn("足", entries.get("zyu", []))

        # Genuinely attested YuetYam head readings (SingleRank < 15,000) survive
        self.assertIn("刷", entries.get("saat", []))
        self.assertIn("餅", entries.get("bing", []))
        self.assertIn("廳", entries.get("ting", []))

        # Single-scalar benzi normalization invariant
        for src, dst in builder.YUETYAM_BENZI_NORMALIZATION.items():
            self.assertEqual(len(src), 1, f"Non-single-char benzi key: {src!r}")
            self.assertEqual(len(dst), 1, f"Non-single-char benzi value: {dst!r}")
            self.assertEqual(builder.normalize_single_char(src, apply_benzi=True), dst)
        self.assertEqual(builder.normalize_single_char("\U000279a0", apply_benzi=True), "呃")
        self.assertEqual(builder.normalize_single_char("\U00020da7", apply_benzi=True), "掂")

        # Standard HK Traditional & BMP forms strictly outrank archaic/rare-plane glyphs
        archaic_checks = [
            ("wai", "為", "爲"),
            ("go", "個", "个"),
            ("ko", "個", "个"),
            ("jung", "眾", "衆"),
            ("chung", "眾", "衆"),
            ("hek", "吃", "喫"),
            ("ngaak", "額", "\U000279a0"),
            ("ngak", "額", "\U000279a0"),
            ("dim", "店", "\U00020da7"),
            ("ye", "野", "㘃"),
            ("ye", "夜", "㘃"),
            ("kwan", "坤", "\U0002797a"),
            ("kwan", "昆", "\U0002797a"),
            ("duk", "毒", "㧻"),
        ]
        for key, std_ch, archaic_ch in archaic_checks:
            vals = entries.get(key, [])
            self.assertIn(std_ch, vals, f"Expected standard char {std_ch} under {key!r}")
            if archaic_ch in vals:
                with self.subTest(key=key, std=std_ch, archaic=archaic_ch):
                    self.assertLess(
                        vals.index(std_ch),
                        vals.index(archaic_ch),
                        f"{std_ch} must outrank {archaic_ch} under {key!r}",
                    )

    def test_colloquial_morpheme_benchmark_and_hk_variant_rankings(self) -> None:
        entries = self.parsed["entries"]

        # 1. All 7 benchmark characters stay on Page 1 (#1..#10, 0-based index < 10).
        page1_benchmarks = [
            ("kwan", "關"), ("gwaan", "關"), ("gwan", "關"), ("guan", "關"),
            ("pak", "柏"), ("paak", "柏"),
            ("chi", "志"), ("ji", "志"), ("zi", "志"),
            ("ka", "家"), ("ga", "家"), ("gaa", "家"),
            ("pan", "賓"), ("ban", "賓"),
            ("kit", "傑"), ("git", "傑"),
            ("chun", "俊"), ("jeun", "俊"), ("zeon", "俊"), ("jun", "俊"),
        ]
        for key, ch in page1_benchmarks:
            vals = entries.get(key, [])
            with self.subTest(benchmark_key=key, char=ch):
                self.assertIn(ch, vals)
                self.assertLess(vals.index(ch), 10, f"Expected {ch} on Page 1 under {key!r}, got #{vals.index(ch) + 1}")

        # 2. Active colloquial HK readings (`>= 5%` Rime + YuetYam head + >= 20 phrases) stay on Page 1.
        for key in ("caang", "chaang"):
            vals = entries.get(key, [])
            self.assertIn("撐", vals)
            idx_caang = vals.index("撐")
            self.assertLess(idx_caang, 5, f"Expected 撐 in top 5 under {key!r}, got #{idx_caang + 1}")
            for lower_ch in ("餐", "棖", "倀", "鋥", "鍠", "撑"):
                if lower_ch in vals:
                    self.assertLess(idx_caang, vals.index(lower_ch), f"撐 must outrank {lower_ch} under {key!r}")
        for key, ch in (("seng", "聲"), ("ceng", "請"), ("geng", "驚"), ("meng", "命")):
            vals = entries.get(key, [])
            self.assertIn(ch, vals)
            self.assertLess(vals.index(ch), 10, f"Expected colloquial {ch} on Page 1 under {key!r}")

        # 3. Bound morpheme `麼` stays in top 6 of `moh`, strictly ahead of `仫` and `耱`.
        moh_vals = entries.get("moh", [])
        self.assertIn("麼", moh_vals)
        idx_moh = moh_vals.index("麼")
        self.assertLess(idx_moh, 6, f"Expected 麼 in top 6 of 'moh', got #{idx_moh + 1}")
        for obscure in ("仫", "耱"):
            self.assertLess(idx_moh, moh_vals.index(obscure), f"麼 must outrank {obscure} under 'moh'")

        # 4. Everyday HK standard forms outrank orthodox variants (`床 > 牀`, `群 > 羣`) and co-standard `恒` sits beside `恆`.
        for key in ("cong", "chong"):
            vals = entries.get(key, [])
            self.assertLess(vals.index("床"), 10, f"Expected 床 on Page 1 under {key!r}")
            self.assertLess(vals.index("床"), vals.index("牀"), f"床 must outrank 牀 under {key!r}")
        kwan_vals = entries.get("kwan", [])
        self.assertLess(kwan_vals.index("群"), 10, "Expected 群 on Page 1 under 'kwan'")
        self.assertLess(kwan_vals.index("群"), kwan_vals.index("羣"), "群 must outrank 羣 under 'kwan'")
        hang_vals = entries.get("hang", [])
        han_vals = entries.get("han", [])
        self.assertLess(hang_vals.index("恒"), 10, "Expected 恒 on Page 1 under 'hang'")
        self.assertLess(han_vals.index("恒"), 30, "Expected 恒 in top 30 under coda-merged 'han'")

        # 5. Everyday HK single -o ([ou]), voiced single-a ([aː]), -ueng, [oŋ]/[ok], -ck & Kongish rimes land on Page 1.
        everyday_page1 = [
            ("ho", "好"), ("go", "高"), ("do", "都"), ("do", "到"),
            ("bo", "部"), ("bo", "報"), ("jo", "做"), ("jo", "早"),
            ("dai", "大"), ("gai", "街"), ("dan", "但"), ("ban", "班"),
            ("bat", "八"), ("bak", "白"), ("bak", "百"), ("bau", "包"),
            ("shueng", "想"), ("chueng", "張"), ("jueng", "張"),
            ("lueng", "兩"), ("yueng", "樣"), ("hueng", "香"),
            ("dong", "東"), ("gong", "工"), ("long", "龍"), ("hong", "紅"),
            ("jong", "中"), ("yong", "用"), ("fok", "服"), ("fok", "福"),
            ("lok", "六"), ("dok", "讀"), ("ok", "屋"),
            ("tuck", "德"), ("lock", "樂"), ("jer", "啫"), ("chea", "謝"),
        ]
        for key, ch in everyday_page1:
            vals = entries.get(key, [])
            with self.subTest(everyday_page1_key=key, char=ch):
                self.assertIn(ch, vals)
                self.assertLess(
                    vals.index(ch),
                    10,
                    f"Expected everyday HK {ch} on Page 1 under {key!r}, got #{vals.index(ch) + 1}",
                )

    def test_jyutping_demoted_last_behind_yale_and_hk_habits(self) -> None:
        entries = self.parsed["entries"]

        # 1. Table-wide BMP/HKSCS-before-rare-plane invariant across every key.
        for key, vals in entries.items():
            seen_rare = False
            for idx, ch in enumerate(vals):
                is_rare = builder.is_rare_cjk_plane(ch) and ch not in builder.COMMON_HK_HKSCS_CHARS
                if is_rare:
                    seen_rare = True
                elif seen_rare:
                    self.fail(
                        f"BMP/HKSCS char {ch} appeared after rare-plane char at #{idx + 1} under {key!r}"
                    )

        # 2. On all 15 colliding `j-` keys, Yale / Sidney Lau / HK habitual BMP entries
        # (including low-scoring, minor, and habitual tail words) strictly outrank every
        # LSHK Jyutping / academic `j = /j/` BMP entry with zero interleaving.
        # Across the 14 colliding keys with < 256 tier-0 BMP entries, demoted Jyutping BMP
        # words stay within KeyKeyWin's 256-candidate Space window; on `ji`, Yale `zi`
        # alone has 274 legitimate tier-0 BMP entries so Jyutping `依` follows at #275
        # while staying #1 on `yi` and `yee`.
        colliding_j_checks = [
            (
                "ji",
                ("知", "志"),
                ("知", "字", "之", "志", "子", "址", "仔", "孖", "質", "氏", "識", "遲"),
                ("依", "而", "以", "二"),
                False,
            ),
            (
                "jau",
                ("就", "走", "周", "酒", "州"),
                ("就", "走", "周", "酒", "州", "肘", "帚", "驟", "啄"),
                ("有", "友", "又"),
                True,
            ),
            (
                "jan",
                ("真", "陣", "震", "珍", "鎮"),
                ("真", "陣", "震", "珍", "鎮", "甄", "疹", "診", "陳"),
                ("人", "因"),
                True,
            ),
            (
                "jat",
                ("疾", "質", "姪", "窒"),
                ("疾", "質", "姪", "窒"),
                ("一", "日"),
                True,
            ),
            (
                "jiu",
                ("照", "招", "趙", "朝"),
                ("照", "招", "趙", "朝"),
                ("要",),
                True,
            ),
            (
                "je",
                ("啫", "謝", "姐", "借", "者", "遮"),
                ("啫", "謝", "姐", "借", "者", "遮", "堵", "闍", "姊"),
                ("嘢", "野"),
                True,
            ),
            (
                "jyu",
                ("住", "豬", "主"),
                ("住", "豬", "主", "貯"),
                ("語", "魚"),
                True,
            ),
            (
                "jyun",
                ("轉", "專", "尊"),
                ("轉", "專", "尊"),
                ("完", "元"),
                True,
            ),
            (
                "jyut",
                ("絕", "拙"),
                ("絕", "拙"),
                ("月", "粵"),
                True,
            ),
            (
                "joeng",
                ("張", "將"),
                ("張", "將"),
                ("羊", "楊"),
                True,
            ),
            (
                "joek",
                ("着", "雀", "爵"),
                ("着", "雀", "爵", "桌", "鵲", "灼", "卓", "著"),
                ("若", "約"),
                True,
            ),
            (
                "jing",
                ("正", "整", "政"),
                ("正", "整", "政", "靚", "剩", "鄭", "踐"),
                ("應", "英"),
                True,
            ),
            (
                "jin",
                ("剪", "箭", "戰", "展"),
                ("剪", "箭", "戰", "展"),
                ("現", "言"),
                True,
            ),
            (
                "jung",
                ("中", "仲", "重", "眾"),
                ("中", "仲", "重", "眾"),
                ("用", "容"),
                True,
            ),
            (
                "juk",
                ("捉", "足", "竹"),
                ("捉", "足", "竹", "屬", "贖", "簇"),
                ("肉", "玉"),
                True,
            ),
        ]
        for key, page1_chars, primary_chars, jp_chars, expect_within_256 in colliding_j_checks:
            vals = entries.get(key, [])
            with self.subTest(colliding_key=key):
                for ch in page1_chars:
                    self.assertIn(ch, vals, f"{ch} missing from {key!r}")
                    self.assertLess(
                        vals.index(ch),
                        10,
                        f"Expected {ch} on Page 1 under {key!r}, got #{vals.index(ch) + 1}",
                    )
                for jp_ch in jp_chars:
                    self.assertIn(jp_ch, vals, f"Demoted Jyutping {jp_ch} missing from {key!r}")
                    jp_idx = vals.index(jp_ch)
                    if expect_within_256:
                        self.assertLess(
                            jp_idx,
                            256,
                            f"Demoted Jyutping {jp_ch} fell past KeyKeyWin 256 cap on {key!r}: #{jp_idx + 1}",
                        )
                    for pri_ch in primary_chars:
                        self.assertIn(pri_ch, vals, f"{pri_ch} missing from {key!r}")
                        self.assertLess(
                            vals.index(pri_ch),
                            jp_idx,
                            f"{pri_ch} must outrank demoted Jyutping {jp_ch} under {key!r}",
                        )
                    for rare_idx, cand in enumerate(vals):
                        if builder.is_rare_cjk_plane(cand) and cand not in builder.COMMON_HK_HKSCS_CHARS:
                            self.assertLess(
                                jp_idx,
                                rare_idx,
                                f"Demoted Jyutping {jp_ch} must outrank rare-plane {cand} under {key!r}",
                            )
                            break

        # On `ji`, all 274 non-Jyutping `zi` BMP entries precede Jyutping `依` (#275).
        self.assertEqual(entries["ji"].index("依"), 274)

        # 3. Zero-interleaving rare-plane ordering: tier-2 (non-Jyutping rare-plane) strictly
        # precedes tier-3 (Jyutping/academic-`j` rare-plane).
        rare_pair_checks = [
            ("joeng", ("䊢", "㯑"), ("䇦", "𡏆")),
            ("joek", ("㒂", "𤏲"), ("㜰", "䤀")),
            ("ji", ("䟡", "𢆶", "㞢", "䚦"), ("𠲖", "㐆", "䰮")),
        ]
        for key, non_jp_rare, jp_rare in rare_pair_checks:
            vals = entries.get(key, [])
            with self.subTest(rare_key=key):
                for non_ch in non_jp_rare:
                    self.assertIn(non_ch, vals, f"{non_ch} missing from {key!r}")
                    for jp_ch in jp_rare:
                        self.assertIn(jp_ch, vals, f"{jp_ch} missing from {key!r}")
                        self.assertLess(
                            vals.index(non_ch),
                            vals.index(jp_ch),
                            f"Non-Jyutping rare {non_ch} must outrank Jyutping rare {jp_ch} under {key!r}",
                        )

        for key, non_jp_ref, jp_ref in (
            ("ji", "zi", "yi"),
            ("joeng", "zoeng", "yeung"),
            ("joek", "zoek", "yeuk"),
        ):
            vals = entries.get(key, [])
            non_set = set(entries.get(non_jp_ref, []))
            jp_set = set(entries.get(jp_ref, []))
            rare_positions = [
                (idx, ch)
                for idx, ch in enumerate(vals)
                if builder.is_rare_cjk_plane(ch) and ch not in builder.COMMON_HK_HKSCS_CHARS
            ]
            only_non = [idx for idx, ch in rare_positions if ch in non_set and ch not in jp_set]
            only_jp = [idx for idx, ch in rare_positions if ch in jp_set and ch not in non_set]
            with self.subTest(rare_disjoint_key=key):
                self.assertTrue(only_non and only_jp)
                self.assertLess(
                    max(only_non),
                    min(only_jp),
                    f"Rare-plane tier interleaving detected on {key!r}",
                )

        # 4. EduHK academic `j*` keys remain accommodated.
        for key, ch in (
            ("jy", "魚"), ("jyue", "魚"),
            ("jyn", "元"), ("jyuen", "元"),
            ("jyt", "月"), ("jyuet", "月"),
        ):
            with self.subTest(eduhk_j_key=key, char=ch):
                self.assertIn(ch, entries.get(key, []), f"{ch} missing from EduHK key {key!r}")

        # 5. Pure-Jyutping keys preserve natural Page-1 rankings (including `zo` untouched by Tier-0 `ou -> o`).
        for key, ch in (
            ("zi", "志"), ("zeon", "俊"), ("zo", "咗"), ("heoi", "去"), ("keoi", "佢"),
            ("ceot", "出"), ("zoeng", "張"), ("coeng", "長"),
        ):
            vals = entries.get(key, [])
            with self.subTest(pure_jp_key=key, char=ch):
                self.assertIn(ch, vals, f"{ch} missing from pure-Jyutping key {key!r}")
                self.assertLess(vals.index(ch), 10, f"Expected {ch} on Page 1 under {key!r}")
        self.assertEqual(entries["zo"].index("咗"), 0, "Expected pure-Jyutping 'zo' to keep 咗 at #1")

        # 6. Yale / HK `y-` keys keep their natural Page-1 rankings.
        for key, ch in (
            ("yi", "依"), ("yee", "依"), ("yau", "有"), ("yan", "人"), ("yat", "一"),
            ("yiu", "要"), ("ye", "嘢"), ("yu", "魚"), ("yuen", "完"),
            ("yuet", "月"), ("yeung", "楊"),
        ):
            vals = entries.get(key, [])
            with self.subTest(yale_y_key=key, char=ch):
                self.assertIn(ch, vals, f"{ch} missing from Yale/HK key {key!r}")
                self.assertLess(vals.index(ch), 10, f"Expected {ch} on Page 1 under {key!r}")

    def test_historical_1888_sr_1947_meyer_wempe_and_ed_ccc_rules(self) -> None:
        entries = self.parsed["entries"]

        # 1. 1888 Standard Romanization & 1935/1947 Meyer-Wempe long `aa*` under voiceless stops/sibilants
        for key, ch in (
            ("paak", "百"), ("paak", "白"),
            ("taai", "大"), ("taan", "單"),
            ("kaai", "街"), ("kaan", "間"),
            ("kwaan", "關"),
            ("tsaam", "站"), ("chaam", "站"),
            ("shaam", "三"), ("shaan", "山"),
        ):
            with self.subTest(long_aa_key=key, char=ch):
                self.assertIn(ch, entries.get(key, []), f"{ch} missing from 1888 SR/MW key {key!r}")

        # Negative precision guard: short [ɐ] words must not leak into long `aa*` keys
        for key, forbidden_ch in (("paak", "北"), ("shaan", "新"), ("shaam", "心")):
            with self.subTest(short_a_guard_key=key, char=forbidden_ch):
                self.assertNotIn(
                    forbidden_ch,
                    entries.get(key, []),
                    f"Short-[ɐ] char {forbidden_ch} leaked into long-aa key {key!r}",
                )

        # 2. Historical [ɔm]/[ɔp] -> modern [ɐm]/[ɐp] preserved on velar/glottal/zero initials (`-om`/`-op`)
        for key, ch in (
            ("hom", "磡"), ("hom", "堪"), ("hom", "含"),
            ("hop", "合"),
            ("kom", "柑"), ("kom", "甘"),
            ("kop", "鴿"),
            ("om", "庵"), ("op", "噏"),
        ):
            with self.subTest(om_op_key=key, char=ch):
                self.assertIn(ch, entries.get(key, []), f"{ch} missing from historical key {key!r}")

        # 3. 1888 SR & 1947 MW unspelt [j] (`i`, `iu`, `im`, `in`, `ip`, `it`, `ue`, `uen`, `uet`) & pre-1960 `un`
        for key, ch in (
            ("i", "衣"), ("i", "醫"), ("i", "意"),
            ("iu", "姚"), ("iu", "要"),
            ("im", "嚴"), ("in", "賢"), ("ip", "葉"), ("it", "熱"),
            ("ue", "余"), ("uen", "袁"), ("uet", "月"),
            ("un", "元"), ("un", "袁"),
        ):
            with self.subTest(unspelt_j_key=key, char=ch):
                self.assertIn(ch, entries.get(key, []), f"{ch} missing from unspelt-j key {key!r}")

        # 4. 1888 SR & 1947 MW unspelt [w] (`oo`, `ooi`, `oon`, `oot`)
        for key, ch in (
            ("oo", "胡"), ("ooi", "會"), ("oon", "碗"), ("oon", "換"), ("oot", "活"),
        ):
            with self.subTest(unspelt_w_key=key, char=ch):
                self.assertIn(ch, entries.get(key, []), f"{ch} missing from unspelt-w key {key!r}")

        # 5. 1935/1947 Meyer-Wempe `oeh` & Sidney Lau `euh` for [œː]
        for key, ch in (
            ("hoeh", "靴"), ("koeh", "鋸"), ("toeh", "朵"),
            ("heuh", "靴"), ("geuh", "鋸"), ("deuh", "朵"),
        ):
            with self.subTest(oe_key=key, char=ch):
                self.assertIn(ch, entries.get(key, []), f"{ch} missing from [œː] key {key!r}")

        # 6. Mid-20th-century HK code-book & place/personal-name [ɐ] -> `-un/-ut`, `-en`, `-eng`
        for key, ch in (
            ("sun", "新"), ("shun", "新"),
            ("chun", "陳"), ("chun", "真"), ("tsun", "真"),
            ("mun", "民"), ("wun", "雲"),
            ("bun", "濱"), ("pun", "賓"),
            ("kwun", "君"),
            ("kut", "吉"), ("put", "畢"),
            ("shut", "實"), ("sut", "實"), ("yut", "日"),
            ("heng", "恆"), ("heng", "恒"), ("heng", "杏"),
            ("sen", "晨"), ("teng", "鄧"),
        ):
            with self.subTest(hk_short_a_key=key, char=ch):
                self.assertIn(ch, entries.get(key, []), f"{ch} missing from HK [ɐ] key {key!r}")

        # 7. HKID English-orthography codas (`-ik -> -ick`, `-e -> -eah`)
        for key, ch in (("yick", "益"), ("yick", "易"), ("cheah", "謝")):
            with self.subTest(hk_coda_key=key, char=ch):
                self.assertIn(ch, entries.get(key, []), f"{ch} missing from HK coda key {key!r}")

    def test_readme_bilingual_visual_assets_and_cta_integrity(self) -> None:
        self.assertTrue(README_EN_PATH.is_file(), "Missing bilingual README.en.md")
        self.assertFalse(
            (REPO_ROOT / "README.zh-HK.md").exists(),
            "Retired README.zh-HK.md must not exist after Chinese-default swap",
        )
        self.assertTrue(ASSETS_DIR.is_dir(), "Missing local visual assets directory docs/assets/")

        # /impeccable released cleanly: zero website-design scaffolding in repo
        for retired_impeccable in ("PRODUCT.md", "DESIGN.md", ".impeccable"):
            self.assertFalse(
                (REPO_ROOT / retired_impeccable).exists(),
                f"Retired /impeccable artifact must not exist: {retired_impeccable}",
            )

        # Retired nerdy/legacy assets must stay absent
        for retired_svg in (
            "newyale-logo.svg",
            "hero-showcase.svg",
            "architecture-overview.svg",
            "badge-python-en.svg",
            "badge-python-zh.svg",
            "badge-community-en.svg",
            "badge-community-zh.svg",
        ):
            self.assertFalse(
                (ASSETS_DIR / retired_svg).exists(),
                f"Retired legacy/nerdy SVG asset must not exist: docs/assets/{retired_svg}",
            )

        cin_sha256 = hashlib.sha256(self.raw_bytes).hexdigest()
        entries = self.parsed["entries"]
        quick_example_checks = (
            ("gwaan", "關", 1, "<kbd>gwaan</kbd> <sub>#1</sub>"),
            ("kwan", "關", 2, "<kbd>kwan</kbd> <sub>#2</sub>"),
            ("gwan", "關", 2, "<kbd>gwan</kbd> <sub>#2</sub>"),
            ("kwaan", "關", 1, "<kbd>kwaan</kbd> <sub>#1</sub>"),
            ("guan", "關", 1, "<kbd>guan</kbd> <sub>#1</sub>"),
            ("ho", "好", 1, "<kbd>ho</kbd> <sub>#1</sub>"),
            ("go", "高", 6, "<kbd>go</kbd> <sub>#6</sub>"),
            ("do", "都", 1, "<kbd>do</kbd> <sub>#1</sub>"),
            ("dai", "大", 1, "<kbd>dai</kbd> <sub>#1</sub>"),
            ("shueng", "想", 1, "<kbd>shueng</kbd> <sub>#1</sub>"),
            ("jeun", "俊", 1, "<kbd>jeun</kbd> <sub>#1</sub>"),
            ("chun", "俊", 2, "<kbd>chun</kbd> <sub>#2</sub>"),
            ("jun", "俊", 2, "<kbd>jun</kbd> <sub>#2</sub>"),
            ("dzoen", "俊", 1, "<kbd>dzoen</kbd> <sub>#1</sub>"),
            ("zeon", "俊", 1, "<kbd>zeon</kbd> <sub>#1</sub>"),
            ("hom", "磡", 9, "<kbd>hom</kbd> <sub>#9</sub>"),
            ("iu", "姚", 6, "<kbd>iu</kbd> <sub>#6</sub>"),
            ("sun", "新", 1, "<kbd>sun</kbd> <sub>#1</sub>"),
            ("choy", "蔡", 10, "<kbd>choy</kbd> <sub>#10</sub>"),
            ("lei", "你", 1, "<kbd>lei</kbd>/<kbd>li</kbd>/<kbd>lee</kbd> <sub>#1</sub>"),
            ("li", "你", 1, "<kbd>lei</kbd>/<kbd>li</kbd>/<kbd>lee</kbd> <sub>#1</sub>"),
            ("lee", "你", 1, "<kbd>lei</kbd>/<kbd>li</kbd>/<kbd>lee</kbd> <sub>#1</sub>"),
            ("sit", "識", 2, "<kbd>sit</kbd> <sub>#2</sub>"),
            ("saan", "生", 4, "<kbd>saan</kbd> <sub>#4</sub>"),
        )

        readme_specs = (
            (
                "README.md",
                README_PATH,
                "## 作者",
                "README.en.md",
                (
                    "docs/assets/logo.png",
                    "docs/assets/hero-showcase.png",
                    "docs/assets/star-banner-zh.svg",
                    "docs/assets/architecture-overview-zh.svg",
                    "docs/assets/badge-star-zh.svg",
                    "docs/assets/badge-watch-zh.svg",
                    "docs/assets/badge-sister-zh.svg",
                    "docs/assets/badge-habits-zh.svg",
                    "docs/assets/badge-coverage-zh.svg",
                    "docs/assets/badge-cleanroom-zh.svg",
                    "docs/assets/badge-license.svg",
                    "docs/assets/badge-lang-en.svg",
                ),
            ),
            (
                "README.en.md",
                README_EN_PATH,
                "## Author",
                "README.md",
                (
                    "docs/assets/logo.png",
                    "docs/assets/hero-showcase.png",
                    "docs/assets/star-banner-en.svg",
                    "docs/assets/architecture-overview-en.svg",
                    "docs/assets/badge-star-en.svg",
                    "docs/assets/badge-watch-en.svg",
                    "docs/assets/badge-sister-en.svg",
                    "docs/assets/badge-habits-en.svg",
                    "docs/assets/badge-coverage-en.svg",
                    "docs/assets/badge-cleanroom-en.svg",
                    "docs/assets/badge-license.svg",
                    "docs/assets/badge-lang-zh.svg",
                ),
            ),
        )

        forbidden_palette = (
            "#2d1b4e", "#3b1f68", "#7c3aed", "#4c2882", "#5b21b6",                                  # KeyKeyWin purple
            "#555555", '"#555"', "#0d3b66", "#0e7490", "#d97706",                                   # Dull/nerdy colors
            "#ff5a36", "#ff4d38", "#ff6b2b", "#ff5639", "#ffb800", "#f59e0b", "#f97316", "#ea580c", # Orange/amber
            "#0066ff", "#00b8ff", "#00b87c", "#0ea5e9", "#e11d48",                                  # Neon/cyber 2020s
        )

        referenced_assets: set[str] = set()
        for label, path, author_heading, sibling_readme, required_assets in readme_specs:
            text = path.read_text(encoding="utf-8")
            text_low = text.lower()
            with self.subTest(readme=label):
                self.assertIn(cin_sha256, text, f"Stale or missing NewYale.cin SHA-256 in {label}")
                self.assertIn(
                    f"{len(self.raw_bytes):,}",
                    text,
                    f"Stale or missing NewYale.cin byte count in {label}",
                )
                self.assertIn(
                    f'href="{sibling_readme}"',
                    text,
                    f"Missing cross-language link to {sibling_readme} in {label}",
                )
                self.assertNotIn(
                    "README.zh-HK.md",
                    text,
                    f"Stale README.zh-HK.md reference found in {label}",
                )
                self.assertIn("https://github.com/keithligh/NewYale", text)
                self.assertIn("https://github.com/keithligh/NewYale/releases", text)
                self.assertNotIn("https://github.com/keithligh/NewYale/subscription", text)
                self.assertIn("https://github.com/keithligh/KeyKeyWin", text)

                # Editorial luxury GitHub showcase structure (matching/surpassing KeyKeyWin)
                self.assertIn('<div align="center">', text, f"Missing centered editorial hero in {label}")
                self.assertIn("<kbd>", text, f"Missing tactile <kbd> keystroke micro-UI in {label}")
                self.assertIn("<details>", text, f"Missing <details> progressive disclosure in {label}")
                self.assertNotIn("```mermaid", text_low, f"Raw Mermaid flowchart found in {label}; use architecture-overview SVG")

                # Anti-AI-slop accent-bar & zero-em-dash / zero-double-dash prose guard
                self.assertNotIn("\u2014", text, f"Em-dash (U+2014) found in {label}")
                self.assertNotIn("\u2015", text, f"Horizontal bar (U+2015) found in {label}")
                in_fence = False
                for lineno, raw_line in enumerate(text.splitlines(), 1):
                    stripped_line = raw_line.strip()
                    if stripped_line.startswith("```"):
                        in_fence = not in_fence
                        continue
                    if not in_fence:
                        self.assertFalse(
                            raw_line.lstrip().startswith(">"),
                            f"Left-border blockquote/accent-bar line found in {label}:{lineno}: {raw_line!r}",
                        )
                        is_hr = stripped_line == "---"
                        is_table_sep = stripped_line.startswith("|") and set(stripped_line) <= set("|-: ")
                        is_html_comment = stripped_line.startswith("<!--") and stripped_line.endswith("-->")
                        if not (is_hr or is_table_sep or is_html_comment):
                            self.assertNotIn(
                                "--",
                                raw_line,
                                f"Double dash '--' found in prose at {label}:{lineno}: {raw_line!r}",
                            )

                for bad_hex in forbidden_palette:
                    self.assertNotIn(bad_hex, text_low, f"Forbidden color {bad_hex} found in {label}")

                # Zero external badge hosts (local self-contained assets for private repo safety)
                for external_host in ("shields.io", "badgen.net"):
                    self.assertNotIn(external_host, text_low, f"External badge host {external_host!r} in {label}")

                # Mandatory creator attribution above the first horizontal rule AND in Author section
                top_block = text.split("\n---\n", 1)[0]
                self.assertIn(author_heading, text, f"Missing {author_heading!r} section in {label}")
                author_block = text.split(author_heading, 1)[1].split("\n---\n", 1)[0]
                for section_name, section_text in (("top block", top_block), (author_heading, author_block)):
                    self.assertIn("created by", section_text.lower(), f"Missing 'created by' in {label} {section_name}")
                    for token in REQUIRED_CREATOR_TOKENS:
                        self.assertIn(token, section_text, f"Missing {token!r} in {label} {section_name}")

                # License & branding firewall checks
                for token in EXCLUDED_PROJECTS:
                    self.assertNotIn(token.lower(), text_low, f"Excluded project {token!r} in {label}")
                for lic in EXCLUDED_LICENSES:
                    self.assertNotIn(lic.lower(), text_low, f"Excluded license {lic!r} in {label}")
                for brand in DISALLOWED_BRANDING:
                    self.assertNotIn(brand.lower(), text_low, f"Disallowed branding {brand!r} in {label}")

                # Live Page-1 (<= 10) verification of every Quick Examples rank against NewYale.cin
                for key, ch, expected_rank, expected_snippet in quick_example_checks:
                    actual_rank = entries[key].index(ch) + 1
                    self.assertEqual(actual_rank, expected_rank)
                    self.assertLessEqual(actual_rank, 10, f"Quick example {key!r}->{ch} is not Page 1 (#{actual_rank})")
                    self.assertIn(expected_snippet, text, f"Missing verified rank {expected_snippet!r} in {label}")
                self.assertEqual(entries["ngo"].index("我") + 1, 1)
                self.assertEqual(len(entries["ngo"]), 156)
                self.assertIn("`156`", text, f"Missing verified 156-entry equivalence figure in {label}")

                # Visual asset references
                found_assets = set(ASSET_REF_RE.findall(text))
                self.assertEqual(
                    found_assets,
                    set(required_assets),
                    f"Unexpected asset references in {label}: extra={sorted(found_assets - set(required_assets))}, "
                    f"missing={sorted(set(required_assets) - found_assets)}",
                )
                referenced_assets.update(found_assets)

                # Every internal #anchor link must resolve to an actual GitHub heading slug
                valid_slugs = github_heading_slugs(text)
                anchors = set(HREF_ANCHOR_RE.findall(text)) | set(MD_ANCHOR_RE.findall(text))
                self.assertTrue(anchors, f"Expected quick-jump internal #anchor links in {label}")
                for anchor in anchors:
                    self.assertIn(
                        anchor,
                        valid_slugs,
                        f"Broken internal anchor #{anchor} in {label}; valid slugs: {sorted(valid_slugs)}",
                    )

        # Exact bidirectional asset set equality: 21 files (2 PNGs + 2 star banners + 2 arch cards + 15 badges), zero orphans
        disk_assets = sorted(p for p in ASSETS_DIR.iterdir() if p.is_file())
        disk_rel = {f"docs/assets/{p.name}" for p in disk_assets}
        self.assertEqual(len(disk_assets), 21, f"Expected 21 local assets in docs/assets/, found {len(disk_assets)}")
        self.assertEqual(
            disk_rel,
            referenced_assets,
            f"Mismatch between docs/assets/* and README references: "
            f"orphans={sorted(disk_rel - referenced_assets)}, missing={sorted(referenced_assets - disk_rel)}",
        )

        # Validate architectural single-keycap Harbour-Ink + Imperial Jade collar logo.png (256x256 RGBA)
        logo_path = ASSETS_DIR / "logo.png"
        self.assertTrue(logo_path.is_file(), "Missing docs/assets/logo.png")
        (
            w,
            h,
            color_type,
            corner_alphas,
            mid_edges,
            _logo_center,
            jade_pixels,
            distinct_opaque_rgb,
        ) = inspect_png_rgba(logo_path.read_bytes())
        self.assertEqual((w, h, color_type), (256, 256, 6))
        for corner, alpha in corner_alphas.items():
            self.assertEqual(alpha, 0, f"Expected transparent outer corner at {corner} in logo.png, got alpha={alpha}")
        for pt, rgba in mid_edges.items():
            er, eg, eb, ea = rgba
            self.assertEqual(ea, 255, f"Expected opaque slate housing mid-edge at {pt} in logo.png, got {rgba}")
            self.assertLess(er, 160, f"Expected non-white dark slate mid-edge (zero halo) at {pt} in logo.png, got {rgba}")
            self.assertLess(eg, 170, f"Expected non-white dark slate mid-edge (zero halo) at {pt} in logo.png, got {rgba}")
            self.assertLess(eb, 190, f"Expected non-white dark slate mid-edge (zero halo) at {pt} in logo.png, got {rgba}")
        self.assertGreaterEqual(
            jade_pixels,
            50,
            f"Expected Imperial Cantonese Jade collar pixels (>=50) in logo.png, got {jade_pixels}",
        )
        self.assertGreaterEqual(
            distinct_opaque_rgb,
            500,
            f"Expected tactile studio shading (>=500 distinct opaque RGB tones) in logo.png, got {distinct_opaque_rgb}",
        )

        # Validate wide industrial-design hero-showcase.png (1440x640 RGBA, transparent rounded corners)
        hero_path = ASSETS_DIR / "hero-showcase.png"
        self.assertTrue(hero_path.is_file(), "Missing docs/assets/hero-showcase.png")
        (
            hw,
            hh,
            h_color_type,
            h_corners,
            _h_edges,
            h_center,
            h_jade_pixels,
            h_distinct_rgb,
        ) = inspect_png_rgba(hero_path.read_bytes())
        self.assertEqual((hw, hh, h_color_type), (1440, 640, 6))
        for corner, alpha in h_corners.items():
            self.assertEqual(alpha, 0, f"Expected transparent rounded corner at {corner} in hero-showcase.png, got alpha={alpha}")
        self.assertEqual(h_center[3], 255, f"Expected opaque center in hero-showcase.png, got {h_center}")
        self.assertGreaterEqual(h_jade_pixels, 200, f"Expected Imperial Jade traces/collar in hero-showcase.png, got {h_jade_pixels}")
        self.assertGreaterEqual(h_distinct_rgb, 1000, f"Expected rich studio shading in hero-showcase.png, got {h_distinct_rgb}")

        # Validate all 19 SVGs (15 24px couture badges + 2 960x96 star banners + 2 1120x380 architecture cards)
        svg_ns = "{http://www.w3.org/2000/svg}"
        allowed_badge_right = {"#059669", "#047857", "#1e3a8a", "#334155"}
        disk_svgs = sorted(ASSETS_DIR.glob("*.svg"))
        self.assertEqual(len(disk_svgs), 19, f"Expected 19 SVGs in docs/assets/, found {len(disk_svgs)}")

        for svg_path in disk_svgs:
            svg_text = svg_path.read_text(encoding="utf-8")
            svg_low = svg_text.lower()
            with self.subTest(svg=svg_path.name):
                for bad_hex in forbidden_palette:
                    self.assertNotIn(bad_hex, svg_low, f"Forbidden color {bad_hex} found in {svg_path.name}")
                self.assertNotIn("· ed", svg_low, f"Undefined 'ED' jargon leaked in {svg_path.name}")
                for token in EXCLUDED_PROJECTS:
                    self.assertNotIn(token.lower(), svg_low, f"Excluded project {token!r} in {svg_path.name}")
                for lic in EXCLUDED_LICENSES:
                    self.assertNotIn(lic.lower(), svg_low, f"Excluded license {lic!r} in {svg_path.name}")
                for brand in DISALLOWED_BRANDING:
                    self.assertNotIn(brand.lower(), svg_low, f"Disallowed branding {brand!r} in {svg_path.name}")

                root = ET.fromstring(svg_text)
                self.assertEqual(root.tag, f"{svg_ns}svg", f"Root tag is not <svg> in {svg_path.name}")
                title_el = root.find(f"{svg_ns}title")
                self.assertIsNotNone(title_el, f"Missing <title> in {svg_path.name}")
                self.assertTrue((title_el.text or "").strip(), f"Empty <title> in {svg_path.name}")
                visible_svg_copy = [root.attrib.get("aria-label", ""), title_el.text or ""] + [
                    (t.text or "") for t in root.findall(f".//{svg_ns}text")
                ]
                for copy_str in visible_svg_copy:
                    self.assertNotIn("\u2014", copy_str, f"Em-dash (U+2014) found in {svg_path.name}: {copy_str!r}")
                    self.assertNotIn("\u2015", copy_str, f"Horizontal bar (U+2015) found in {svg_path.name}: {copy_str!r}")
                    self.assertNotIn("--", copy_str, f"Double dash '--' found in {svg_path.name}: {copy_str!r}")

                if svg_path.name.startswith("badge-"):
                    total_w = float(root.attrib["width"])
                    self.assertEqual(root.attrib.get("height"), "24", f"Expected couture 24px height in {svg_path.name}")
                    self.assertEqual(
                        root.attrib.get("viewBox"),
                        f"0 0 {int(total_w)} 24",
                        f"Unexpected viewBox in {svg_path.name}",
                    )
                    clip_group = root.find(f"{svg_ns}g[@clip-path]")
                    self.assertIsNotNone(clip_group, f"Missing clipped background group in {svg_path.name}")
                    bg_rects = clip_group.findall(f"{svg_ns}rect")
                    self.assertEqual(len(bg_rects), 3, f"Expected 2 couture segments + satin overlay in {svg_path.name}")
                    self.assertEqual(
                        bg_rects[0].attrib.get("fill", "").lower(),
                        "#0f172a",
                        f"Expected Deep Harbour Ink #0f172a left segment in {svg_path.name}",
                    )
                    self.assertIn(
                        bg_rects[1].attrib.get("fill", "").lower(),
                        allowed_badge_right,
                        f"Unexpected non-couture right segment color in {svg_path.name}: {bg_rects[1].attrib.get('fill')}",
                    )
                    left_w = float(bg_rects[0].attrib["width"])
                    right_w = float(bg_rects[1].attrib["width"])
                    self.assertAlmostEqual(left_w + right_w, total_w, places=1)

                    all_texts = [
                        (t.text or "").strip()
                        for t in root.findall(f".//{svg_ns}text")
                        if (t.text or "").strip()
                    ]
                    self.assertEqual(len(all_texts), 2, f"Expected 2 clean <text> nodes in {svg_path.name}")
                    left_label, right_label = all_texts[0], all_texts[1]
                    for seg_label, seg_w in ((left_label, left_w), (right_label, right_w)):
                        estimated_w = sum(
                            11.5 if ord(ch) > 0x2E80 else (7.1 if ch.isupper() else 5.9)
                            for ch in seg_label
                        )
                        self.assertLessEqual(
                            estimated_w,
                            seg_w - 8.0,
                            f"Badge {svg_path.name} label {seg_label!r} too tight: "
                            f"est={estimated_w:.1f}px vs seg_w={seg_w:.1f}px",
                        )
                elif svg_path.name.startswith("star-banner-"):
                    self.assertEqual(root.attrib.get("width"), "960", f"Unexpected width in {svg_path.name}")
                    self.assertEqual(root.attrib.get("height"), "96", f"Unexpected height in {svg_path.name}")
                    self.assertEqual(root.attrib.get("viewBox"), "0 0 960 96", f"Unexpected viewBox in {svg_path.name}")
                elif svg_path.name.startswith("architecture-overview-"):
                    self.assertEqual(root.attrib.get("width"), "1120", f"Unexpected width in {svg_path.name}")
                    self.assertEqual(root.attrib.get("height"), "380", f"Unexpected height in {svg_path.name}")
                    self.assertEqual(root.attrib.get("viewBox"), "0 0 1120 380", f"Unexpected viewBox in {svg_path.name}")
                else:
                    self.fail(f"Unexpected SVG file in docs/assets/: {svg_path.name}")


if __name__ == "__main__":
    unittest.main()
