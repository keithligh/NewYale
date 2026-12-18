"""Automated firewall, KeyKeyWin `.cin` conformance, and multi-habit Cantonese tests."""

from __future__ import annotations

import pathlib
import re
import sys
import unicodedata
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import build_newyale_cin as builder  # noqa: E402

CIN_PATH = REPO_ROOT / "NewYale.cin"
BUILDER_PATH = REPO_ROOT / "build_newyale_cin.py"
NOTICES_PATH = REPO_ROOT / "THIRD_PARTY_NOTICES.md"
README_PATH = REPO_ROOT / "README.md"

ALLOWED_LICENSES = frozenset({"MIT", "CC0-1.0", "CC-BY-4.0", "Apache-2.0"})
HEX40_RE = re.compile(r"^[0-9a-f]{40}$")
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
KEY_RE = re.compile(r"^[a-z]{1,12}$")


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
        excluded_projects = (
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
        excluded_licenses = (
            "gpl",
            "lgpl",
            "agpl",
            "odbl",
            "by-sa",
            "by-nc",
            "bsd-3-clause",
        )
        disallowed_branding = (
            "hkgov",
            "hkgcr",
            "港府",
        )
        builder_src = BUILDER_PATH.read_text(encoding="utf-8")
        readme_text = README_PATH.read_text(encoding="utf-8")
        cin_text = self.raw_bytes.decode("utf-8")

        builder_low = builder_src.lower()
        readme_low = readme_text.lower()
        cin_low = cin_text.lower()
        comments_low = comments_text.lower()

        for token in excluded_projects:
            tok_low = token.lower()
            self.assertNotIn(tok_low, builder_low, f"Excluded project found in builder: {token}")
            self.assertNotIn(tok_low, cin_low, f"Excluded project found in NewYale.cin: {token}")
            self.assertNotIn(tok_low, readme_low, f"Excluded project found in README.md: {token}")

        for lic in excluded_licenses:
            lic_low = lic.lower()
            self.assertNotIn(lic_low, builder_low, f"Excluded license found in builder: {lic}")
            self.assertNotIn(lic_low, comments_low, f"Excluded license found in NewYale.cin header: {lic}")
            self.assertNotIn(lic_low, readme_low, f"Excluded license found in README.md: {lic}")

        # Detailed license page keeps exclusions strictly inside its dedicated Section 4
        self.assertIn("## 4. Excluded Upstream Sources (Not Used)", notices_text)
        before_sec4, sec4 = notices_text.split("## 4. Excluded Upstream Sources (Not Used)", 1)
        before_sec4_low = before_sec4.lower()
        sec4_low = sec4.lower()
        for token in excluded_projects:
            tok_low = token.lower()
            self.assertNotIn(tok_low, before_sec4_low, f"Excluded project leaked above §4: {token}")
            self.assertIn(tok_low, sec4_low, f"Expected excluded project listed in §4: {token}")
        for lic in excluded_licenses:
            lic_low = lic.lower()
            self.assertNotIn(lic_low, before_sec4_low, f"Excluded license leaked above §4: {lic}")

        # Active files carry zero legacy/government-name branding
        for brand in disallowed_branding:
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
        required_creator_tokens = (
            "Keith Li",
            "https://www.linkedin.com/in/keithlihk/",
            "https://keithli.com",
            "https://github.com/keithligh/KeyKeyWin",
        )
        for surface_name, text in creator_surfaces:
            with self.subTest(creator_surface=surface_name):
                self.assertIn(
                    "created by",
                    text.lower(),
                    f"Missing 'created by' creator credit in {surface_name}",
                )
                for token in required_creator_tokens:
                    self.assertIn(
                        token,
                        text,
                        f"Missing required creator attribution {token!r} in {surface_name}",
                    )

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
            ("關", ("kwan", "gwaan")),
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
            # 1-step HK spoken lazy-sounds (懶音) — initials across Layer B renderers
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
            # 1-step HK spoken lazy-sounds (懶音) — codas (-ng<->-n, -k<->-t)
            ("han", "恒"), ("saan", "生"), ("min", "明"),
            ("sin", "成"), ("sit", "識"), ("dat", "得"),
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
            ("kwan", "關"), ("gwaan", "關"), ("guan", "關"),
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

        # 5. Pure-Jyutping keys preserve natural Page-1 rankings.
        for key, ch in (
            ("zi", "志"), ("zeon", "俊"), ("heoi", "去"), ("keoi", "佢"),
            ("ceot", "出"), ("zoeng", "張"), ("coeng", "長"),
        ):
            vals = entries.get(key, [])
            with self.subTest(pure_jp_key=key, char=ch):
                self.assertIn(ch, vals, f"{ch} missing from pure-Jyutping key {key!r}")
                self.assertLess(vals.index(ch), 10, f"Expected {ch} on Page 1 under {key!r}")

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


if __name__ == "__main__":
    unittest.main()
