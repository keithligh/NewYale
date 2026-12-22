<div align="center">

<img src="assets/logo.png" alt="NewYale Cantonese (新耶魯) Logo" width="108" height="108" />

# NewYale (`新耶魯`) `v1.0.0`: Complete Reference Monograph

**Consolidated Single-Document Edition: Overview (`README.en.md`), Formal Research Methodology (`RESEARCH_METHODOLOGY.md`), and Normative Specification (`SPECIFICATION.md`)**

*Type Hong Kong Cantonese the way you already spell · Six everyday Hong Kong spelling traditions + 1-hop spoken `懶音` · Zero tone numbers · Strict permissive clean-room firewall*

[![Star NewYale](assets/badge-star-en.svg)](https://github.com/keithligh/NewYale)
[![Releases](assets/badge-watch-en.svg)](https://github.com/keithligh/NewYale/releases)
[![KeyKeyWin & KeyKeyMac](assets/badge-sister-en.svg)](https://github.com/keithligh/KeyKeyWin)
[![Six Habits](assets/badge-habits-en.svg)](#six-hong-kong-spelling-traditions-and-everyday-typing-keys)
[![Lexicon](assets/badge-coverage-en.svg)](#clean-room-architecture-and-verified-sha-256-digest)
[![Clean-Room Heritage](assets/badge-cleanroom-en.svg)](#ii2-domain-i-historical-philology-of-hong-kong-cantonese-romanisation-1859-1977)
[![License](assets/badge-license.svg)](../LICENSE)
[![繁體中文](assets/badge-lang-zh.svg)](../README.md)

**Status:** Stable `v1.0.0` · **Author:** King Wah (Keith) Li · 李勁華 ([keithli.com](https://keithli.com) · [LinkedIn](https://www.linkedin.com/in/keithlihk/)) · **License:** MIT License (`NewYale.cin` CC-BY-4.0 Adapted Material; strict `MIT + CC0-1.0 + CC-BY-4.0` firewall)

**Source Authorities Consolidated Here:** [`README.en.md`](../README.en.md) · [`docs/RESEARCH_METHODOLOGY.md`](RESEARCH_METHODOLOGY.md) · [`docs/SPECIFICATION.md`](SPECIFICATION.md) · **Related:** [`docs/PORTING_GUIDE.md`](PORTING_GUIDE.md) · [`CITATION.cff`](../CITATION.cff) · [`README.md` (繁體中文)](../README.md)

<br />
<img src="assets/hero-showcase.png" alt="NewYale Multi-Habit Cantonese Input: gwaan, kwan, and guan converging effortlessly onto 關" width="100%" />

</div>

---

## Master Table of Contents

- **[Part I: System Overview, Benchmarks, Daily Usage and Four-Tier Architecture](#part-i-system-overview-benchmarks-daily-usage-and-four-tier-architecture)** *(from `README.en.md`)*
  - [Design Philosophy: Accommodate, Never Simplify](#design-philosophy-accommodate-never-simplify)
  - [Verified Cross-Method Page-1 Benchmarks](#verified-cross-method-page-1-benchmarks)
  - [Six Hong Kong Spelling Traditions and Everyday Typing Keys](#six-hong-kong-spelling-traditions-and-everyday-typing-keys)
  - [Quick Setup on macOS (KeyKeyMac) and Windows (KeyKeyWin)](#quick-setup-on-macos-keykeymac-and-windows-keykeywin)
  - [Clean-Room Architecture and Verified SHA-256 Digest](#clean-room-architecture-and-verified-sha-256-digest)
- **[Part II: Formal Research Methodology and Historical-Phonological Foundations](#part-ii-formal-research-methodology-and-historical-phonological-foundations)** *(from `docs/RESEARCH_METHODOLOGY.md`)*
  - [II.1 Epistemological Premise and Four-Stage Falsifiable Pipeline](#ii1-epistemological-premise-and-four-stage-falsifiable-pipeline)
  - [II.2 Domain I: Historical Philology of Hong Kong Cantonese Romanisation (1859-1977)](#ii2-domain-i-historical-philology-of-hong-kong-cantonese-romanisation-1859-1977)
  - [II.3 Domain II: Synchronic Hong Kong Cantonese Sound Mergers and Bounded Single-Hop Expansion](#ii3-domain-ii-synchronic-hong-kong-cantonese-sound-mergers-and-bounded-single-hop-expansion)
  - [II.4 Domain III: Cognitive-Motor Ergonomics, Toneless Modelessness and Adaptive Personalization](#ii4-domain-iii-cognitive-motor-ergonomics-toneless-modelessness-and-adaptive-personalization)
  - [II.5 Domain IV: Graphemic Collision Algebra and Four-Tier Zero-Interleaving Order](#ii5-domain-iv-graphemic-collision-algebra-and-four-tier-zero-interleaving-order)
  - [II.6 Domain V: Bimodal Corpus Forensics, Colloquial Protection and Orthographic Hygiene](#ii6-domain-v-bimodal-corpus-forensics-colloquial-protection-and-orthographic-hygiene)
  - [II.7 Domain VI: Clean-Room Provenance and Reproducible Compilation](#ii7-domain-vi-clean-room-provenance-and-reproducible-compilation)
  - [II.8 Mechanism-to-Research Traceability Matrix](#ii8-mechanism-to-research-traceability-matrix)
- **[Part III: Normative Technical Specification](#part-iii-normative-technical-specification)** *(from `docs/SPECIFICATION.md`)*
  - [III.1 Brand Identity and Scope](#iii1-brand-identity-and-scope)
  - [III.2 Internal Phonological Pivot Inventory](#iii2-internal-phonological-pivot-inventory)
  - [III.3 Two-Layer Phonological Synthesis Contract](#iii3-two-layer-phonological-synthesis-contract)
  - [III.4 Four-Tier Ranking, Corpus Scoring and Orthography Constants](#iii4-four-tier-ranking-corpus-scoring-and-orthography-constants)
  - [III.5 Normative Artifact Format and Host Conformance](#iii5-normative-artifact-format-and-host-conformance)
- **[Part IV: Concluding Synthesis, Academic Citation and Verified Bibliography](#part-iv-concluding-synthesis-academic-citation-and-verified-bibliography)**
  - [IV.1 Unified Cross-Disciplinary Synthesis and Scope Boundaries](#iv1-unified-cross-disciplinary-synthesis-and-scope-boundaries)
  - [IV.2 How to Cite (APA, Chinese Academic and BibTeX)](#iv2-how-to-cite-apa-chinese-academic-and-bibtex)
  - [IV.3 Verified Academic Bibliography, Primary Works and Standards](#iv3-verified-academic-bibliography-primary-works-and-standards)
  - [IV.4 Author and Sister Ecosystem](#iv4-author-and-sister-ecosystem)

---

## Part I: System Overview, Benchmarks, Daily Usage and Four-Tier Architecture

**NewYale (`新耶魯`)** is a 100% clean-room, multi-habit Hong Kong Cantonese phonetic standard and deterministic `.cin` compiler crafted for the offline dynamic learning engines **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)** (macOS 13+ Universal) and **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** (Windows 11 `x64` / `WOW64 x86`). It honors **「我手寫我口」** (*writing naturally as Hong Kong speaks*) by uniting six everyday Hong Kong spelling traditions plus bounded single-hop spoken `懶音` mergers in plain lowercase `a–z` keys with zero tone numbers.

<div align="center">
<a href="https://github.com/keithligh/NewYale"><img src="assets/star-banner-en.svg" alt="Star NewYale on GitHub" width="960" /></a>
</div>

---

### Design Philosophy: Accommodate, Never Simplify

- **Accommodate, never simplify:** Synthesizes Hong Kong's living romanisation traditions through systematic clean-room phonological rules rather than enforcing one orthodox classroom code or maintaining fragile manual patches (`2,488` keys · `27,050` characters · `179,651` pairs).
- **Designed for KeyKeyMac & KeyKeyWin dynamic learning:** Overlapping Hong Kong spelling habits share plain `a–z` keys; paired with local offline SQLite WAL dynamic frequency (`use_dynamic_frequency = true`), every typist finds their target character on Page 1 and watches personal choices rise immediately to `#1`.
- **Everyday Hong Kong habits first; LSHK Jyutping accommodated last:** Because academic Jyutping's `j- = /j/` convention (`jau` 有, `jan` 人, `ji` 依) collides directly with Yale and everyday English-style `j-` (`jau` 就/走, `jan` 真, `ji` 知/志), LSHK Jyutping and EduHK academic `j*` keys occupy a dedicated lowest-priority tier (`Tier 1` BMP / `Tier 3` rare-plane), leaving uncontested pure-Jyutping keys (`zi`, `zeon`, `zo`, `heoi`, `keoi`, `ceot`) on Page 1 while protecting all `15` colliding `j-` keys for Yale and everyday Hong Kong habits.

---

### Verified Cross-Method Page-1 Benchmarks

Every rank below is verified live against `NewYale.cin` (`1,566,004` bytes) before dynamic user-frequency learning begins and locked by [`tests/test_newyale_cin.py`](../tests/test_newyale_cin.py):

| Character | Traditional HK | Yale | Sidney Lau | Jyutping (Lowest Priority) |
| :---: | :--- | :--- | :--- | :--- |
| **關** | <kbd>kwan</kbd> <sub>#2 / 211</sub> | <kbd>gwaan</kbd> <sub>#1 / 27</sub> | <kbd>gwaan</kbd> <sub>#1 / 27</sub> | <kbd>gwaan</kbd> <sub>#1 / 27</sub> |
| **柏** | <kbd>pak</kbd> <sub>#10 / 172</sub> | <kbd>paak</kbd> <sub>#5 / 62</sub> | <kbd>paak</kbd> <sub>#5 / 62</sub> | <kbd>paak</kbd> <sub>#5 / 62</sub> |
| **志** | <kbd>chi</kbd> <sub>#7 / 627</sub> | <kbd>ji</kbd> <sub>#5 / 740</sub> | <kbd>ji</kbd> <sub>#5 / 740</sub> | <kbd>zi</kbd> <sub>#5 / 383</sub> |
| **家** | <kbd>ka</kbd> <sub>#1 / 106</sub> | <kbd>ga</kbd> <sub>#1 / 88</sub> | <kbd>ga</kbd> <sub>#1 / 88</sub> | <kbd>gaa</kbd> <sub>#1 / 88</sub> |
| **賓** | <kbd>pan</kbd> <sub>#10 / 257</sub> | <kbd>ban</kbd> <sub>#8 / 150</sub> | <kbd>ban</kbd> <sub>#8 / 150</sub> | <kbd>ban</kbd> <sub>#8 / 150</sub> |
| **傑** | <kbd>kit</kbd> <sub>#3 / 148</sub> | <kbd>git</kbd> <sub>#2 / 94</sub> | <kbd>git</kbd> <sub>#2 / 94</sub> | <kbd>git</kbd> <sub>#2 / 94</sub> |
| **俊** | <kbd>chun</kbd> <sub>#2 / 323</sub> | <kbd>jeun</kbd> <sub>#1 / 131</sub> | <kbd>jun</kbd> <sub>#2 / 207</sub> | <kbd>zeon</kbd> <sub>#1 / 131</sub> |

- **Additional Everyday Page-1 Highlights:** `關` ranks `#1` on <kbd>guan</kbd> (Guangdong), `#1` on <kbd>kwaan</kbd> (1888 SR/MW), and `#2` on <kbd>gwan</kbd> (voiced single-`a`); `好` ranks `#1` on <kbd>ho</kbd>; `高` `#6` on <kbd>go</kbd>; `都` `#1` on <kbd>do</kbd>; `大` `#1` on <kbd>dai</kbd>; `想` `#1` on <kbd>shueng</kbd>; `磡` `#9` on <kbd>hom</kbd>; `姚` `#6` on <kbd>iu</kbd>; `新` `#1` on <kbd>sun</kbd>; `蔡` `#10` on <kbd>choy</kbd>; `你` `#1` on <kbd>lei</kbd>/<kbd>li</kbd>/<kbd>lee</kbd>; `識` `#2` on <kbd>sit</kbd>; `生` `#4` on <kbd>saan</kbd>.
- **Exact Interchangeable Sibling Equivalence:** <kbd>ngo</kbd>, <kbd>or</kbd>, <kbd>ngoh</kbd>, <kbd>ngor</kbd>, and <kbd>oh</kbd> output the exact same `156` ordered candidates (`我` `#1`).

---

### Six Hong Kong Spelling Traditions and Everyday Typing Keys

1. **Cantonese Yale (`耶魯拼音`, Priority 1):** Toneless standard Yale, explicit open `-aa`, and low-register `-h` (`tones 4–6`).
2. **Sidney Lau (`劉錫祥拼音`, Priority 2):** Broadcast-style `-oh` (`[ɔː]`), single `-o` (`[ou]`), `-euh/-eu`, `-oo/-ooi/-oon/-oot`, `-ui/-un/-ut`, `-ue/-uen/-uet`.
3. **Traditional HK Personal/Place-Name & English-Style Habits (Priority 3):** Clean-room unification of diacritic-stripped Eitel/Dyer Ball, 1888 Standard Romanization & 1935/1947 Meyer–Wempe, voiced single-`a`, acoustic `[oŋ]/[ok]` (`-ong/-ok`), street-sign `-uck/-ock/-ick`, `-ueng/-uek` metathesis, surname rimes (`-oy, -um, -up, -ow, -oo, -or, -aw, -ay, -ew/-iew, -eong/-oeng, -ee`), and Kongish `-eah/-ea/-ur/-er`.
4. **EduHK / ILE (`教院拼音`, non-`j*`, Priority 4):** `dz-/ts-`, `-oey/-oen/-oet`, `-y/-yn/-yt`.
5. **Guangdong / Pinyin-Influenced Cantonese (Priority 5):** `gw/kw -> gu/ku`, `c/s -> q/x` before `i*/yu*`, `-aau/-au -> -ao`.
6. **LSHK Jyutping (`粵拼`) & Academic `j-` (Priority 6, Last):** Dedicated lowest-priority tier (`Tier 1` BMP / `Tier 3` rare-plane).
- **Layer A 1-Hop Spoken `懶音`:** Bidirectional `n↔l`, `ng↔∅` (`a/o/e`), `m↔ng` (non-`hm/hng`), `gw/kw↔g/k` (`o*`), and primary-only `-ng↔-n` / `-k↔-t`.

| Key | Behavior in `NewYale.cin` |
| :--- | :--- |
| <kbd>a</kbd>–<kbd>z</kbd> | Type any Cantonese syllable without tone numbers (`%auto_compose true`) |
| <kbd>1</kbd>–<kbd>9</kbd>, <kbd>0</kbd> | Invariant candidate selection while composing; digits when idle |
| <kbd>Space</kbd> | Commit highlighted candidate or advance page |
| <kbd>?</kbd> / <kbd>*</kbd> | KeyKey wildcards during composition |
| <kbd>Ctrl</kbd> + <kbd>\</kbd> | Cycle enabled KeyKey input methods |

---

### Quick Setup on macOS (KeyKeyMac) and Windows (KeyKeyWin)

- 🍎 **macOS (`KeyKeyMac`, macOS 13+ Apple Silicon & Intel Universal):** Free download at https://github.com/keithligh/KeyKeyMac. Switch via `Control + Space` / `🌐`; continuous Smart Cantonese defaults to NewYale, and the `新耶魯` single-character table is bundled (or import latest `NewYale.cin` via `KeyKeyPreferences.app → 通用`).
- 🪟 **Windows 11 (`KeyKeyWin`, `x64` & `WOW64 x86`):** Free download at https://github.com/keithligh/KeyKeyWin. Switch via `Win + Space`; continuous Smart Cantonese defaults to NewYale, and `新耶魯` is bundled (or double-click `NewYale.cin` / import via Preferences; copy to `%APPDATA%\KeyKey\DataTables\Generic\NewYale.cin` for manual placement).

---

### Clean-Room Architecture and Verified SHA-256 Digest

<p align="center">
  <img src="assets/architecture-overview-en.svg" alt="NewYale Clean-Room Phonological Synthesis and 4-Tier Zero-Interleaving Architecture" width="100%" />
</p>

| Artifact Property | Verified Value |
| :--- | :--- |
| File Path & Format | [`NewYale.cin`](../NewYale.cin) · UTF-8 (no BOM), LF (`\n`), OpenVanilla `.cin` v1 |
| Lexicon & Key Scale | `2,488` keys · `27,050` unique single characters (`18,593` BMP/HKSCS + `8,457` rare-plane) · `179,651` pairs (`130,414` BMP/HKSCS + `49,237` rare-plane) · max key length `9` |
| Byte Size & SHA-256 | `1,566,004` bytes (`~1.49 MiB`) · `96490cf63fdc0b373b754fbd6c2f7742d8b5972221b3bed51484ffe2b99e2b1a` |
| Deterministic Check | `python build_newyale_cin.py --verify` & `python -m unittest discover -s tests -v` (`10/10 OK`) |

---

## Part II: Formal Research Methodology and Historical-Phonological Foundations

### II.1 Epistemological Premise and Four-Stage Falsifiable Pipeline

`NewYale` (`新耶魯`) replaces ad-hoc manual spelling overrides with a four-stage falsifiable pipeline uniting six disciplines (historical Cantonese philology, synchronic Hong Kong sociophonetics, cognitive-motor HCI, graphemic collision algebra, bimodal corpus forensics, and clean-room IP provenance):
1. **Philological & Theoretical Derivation:** Every mapping cites a primary dictionary (1859–1977) or peer-reviewed linguistic/HCI study.
2. **Mathematical Invariant & Noise-Floor Bound:** Single-hop non-chaining expansion, strict 4-tier product order, `15,000`-rank bimodal gap filtering, and `179,651 <= 250,000` pair bound.
3. **Deterministic Clean-Room Synthesis:** Two SHA-256-pinned plain-text corpora (`yuetyam/jyutping` `CC0-1.0` + `rime/rime-cantonese` `CC-BY-4.0`) plus `MIT` baseline hygiene constants.
4. **Executable Verification:** Locked by `10` automated suites in [`tests/test_newyale_cin.py`](../tests/test_newyale_cin.py).

### II.2 Domain I: Historical Philology of Hong Kong Cantonese Romanisation (1859-1977)

Reconciling Kataoka & Lee's (2008) *"System without a System"* and Kataoka (2014) / Cheng (2014), `NewYale` demonstrates that traditional Hong Kong spellings stem from **two 19th-century missionary branches** plus modern pedagogical, acoustic, and vernacular shifts:

1. **Branch A (Continental-Vowel Diacritic-Stripped: Eitel, 1877; Dyer Ball, 1883/1888):** Stripping spiritus asper and acute vowel accents merged unaspirated/aspirated stops (`p, t, k, kw, ch/ts, s/sh`), collapsed `á/a -> a` (`0.0` offset: `kwan`, `pak`, `ka`), and produced `kwun` (`觀`).
2. **Branch B (English-Digraph Missionary: Chalmers, 1859/1870; 1888 Standard Romanization / Cowles, 1914; Meyer & Wempe, 1935/1947):** Preserved long `aa*` (`-0.30` offset: `paak`, `taai`, `kaai`, `kwaan`, `shaan`, strictly excluding short `[ɐ]` words `北/新/心`), preserved 19th-century velar/glottal/zero `[ɔm]/[ɔp]` as `-om/-op` (`-0.25/-0.30`: `hom` 磡/含, `hop` 合, `kom` 甘/柑, `om` 庵), left homorganic glides `[j]` (`i, iu, im, in, ip, it, ue, uen, uet`, pre-1960 `un`) and `[w]` (`oo, ooi, oon, oot`) unspelt (`-0.35`), and wrote `[œː]` as `oeh` (`-0.25`: `hoeh` 靴).
3. **Yale (Huang & Kok, 1958), Sidney Lau (1977), Acoustic Realizations (Bauer & Benedict, 1997; Zee, 1999) & Kongish (Wetters, 2021; Lau & de Sousa, 2022):** Yale supplies the voiced-stop backbone plus low-register `-h` (`-0.35`); Sidney Lau and acoustic `[o]` realization of `/ou/` drive single `-o` (`ho` 好, `go` 高, `do` 都, `bo` 部, `jo` 做 at `0.0`); acoustic `[oŋ]/[ok]` drives `-ong/-ok` (`-0.45`: `dong` 東, `gong` 工, `fok` 服/福, `lok` 六); voiced-initial symmetry (`_both_habitual_inits`, never emitting `z-`) covers `gwan, dai, gai, dan, ban, bat, bak, bau` (`-0.25`) while keeping pure-Jyutping `zo -> 咗 #1`; code-book/street-sign/Kongish shifts add `-un/-ut/-en/-eng`, `-uck/-ock/-ick`, `-ueng/-uek`, `-oy/-um/-up/-ow/-oo/-or/-aw/-ay/-ew/-iew/-ee`, `-eah/-ea`, `-ur/-er`.

### II.3 Domain II: Synchronic Hong Kong Cantonese Sound Mergers and Bounded Single-Hop Expansion

Empirically documented Hong Kong sound mergers (Yeung, 1980; Bourgerie, 1990; Bauer & Benedict, 1997; Zee, 1999; To, McLeod, & Cheung, 2015) are synthesized via a strictly **1-hop non-chaining operator**:

$$K_{\text{non-JP}}(b, t) = \mathcal{R}(b, t) \;\cup\; \bigcup_{b' \in \mathcal{M}_I(b)} \bigl(\mathcal{R}(b', t) - 0.60\bigr) \;\cup\; \bigcup_{b'' \in \mathcal{M}_C(b)} \bigl(\mathcal{R}_0(b'') - 0.85\bigr)$$

- Initial mergers $\mathcal{M}_I$: `n↔l`, `ng↔∅` (`a/o/e`), `m↔ng` (excluding `hm/hng`), `gw/kw↔g/k` (`o*`).
- Coda mergers $\mathcal{M}_C$: 10-pair `CODA_MERGER_MAP` (`-ng↔-n`, `-k↔-t`), restricted exclusively to primary (`0.0`) non-Jyutping keys (`Yale`, `Sidney Lau`, `Traditional HK`) with zero initial+coda chaining.
- Multi-syllable ligatures (`呎, 吋, 嗧, 瓩`): Pure-scheme `0.0`-offset Cartesian products capped at `MAX_LIGATURE_KEYS = 24` and `MAX_KEYSTROKE = 12`.

### II.4 Domain III: Cognitive-Motor Ergonomics, Toneless Modelessness and Adaptive Personalization

Grounded in Raskin (2000), Tesler (2012), Logan (1988), Salthouse (1986), and Shannon (1948):
- **Toneless Modelessness:** Pure `a..z` `%keyname`, `%selkey 1234567890`, `%auto_compose true`, zero `%endkey`.
- **Cold-Start Prior + Local Bayesian Posterior:** `NewYale.cin` supplies calibrated Page-1 cold-start priors $P_0(c \mid k)$, while `KeyKeyMac` and `KeyKeyWin` update local SQLite WAL user posteriors $P_u(c \mid k)$ offline (`use_dynamic_frequency = true`) so personal choices on shared keys rise immediately to `#1`.
- **Exact Equivalence Closure:** `_unify_equivalent_key_groups` assigns the best-`(tier, score)` union across `("ngo", "or", "ngoh", "ngor", "oh")`, guaranteeing identical `156`-entry order (`我 #1`).

### II.5 Domain IV: Graphemic Collision Algebra and Four-Tier Zero-Interleaving Order

Because Yale/Sidney Lau/HK `j- = /ts/` and LSHK Jyutping/EduHK `j- = /j/` collide across **15 keys** (`ji, jau, jan, jat, jiu, je, jyu, jyun, jyut, joeng, joek, jing, jin, jung, juk`), any finite additive score offset inside a flat sort causes high-frequency Jyutping words (`有, 一, 人, 要, 依`) to interleave ahead of legitimate Yale `/ts/` BMP words. `NewYale` solves this structurally with the 4-tier lexicographic product `(tier, -score, best_yy_rank, ord(char))` (`Tier 0 < Tier 1 < Tier 2 < Tier 3`):

- `130,414` BMP/HKSCS pairs (`18,593` unique chars) strictly precede `49,237` rare-plane pairs (`8,457` unique chars) with **`0` inversions** across all `2,488` keys.
- All `14` colliding `j-` keys with `< 256` `Tier 0` entries keep demoted `Tier 1` Jyutping heads inside the `256`-candidate `Space` window (`je #38`, `joek #51`, `jiu #58`, `jyut #58`, `jyun #62`, `joeng #73`, `jat #74`, `jyu #75`, `juk #79`, `jau #127`, `jung #136`, `jan #141`, `jing #172`, `jin #172`); on `ji`, `274` legitimate `zi` BMP words precede `依` (`#275`), while `依` stays `#1` on `yi` and `yee`.

### II.6 Domain V: Bimodal Corpus Forensics, Colloquial Protection and Orthographic Hygiene

- **Bimodal `14,374`-Rank Gap:** Across `279` unique strictly-`0%` Rime readings vs. `yuetyam/jyutping` (`185,704` lines), `27` genuine HK readings sit at `SingleRank <= 9,182`, `0` pairs occupy `[9,183, 23,555]`, `176` alphabetical *fanqie* imports start at `SingleRank >= 23,556` (line `167,938`), and `76` are absent (`YY_ZERO_PCT_ATTESTATION_MAX_RANK = 15,000`).
- **Log-Rank & Colloquial/Morpheme Protection:** $S_{\text{YY}} = \text{clip}(-2.10 - 1.25 \log_{10}(r_{\text{eff}} + 1), [-8.80, -2.10])$; active `5%` CanCLID spoken variants (`撐, 聲, 請, 驚, 命`) with `eff_rank < 15,000` and `>= 20` phrases are exempt from `-1.50` minor penalty; bound BMP morphemes with `>= 25` phrases (`麼`) receive `-6.58` floor; 0-YuetYam Rime-only BMP chars cap at `-7.40`.
- **Hong Kong Orthography & Descriptive Completeness (Trench, 1857; Landau, 2001):** Single-scalar NFC Han characters only (`0` PUA), single-scalar *benzi* normalization (`呃, 掂, 為, 偽, 眾`), `ARCHAIC_TO_STANDARD` promotion with monotone `-1.25` cap (`床 > 牀`, `群 > 羣`, `撐 > 撑`), `0.05` parity (`恆/恒`), and uncensored retention of all `27,050` attested characters including `43` `COMMON_HK_HKSCS_CHARS`.

### II.7 Domain VI: Clean-Room Provenance and Reproducible Compilation

All phonological converters are authored 100% clean-room (`MIT License`) over two SHA-256-pinned plain-text corpora (`yuetyam/jyutping` `CC0-1.0` @ `d9bcc17fa49ae3398b68cae81e2188d568f7c614` and `rime/rime-cantonese` `CC-BY-4.0` @ `259f0e48bba840c3a2e0d117539e96937f3d89bc`) plus `MIT` hygiene constants from `keithligh/KeyKeyWin`, with zero external `.cin` or name tables copied.

### II.8 Mechanism-to-Research Traceability Matrix

| Mechanism | Formal Parameter / Rule | Academic Backing | Verification Test |
| :--- | :--- | :--- | :--- |
| Two-branch HK philology | Eitel/Dyer Ball `a*` (`0.0`), 1888 SR/MW `aa*` (`-0.30`), `-om/-op`, unspelt `[j]`/`[w]`, `oeh` | Chalmers (1859/1870); Eitel (1877); Dyer Ball (1888); Meyer & Wempe (1947); Kataoka & Lee (2008); Kataoka (2014); Cheng (2014) | `test_historical_1888_sr_1947_meyer_wempe_and_ed_ccc_rules` |
| Yale, Sidney Lau, acoustic & Kongish | `-h` (`-0.35`), `[ou]->-o` (`0.0`), `[oŋ]/[ok]->-ong/-ok` (`-0.45`), voiced `a*` (`-0.25`), `-ueng/-uek`, `-eah/-ea/-er` | Huang & Kok (1958); Sidney Lau (1977); Bauer & Benedict (1997); Zee (1999); Wetters (2021); Lau & de Sousa (2022) | `test_all_hk_spelling_habits_schemes_and_lazy_sounds` |
| Bounded 1-hop `懶音` | Initial `-0.60`; 10-pair coda `-0.85` (primary non-JP only); zero 2-hop chaining | Yeung (1980); Bourgerie (1990); To, McLeod, & Cheung (2015) | `test_all_hk_spelling_habits_schemes_and_lazy_sounds` |
| Modeless `.cin` & equivalence | `%keyname a..z`, `%selkey 1234567890`, `ngo/or/ngoh/ngor/oh` `156`-entry closure | Raskin (2000); Tesler (2012); Logan (1988); Salthouse (1986); Shannon (1948) | `test_keykeywin_cin_format_conformance`, `test_ngo_or_ngoh_identical_candidates` |
| 4-tier `j-` collision order | `(tier, -score, best_yy_rank, ord(char))`, `0` inversions across `2,488` keys & `15` `j-` keys | LSHK Jyutping (1993); EduHK Chart | `test_jyutping_demoted_last_behind_yale_and_hk_habits` |
| Bimodal corpus & HK hygiene | `15,000` cutoff; `>= 5%` + `>= 20` phrases; `-6.58` floor; `-1.25` cap; `0.05` parity; `0` PUA | Trench (1857); Landau (2001); `HKSCS-2016`; `UAX #15` | `test_noise_floor_benzi_and_archaic_hygiene`, `test_colloquial_morpheme_benchmark_and_hk_variant_rankings` |
| Clean-room firewall | SHA-256-pinned `CC0-1.0` + `CC-BY-4.0`; `1,566,004` bytes verified | Reproducible computational linguistics | `test_license_firewall_and_no_excluded_credits_in_cin` |

---

## Part III: Normative Technical Specification

### III.1 Brand Identity and Scope

Canonical directives: `%ename NewYale`, `%cname 新耶魯`, `%tcname 新耶魯`, `%scname 新耶鲁`, `%encoding UTF-8`, `%selkey 1234567890`, `%auto_compose true`, `%max_keystroke 12`, zero `%endkey`, `%keyname` strictly `a..z`.

### III.2 Internal Phonological Pivot Inventory

`JYUTPING_INITIALS` (`19` overt onsets `ng, gw, kw, b, p, m, f, d, t, n, l, g, k, h, w, z, c, s, j` plus zero onset `""`), `VALID_FINALS` (`64` validated finals covering `aa`, `a`, `e`, `i`, `o`, `u`, `oe`, `eo`, `yu`, and syllabic `m/ng`), and tones `1–6`. Unrecognized toned syllables fail compilation immediately.

### III.3 Two-Layer Phonological Synthesis Contract

Full initial/final tables and exact score offsets (`0.0`, `-0.15`, `-0.25`, `-0.30`, `-0.35`, `-0.40`, `-0.45`, `-0.60`, `-0.85`) for all six Layer B renderers (`Yale`, `Sidney Lau`, `Traditional HK Two-Branch + English/Kongish`, `EduHK non-j*`, `Guangdong`, `Demoted LSHK Jyutping & Academic j*`), Layer A 1-hop mergers, multi-syllable ligatures (`MAX_LIGATURE_KEYS = 24`), and `EQUIVALENT_KEY_GROUPS` are specified normatively in [`SPECIFICATION.md`](SPECIFICATION.md) §4.

### III.4 Four-Tier Ranking, Corpus Scoring and Orthography Constants

Candidates sort strictly by `(tier, -score, best_yy_rank.get(ch, 999_999), ord(ch))` across `Tier 0` (non-Jyutping BMP + `43` `COMMON_HK_HKSCS_CHARS`), `Tier 1` (Jyutping/academic-`j*` BMP/HKSCS), `Tier 2` (non-Jyutping rare CJK Ext-A/Plane-2+), and `Tier 3` (Jyutping rare CJK Ext-A/Plane-2+), governed by `YY_ZERO_PCT_ATTESTATION_MAX_RANK = 15_000`, `YY_COLLOQUIAL_MINOR_EXEMPT_MIN_PHRASES = 20`, `RIME_COLLOQUIAL_MINOR_EXEMPT_MIN_PCT = 5.0`, `MORPHEME_PHRASE_FLOOR_MIN_COUNT = 25`, `MORPHEME_PHRASE_SCORE_FLOOR = -6.58`, `COSTANDARD_PARITY_GAP = 0.05`, `ESSENTIAL_CANTO_CHARS` (`111` reading entries), `YUETYAM_BENZI_NORMALIZATION`, and `ARCHAIC_TO_STANDARD` (`-1.25` monotone cap).

### III.5 Normative Artifact Format and Host Conformance

UTF-8 (no BOM), LF (`\n`), `1,566,004` bytes, `2,488` keys (lengths `1..9`: `8, 130, 784, 956, 464, 95, 31, 12, 8`), `27,050` unique characters, `179,651` pairs, SHA-256 `96490cf63fdc0b373b754fbd6c2f7742d8b5972221b3bed51484ffe2b99e2b1a`. Conformant hosts preserve monotonic 4-tier cold-start order, honor `%selkey 1234567890` and `%auto_compose true`, and pair with local dynamic frequency learning (`use_dynamic_frequency = true`). Certified via `python build_newyale_cin.py --verify` and `python -m unittest discover -s tests -v` (`10/10 OK`).

---

## Part IV: Concluding Synthesis, Academic Citation and Verified Bibliography

### IV.1 Unified Cross-Disciplinary Synthesis and Scope Boundaries

`NewYale` (`新耶魯`) proves that multi-habit Hong Kong Cantonese input need neither coerce speakers into one classroom scheme nor sacrifice precision, licensing cleanliness, or byte-exact reproducibility. By uniting 19th-century two-branch philology, modern acoustic and sociophonetic scholarship, bounded 1-hop `懶音` expansion, modeless ergonomic selection, four-tier zero-interleaving collision algebra, bimodal corpus forensics, and offline SQLite WAL Bayesian personalization, `NewYale` establishes a verifiable open baseline for Hong Kong Cantonese computing. Its deliberate scope boundaries (single-character `.cin` prior designed for dynamic-learning hosts and continuous Smart Cantonese engines, single-hop `懶音` cap, and 100% offline zero-telemetry determinism) make it directly replicable for longitudinal KSPC and sociophonetic user studies.

### IV.2 How to Cite (APA, Chinese Academic and BibTeX)

```text
Li, King Wah (Keith). (2026). NewYale (新耶魯): A Clean-Room Multi-Habit Hong Kong Cantonese Phonological Standard and Four-Tier Adaptive Lexicon (Version 1.0.0) [Computer software and specification]. https://github.com/keithligh/NewYale

李勁華（2026）。《新耶魯（NewYale）：開放式多習慣香港粵語音韻標準與四層零交錯確定性單字碼表》（1.0.0 版）［電腦軟件與技術規範］。https://github.com/keithligh/NewYale
```

```bibtex
@misc{li2026newyale,
  author       = {Li, King Wah (Keith)},
  title        = {{NewYale} (新耶魯): A Clean-Room Multi-Habit Hong Kong Cantonese Phonological Standard and Four-Tier Adaptive Lexicon},
  year         = {2026},
  howpublished = {\url{https://github.com/keithligh/NewYale}},
  note         = {Version 1.0.0. Author (Chinese): 李勁華. Original clean-room historical-phonological synthesis, normative specification, and deterministic compiler (MIT and CC-BY-4.0)}
}
```

### IV.3 Verified Academic Bibliography, Primary Works and Standards

- **Bauer, R. S., & Benedict, P. K. (1997).** *Modern Cantonese Phonology*. Berlin & New York: Mouton de Gruyter.
- **Bourgerie, D. S. (1990).** *A Quantitative Study of Sociolinguistic Variation in Cantonese* (Doctoral dissertation). The Ohio State University.
- **Chalmers, J. [湛約翰] (1859; 3rd ed. 1870).** *An English and Cantonese Pocket-Dictionary*. Hong Kong: London Missionary Society Press.
- **Cheng, S.-p. [鄭兆邦] (2014).** 〈港澳兩地的政府粵語拼音〉. *Newsletter of Chinese Language (中國語文通訊)*, 93(1), 27–38, CUHK.
- **Cowles, R. T. (1914).** *A Pocket Dictionary of Cantonese* (codifying 1888 *Standard Romanization*). Hong Kong: Kelly & Walsh.
- **Dyer Ball, J. [波爾] (1883; 2nd ed. 1888).** *Cantonese Made Easy*. Hong Kong: China Mail Office.
- **Eitel, E. J. [歐德理] (1877).** *A Chinese Dictionary in the Cantonese Dialect*. Hong Kong: Lane, Crawford & Co.
- **Huang, P. P.-f. [黃伯飛], & Kok, G. P. (1958).** *Speak Cantonese*. New Haven, CT: Institute of Far Eastern Languages, Yale University.
- **Kataoka, S. [片岡新] (2014).** 〈「香港政府粵語拼音」：一個亂中有序的系統〉. *Newsletter of Chinese Language (中國語文通訊)*, 93(1), 9–25, CUHK (plus CUHK historical missionary Cantonese monographs, 2022).
- **Kataoka, S. [片岡新], & Lee, C. [李燕萍] (2008).** A system without a system: Cantonese romanization used in Hong Kong place and personal names. *Hong Kong Journal of Applied Linguistics*, 11(1), 79–98.
- **Landau, S. I. (2001).** *Dictionaries: The Art and Craft of Lexicography* (2nd ed.). Cambridge University Press.
- **Lau, C. M. [劉擇明], & de Sousa, H. (2022).** The influence of orthographic repertoire on written Cantonese across different jurisdictions. *35th Paris Meeting on East Asian Linguistics (JLAO35)*, CRLAO, EHESS, Paris.
- **Lau, S. [劉錫祥] (1977).** *A Practical Cantonese-English Dictionary*. Hong Kong: Government Printer.
- **Logan, G. D. (1988).** Toward an instance theory of automatization. *Psychological Review*, 95(4), 492–527.
- **Meyer, B. F., & Wempe, T. F. (1935; 3rd ed. 1947).** *The Student's Cantonese-English Dictionary*. Hong Kong / Maryknoll, NY.
- **Raskin, J. (2000).** *The Humane Interface: New Directions for Designing Interactive Systems*. Boston, MA: Addison-Wesley.
- **Salthouse, T. A. (1986).** Perceptual, cognitive, and motoric aspects of transcription typing. *Psychological Bulletin*, 99(3), 303–319.
- **Shannon, C. E. (1948).** A mathematical theory of communication. *Bell System Technical Journal*, 27(3), 379–423.
- **Tesler, L. (2012).** A personal history of modeless text editing and cut/copy-paste. *interactions*, 19(4), 70–75.
- **The Education University of Hong Kong (EduHK), Centre for Language in Education.** *Comparative Chart of Three Romanization Systems (Yale, Sidney Lau, Meyer–Wempe)*.
- **To, C. K. S., McLeod, S., & Cheung, P. S. P. (2015).** Phonetic variations and sound changes in Hong Kong Cantonese. *Clinical Linguistics & Phonetics*, 29(5), 333–353 (`doi:10.3109/02699206.2014.1003329`).
- **Trench, R. C. (1857).** *On Some Deficiencies in Our English Dictionaries*. London: John W. Parker & Son.
- **Wetters, R. (2021).** "Kong Girl Phonetics": Loose Cantonese romanization in the 2019 Hong Kong protest movement. *Sino-Platonic Papers*, No. 317, University of Pennsylvania.
- **Yeung, H. S. W. (1980).** *Some Aspects of Phonological Variations in the Cantonese Spoken in Hong Kong* (M.A. thesis). The University of Hong Kong.
- **Zee, E. (1999).** Chinese (Hong Kong Cantonese). In *Handbook of the International Phonetic Association* (pp. 58–60). Cambridge University Press.
- **Standards:** LSHK *Jyutping* (1993) · Hong Kong `HKSCS-2016` · Unicode `UAX #15` (`NFC`) & `UAX #38` (`Unihan`).

### IV.4 Author and Sister Ecosystem

`NewYale` (`新耶魯`) created by **Keith Li** (**King Wah (Keith) Li · 李勁華**), follow on [LinkedIn](https://www.linkedin.com/in/keithlihk/) or [keithli.com](https://keithli.com).

- **🍎 macOS Engine:** [KeyKeyMac](https://github.com/keithligh/KeyKeyMac) (macOS 13+ Apple Silicon & Intel Universal)
- **🪟 Windows Engine:** [KeyKeyWin](https://github.com/keithligh/KeyKeyWin) (Windows 11 `x64` & `WOW64 x86`)
- **✍️ Sister Mandarin Standard:** [KeyPinyin (`啟拼`)](https://github.com/keithligh/KeyPinyin) (Open Modeless Traditional Chinese Hanyu Pinyin Standard)
