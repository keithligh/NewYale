# Porting & Integration Guide: Adopting NewYale (`新耶魯`) Across IME Engines

**Status:** Stable v1.0.0
**Author:** King Wah (Keith) Li · 李勁華 ([keithli.com](https://keithli.com) · [LinkedIn](https://www.linkedin.com/in/keithlihk/))
**Companion Documents:** [`SPECIFICATION.md`](SPECIFICATION.md) · [`RESEARCH_METHODOLOGY.md`](RESEARCH_METHODOLOGY.md) · [`COMPLETE_REFERENCE.md`](COMPLETE_REFERENCE.md) · [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md)

`NewYale` (`新耶魯`) ships both a deterministic, zero-dependency clean-room compiler ([`build_newyale_cin.py`](../build_newyale_cin.py), **MIT License**) and a pre-compiled OpenVanilla `.cin` v1 table ([`NewYale.cin`](../NewYale.cin), **MIT** compilation / **CC-BY-4.0** Adapted Material). For the formal historical-phonological derivations and mathematical invariants justifying every tier and offset below, see [`RESEARCH_METHODOLOGY.md`](RESEARCH_METHODOLOGY.md).

Choose the integration path that fits your target platform:
- **Path A (Recommended: Native Dynamic-Learning Hosts):** Run `NewYale` inside **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)** (macOS 13+ Universal) or **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** (Windows 11 `x64`/`WOW64 x86`), where it ships built-in and pairs with offline SQLite WAL dynamic frequency learning.
- **Path B (Universal `.cin` & Table Hosts):** Import `NewYale.cin` into OpenVanilla, LIME HD, Fcitx5, IBus, or gcin/hime while preserving strict 4-tier monotonic row order.
- **Path C (Custom Continuous / Phrase Lattice Engines):** Reuse or port the **MIT-licensed** clean-room Layer A & Layer B phonological converters directly inside a Rust, C++, Swift, or Python continuous Cantonese decoder.

---

## 1. Path A: KeyKeyMac (macOS) & KeyKeyWin (Windows 11)

Because `NewYale.cin` intentionally unifies overlapping Hong Kong spelling habits into shared plain `a–z` keys (`kwan`, `pak`, `chi`, `chun`, `go`, `ho`), dynamic user-frequency adaptation is the key ergonomic multiplier: static OS table loaders freeze candidate order forever, whereas `KeyKeyMac` and `KeyKeyWin` share the same pure-Rust engine (`EngineRust/`) with local offline SQLite WAL learning (`use_dynamic_frequency = true`) so each user's habitual character rises immediately to `#1`.

### 🍎 macOS (`KeyKeyMac`, macOS 13 Ventura+ Apple Silicon & Intel Universal)
- **Download:** https://github.com/keithligh/KeyKeyMac
- **Built-In:** Continuous **Smart Cantonese** defaults to **NewYale**, and the **`新耶魯`** single-character `.cin` table is bundled out of the box (switch via `Control + Space` / `🌐`).
- **Import Latest `NewYale.cin`:** Open **KeyKey Preferences (`KeyKeyPreferences.app`) → 通用 (Generic)** and import `NewYale.cin` in one click (preferences and personal SQLite WAL user data live in `~/Library/Application Support/KeyKey`).

### 🪟 Windows 11 (`KeyKeyWin`, `x64` & `WOW64 x86`)
- **Download:** https://github.com/keithligh/KeyKeyWin
- **Built-In:** Continuous **Smart Cantonese** defaults to **NewYale**, and the **`新耶魯`** single-character `.cin` table is bundled out of the box (switch via `Win + Space`, cycle via `Ctrl + \`).
- **Import Latest `NewYale.cin`:** Double-click `NewYale.cin` in Windows Explorer or import via **KeyKeyWin Preferences → Generic `.cin` tables**. KeyKeyWin automatically enables `ComposeWhileTyping = true`, preserves NTFS AppContainer (`ALL APPLICATION PACKAGES`) Read+Execute permissions, and reloads live.
- **Manual Placement Note:** On Windows 11, always **copy** (never move/cut) `NewYale.cin` into `%APPDATA%\KeyKey\DataTables\Generic\NewYale.cin` so inherited folder ACLs remain readable by UWP/AppContainer apps.

---

## 2. Path B: Universal `.cin` & Desktop/Mobile Table Hosts

`NewYale.cin` strictly follows OpenVanilla `.cin` v1:
- UTF-8 (no BOM), LF (`\n`) line endings, `1,566,004` bytes
- `%keyname` strictly lowercase `a..z` (`26` letters, zero numeric keynames, zero `%endkey`)
- `%selkey 1234567890` and `%auto_compose true`
- Pre-sorted 4-tier zero-interleaving `%chardef` order (`Tier 0 < Tier 1 < Tier 2 < Tier 3`, `179,651` pairs across `2,488` keys)

### Integration Notes by Host
- **OpenVanilla (macOS):** Copy `NewYale.cin` into the engine's `DataTables/Generic` folder, ensure `ComposeWhileTyping` and dynamic user-frequency learning are enabled, and reload input methods.
- **LIME HD (Android):** Import `NewYale.cin` via *Manage IM -> Custom -> Import `.cin`* and enable frequency learning in LIME settings so personal spelling preferences rise to `#1`.
- **Fcitx5 (`fcitx5-table` / `libime` on Linux):**
  1. Convert `%chardef` entries from `NewYale.cin` directly into a `libime_tabledict` source file while **preserving exact row order** (`Tier 0 < Tier 1 < Tier 2 < Tier 3`).
  2. Compile with `libime_tabledict newyale.txt newyale.main.dict` and enable Fcitx5's table auto-phrase / user-frequency learning option.
- **IBus (`ibus-table` on Linux):**
  1. Convert `%chardef` entries into `KEY\tCHAR\tFREQ`, assigning strictly descending monotonic frequencies by row position within each key so `Tier 0` strictly outranks `Tier 1`, `Tier 2`, and `Tier 3`.
  2. Compile with `ibus-table-createdb -s newyale.txt -n newyale.db` and keep `DYNAMIC_ADJUST = TRUE`.
- **gcin / hime (Linux):** Compile directly with `gcin2tab NewYale.cin` (or `hime-gtab-build`) to produce `NewYale.gtab`.

---

## 3. Path C: Embedding Clean-Room Rules in Custom Continuous / Lattice Engines

If you are building a continuous sentence or phrase-lattice Cantonese IME (such as `KeyKeyMac` and `KeyKeyWin`'s Rust `Smart Cantonese` engine, or a custom Swift/C++/TypeScript/Rime-compatible engine), you can reuse or port the **MIT-licensed** clean-room phonological converters from [`build_newyale_cin.py`](../build_newyale_cin.py) directly with zero third-party lookup tables:

1. **Internal Phonological Pivot:** Store your phrase and unigram lexicon keyed by standard toned Jyutping syllables (`base` + `tone 1–6`).
2. **Layer B Orthographic Expansion (6 Converters):**
   - `jyutping_to_yale_keys(base, tone)` (`Tier 0`)
   - `jyutping_to_sidney_lau_keys(base)` (`Tier 0`)
   - `jyutping_to_hk_habitual_keys(base)` (`Tier 0`, covering Eitel/Dyer Ball, 1888 SR, Meyer–Wempe, voiced single-`a`, acoustic `-ong/-ok`, `-ueng/-uek`, and Kongish rimes)
   - `jyutping_to_eduhk_keys(base)` (`Tier 0`, non-`j*`)
   - `jyutping_to_guangdong_keys(base)` (`Tier 0`)
   - `_render_jyutping_last_keys(base)` (`Tier 1`, strictly isolated below `Tier 0` on all `15` colliding `j-` keys while staying natural on uncontested keys like `zi`, `zeon`, `zo`, `heoi`, `keoi`, `ceot`)
3. **Layer A Bounded 1-Hop Spoken `懶音`:**
   - Apply `expand_spoken_initial_bases(base)` (`-0.60`) and `expand_spoken_coda_bases(base)` (`-0.85` on primary `0.0` non-Jyutping keys only) **strictly one hop** without initial+coda chaining.
4. **Equivalence Group & Hong Kong Orthography Hygiene:**
   - Unify `("ngo", "or", "ngoh", "ngor", "oh")` via `_unify_equivalent_key_groups`.
   - Enforce `ARCHAIC_TO_STANDARD` (`-1.25` monotone cap), `HK_COSTANDARD_PAIRS` (`恆/恒` `0.05` parity), `YUETYAM_BENZI_NORMALIZATION`, and zero-PUA NFC hygiene.
5. **Continuous Lattice Tip (Dual-Track / Tier-Aware Beam):**
   - When combining `NewYale` syllable edges inside a continuous Viterbi word lattice, keep `Tier 1` colliding `j-` Jyutping edges penalized or on a separate beam track so `ji`/`jau`/`jan` prioritize Yale/HK phrases (`知/就/真`) ahead of Jyutping (`依/有/人`) unless the user types `yi`/`yau`/`yan` or explicitly selects a Jyutping phrase.

---

## 4. Attribution & License Compliance Checklist

- **Porting only the Python/algorithmic phonological rules from `build_newyale_cin.py`:** Subject to the **MIT License** (`Copyright (c) 2026 Keith Li`, see [`LICENSE`](../LICENSE)). Retaining creator attribution (`King Wah (Keith) Li · 李勁華`) is appreciated.
- **Redistributing `NewYale.cin` or data tables derived from it:** Because `NewYale.cin` incorporates `rime/rime-cantonese` readings, downstream distribution of `NewYale.cin` is **CC-BY-4.0 Adapted Material** and MUST preserve the `CC-BY-4.0` attribution notice, license URL (`https://creativecommons.org/licenses/by/4.0/`), CanCLID / Rime Cantonese non-endorsement statement, and statement of changes carried in [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md) and the `#` header of `NewYale.cin`.
- **Verification:** Run `python build_newyale_cin.py --verify` and `python -m unittest discover -s tests -v` (`10/10 OK`) to confirm full conformance against the normative specification.
