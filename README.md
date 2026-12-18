<div align="center">

<img src="docs/assets/newyale-logo.svg" alt="NewYale Cantonese Logo" width="104" height="104" />

<h1>NewYale Cantonese (<code>新耶魯</code>)</h1>

<p><strong>Multi-Habit Hong Kong Cantonese <code>.cin</code> Input Table for KeyKeyWin</strong></p>

<p>
A clean-room, deterministic, license-firewalled single-character Cantonese <code>.cin</code> table uniting six everyday Hong Kong spelling traditions plus spoken lazy sounds (<code>懶音</code>)—built natively for <strong><a href="https://github.com/keithligh/KeyKeyWin">KeyKeyWin</a></strong>'s live dynamic frequency learning.
</p>

<p><sub>一套容納香港人各種粵語拼音習慣（耶魯、劉錫祥、香港傳統人名地名拼法、教院、廣東習慣與日常懶音）的淨室開源 <code>.cin</code> 碼表 — 專為 KeyKeyWin 動態詞頻學習而設。</sub></p>

<p>
NewYale (<code>新耶魯</code>) created by <strong>Keith Li</strong> — follow me on <a href="https://www.linkedin.com/in/keithlihk/">LinkedIn</a> or <a href="https://keithli.com">keithli.com</a> · Sister project: <a href="https://github.com/keithligh/KeyKeyWin"><strong>KeyKeyWin</strong></a>
</p>

<p>
  <strong>English</strong> &nbsp;|&nbsp; <a href="README.zh-HK.md"><strong>繁體中文</strong></a>
</p>

<p>
  <a href="https://github.com/keithligh/NewYale"><img src="docs/assets/badge-star-en.svg" alt="GitHub: Star This Project" height="24" /></a>
  <a href="https://github.com/keithligh/KeyKeyWin"><img src="docs/assets/badge-sister-en.svg" alt="For KeyKeyWin: Native .cin Table" height="24" /></a>
  <a href="#what-you-can-type-out-of-the-box"><img src="docs/assets/badge-habits-en.svg" alt="6 Habits + 懶音: 2,380 Keys · 170,973 Pairs" height="24" /></a>
  <a href="#what-you-can-type-out-of-the-box"><img src="docs/assets/badge-coverage-en.svg" alt="Characters: 27,050 CJK + HKSCS" height="24" /></a>
  <a href="#clean-room-provenance--permissive-license-firewall"><img src="docs/assets/badge-cleanroom-en.svg" alt="Clean-Room: Eitel · 1888 SR · Meyer-Wempe" height="24" /></a>
  <a href="#reproducible-build-verification--repository-structure"><img src="docs/assets/badge-python-en.svg" alt="Builder: Pure Python · 0 Deps" height="24" /></a>
  <a href="LICENSE"><img src="docs/assets/badge-license.svg" alt="License: MIT / CC-BY-4.0" height="24" /></a>
  <a href="README.zh-HK.md"><img src="docs/assets/badge-lang-zh.svg" alt="README: 繁體中文" height="24" /></a>
</p>

<p>
  <a href="#our-story--philosophy">Our Story &amp; Philosophy</a> &nbsp;·&nbsp;
  <a href="#what-you-can-type-out-of-the-box">What You Can Type</a> &nbsp;·&nbsp;
  <a href="#installation--everyday-use-in-keykeywin">Install in KeyKeyWin</a> &nbsp;·&nbsp;
  <a href="#under-the-hood-two-layer-pipeline--4-tier-ranking-architecture">Architecture</a> &nbsp;·&nbsp;
  <a href="#clean-room-provenance--permissive-license-firewall">Clean-Room Provenance</a> &nbsp;·&nbsp;
  <a href="#reproducible-build-verification--repository-structure">Build &amp; Test</a> &nbsp;·&nbsp;
  <a href="#support-newyale">Support NewYale</a>
</p>

<br />

<img src="docs/assets/hero-showcase.svg" alt="NewYale Multi-Habit Cantonese Lookup in KeyKeyWin" width="960" />

</div>

---

## Our Story & Philosophy

Cantonese speakers in Hong Kong never grew up with a single universal romanisation system. One person types `gwaan` (Yale), another types `kwan` (the spelling on Hong Kong ID cards, passports, and street signs), another types `guan`, and many switch freely between habits within the same sentence—almost never typing tone numbers.

**`NewYale` (`新耶魯`) is built to preserve natural 「我手寫我口」 (*writing directly as we speak*) without forcing typists to relearn how to spell:**

- **Accommodate, do not simplify:** Rather than trimming the table down to one "orthodox" scheme or shipping brittle word-by-word patches, `NewYale` synthesizes popular Hong Kong habits systematically through clean-room phonological rules while keeping the entire table compact (`170,973` entries).
- **Engineered specifically for KeyKeyWin's dynamic learning:** A multi-habit phonetic table intentionally places several spelling traditions into shared keys. Built-in OS raw table loaders treat `.cin` tables as static lists that never learn what you pick; pairing `NewYale.cin` with **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** (`use_dynamic_frequency = true`, backed by offline local SQLite WAL) guarantees that every user can find their word immediately and have their preferred candidates rise automatically to `#1`.
- **Practical Hong Kong habits first; LSHK Jyutping accommodated last:** Because far fewer Hong Kong speakers practically use strict academic Jyutping (`粵拼`) for everyday typing—and its `j- = /j/` convention (`jau` 有, `jan` 人, `ji` 依) collides head-on with everyday Yale and English-style `j-` (`jau` 就/走, `jan` 真, `ji` 知/志)—`NewYale` places LSHK Jyutping and EduHK's academic `j-` spellings in a dedicated **lowest-priority tier**. Uncontested pure-Jyutping keys (`zi`, `zeon`, `heoi`, `keoi`, `ceot`) keep their full natural Page-1 order, while colliding `j-` keys always hand Page 1 to Yale and everyday Hong Kong habits.

| Property | Value |
| :--- | :--- |
| **Display Names** | `NewYale` (`en`) · `新耶魯` (`zh-HK` / `zh-TW`) · `新耶鲁` (`zh-CN`) |
| **Target Engine** | **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** (bundled natively as `新耶魯` / `耶`, or importable under Generic `.cin` tables) |
| **Table Format** | UTF-8 (without BOM), LF (`\n`), `%selkey 1234567890`, `%auto_compose true`, `%max_keystroke 12`, `%keyname` strictly `a..z` (no digits or `%endkey`) |
| **Coverage** | `2,380` distinct keys · `27,050` unique single characters (including common HKSCS Plane-2 glyphs and multi-syllable single-character ligatures) · `170,973` `(key, char)` pairs · max key length `9` |
| **Artifact Size & Integrity** | `1,487,210` bytes (`~1.42 MiB`) · SHA-256 `3e5a66617c50d1a6db0d93a8628a4c3ff7699a4586f89abaa05b48295c1bce41` |
| **Licensing** | Generator, phonological rules, and tests: **MIT** · Generated `NewYale.cin`: **MIT** compilation / **CC-BY-4.0** Adapted Material |

<br />

<div align="center">
  <a href="https://github.com/keithligh/NewYale">
    <img src="docs/assets/star-banner-en.svg" alt="Star NewYale on GitHub" width="100%" />
  </a>
</div>

---

## What You Can Type Out of the Box

### Six Romanisation Habits + Spoken `懶音` (in Priority Order)

| Priority | Habit / Layer | What It Covers | Everyday Examples |
| :---: | :--- | :--- | :--- |
| **1** | **Cantonese Yale (`耶魯拼音`)** | Toneless standard Yale, explicit open-`aa` aliases (`gaa`, `baa`, `maa`, `saa`, `waa`), and low-register `-h` forms for tones `4–6` | `gwaan` 關 · `paak` 柏 · `ji` 志 · `ga`/`gaa` 家 · `ban` 賓 · `git`/`giht` 傑 · `jeun` 俊 · `ngoh` 我 · `haih` 係 · `yuhn` 元 · `yuht` 月 · `mh` 唔 · `ngh` 吳 |
| **2** | **Sidney Lau (`劉錫祥拼音`)** | Broadcast-style `-oh`, `-euh`/`-eu`, `-oo`/`-ooi`/`-oon`/`-oot` (plus unspelt `oo`/`ooi`/`oon`/`oot`), `-ui`/`-un`/`-ut`, `-ue`/`-uen`/`-uet`, and habitual `-u` | `boh` 波 · `doh` 多 · `goh` 哥/個 · `gwoh` 過 · `loh` 羅 · `heuh` 靴 · `goo` 古 · `booi` 杯 · `gooi` 攰 · `boon` 本 · `goon` 觀 · `ooi` 會 · `oon` 碗 · `oot` 活 · `dui` 對 · `jui` 最 · `jun` 俊 · `chut` 出 · `jue`/`ju` 豬/主/住 · `juen` 轉 · `juet` 絕 · `yuen` 完/元 · `yuet` 月 |
| **3** | **Traditional HK Personal/Place-Name & English-Style Habits (Clean-Room)** | Unifies stripped Eitel/Dyer-Ball (`a` for `aa/a`, `p/t/k/kw/ch/ts/s/sh`, `kwun` 觀) with 1888 Standard Romanization & 1935/1947 Meyer–Wempe (long `aa*`, `oeh`, velar/glottal `-om`/`-op`, unspelt `[j]` `i/iu/im/in/ip/it/ue/uen/uet/un` & `[w]` `oo/ooi/oon/oot`) plus everyday HKID/English rimes (`-un/-ut/-en/-eng`, `-oy`, `-um`, `-up`, `-ow`, `-oo`, `-or`, `-aw`, `-ay`, `-ew`/`-iew`, `-ick`, `-eah`, `-ur`, `-eong`/`-oeng`, `-ee`) | `kwan`/`kwaan` 關 · `pak`/`paak` 柏/百/白 · `kaai` 街 · `taai` 大 · `shaan` 山 · `chi` 志 · `ka` 家 · `pan`/`pun` 賓 · `kit` 傑 · `chun` 俊/陳/真 · `kwun` 觀/君 · `hom` 磡/含 · `hop` 合 · `kom` 甘/柑 · `iu` 姚 · `ip` 葉 · `un` 元/袁 · `hoeh` 靴 · `sun` 新 · `kut` 吉 · `heng` 恆/杏 · `yick` 益/易 · `cheah` 謝 · `tsz`/`tze` 慈/子 · `sze`/`sz` 施/司 · `choy`/`tsoy` 蔡 · `yum` 任/飲 · `lum` 林 · `shum` 岑 · `yow` 丘/邱 · `soo` 蘇 · `or` 柯/我 · `law` 羅 · `may` 美 · `yew` 姚 · `leong` 梁 · `young` 楊 · `yee` 怡/意 · `dee`/`d` 啲 |
| **4** | **EduHK / ILE (`教院拼音`, non-`j*`)** | `dz-`/`ts-` initials, `-oey`/`-oen`/`-oet`, and `-y`/`-yn`/`-yt` (academic `j- = /j/` keys move to Priority 6) | `dzoeng` 張 · `tsoeng` 長 · `hoey` 去 · `soey` 水 · `dzoen` 俊 · `tsoet` 出 · `sy` 書 · `syn` 孫 · `syt` 雪 · `y` 魚 · `yn` 元 · `yt` 月 |
| **5** | **Guangdong / Pinyin-Influenced Cantonese** | Labiovelar `gw/kw → gu/ku` with `aa → a` and `-ong → -ong/-ang`, palatal `c/s → q/x` before `i*`/`yu*`, and `-aau/-au → -ao` | `guan` 關 · `guang` 廣 · `gua` 瓜 · `kuai` 葵 · `qi` 次 · `qing` 青 · `xi` 思 · `xu` 書 · `bao` 包 · `mao` 貓 · `gao` 搞 · `chao` 炒 · `zao` 走 |
| **Layer A** | **1-Hop Spoken `懶音` Mergers** | Single-hop initial mergers (`n ↔ l`, `ng ↔ ∅` on `a/o/e`, `m ↔ ng`, `gw/kw ↔ g/k` before `o`) and coda mergers (`-ng ↔ -n`, `-k ↔ -t`) without multi-hop chaining | `lei`/`li`/`lee` 你 · `laam`/`lam` 男/南 · `lui` 女 · `o`/`or` 我 · `au`/`ow` 牛 · `up` 噏 · `ngoi` 愛 · `ngon` 安 · `ng` 唔 · `gok`/`kok` 國 · `gong` 廣 · `go`/`gor`/`kor` 過 · `han` 恒 · `saan` 生 · `min` 明 · `sin` 成 · `sit` 識 · `dat` 得 |
| **6 (Last)** | **LSHK Jyutping (`粵拼`) & Academic `j-`** | Exact toneless Jyutping bases and EduHK academic `j*` spellings in a dedicated lowest-priority tier (`tier 1` BMP / `tier 3` rare) | Uncontested: `zi` 志 · `zeon` 俊 · `heoi` 去 · `keoi` 佢 · `ceot` 出 · `zoeng` 張 · `coeng` 長 · Colliding `j-` (after Yale/HK): `jau` 有 · `jan` 人 · `jat` 一 · `jyu` 魚 · `jyun` 完/元 · `jyut` 月 · `jy`/`jyue` 魚 |

### Cross-Method Benchmark (Initial Ranks Before Dynamic Learning)

All 7 classic Hong Kong ID-style benchmark characters land on **Page 1 (`#1–#10`)** across Traditional HK, Cantonese Yale, Sidney Lau, Guangdong, and uncontested Jyutping keys—while preserving Yale's aspirated counterparts (`昆`/`坤` on `kwan`, `拍`/`魄` on `pak`, `癡`/`次`/`慈` on `chi`, `卡` on `ka`, `貧`/`噴` on `pan`, `揭`/`潔` on `kit`, `春` on `chun`):

| Character | Traditional HK | Yale | Sidney Lau | Jyutping (Lowest Priority) |
| :---: | :--- | :--- | :--- | :--- |
| **關** | `kwan` (`#2 / 211`) | `gwaan` (`#1 / 27`) | `gwaan` (`#1 / 27`) | `gwaan` (`#1 / 27`) |
| **柏** | `pak` (`#10 / 172`) | `paak` (`#5 / 62`) | `paak` (`#5 / 62`) | `paak` (`#5 / 62`) |
| **志** | `chi` (`#7 / 627`) | `ji` (`#5 / 740`) | `ji` (`#5 / 740`) | `zi` (`#5 / 383`) |
| **家** | `ka` (`#1 / 106`) | `ga` (`#1 / 88`) | `ga` (`#1 / 88`) | `gaa` (`#1 / 88`) |
| **賓** | `pan` (`#10 / 257`) | `ban` (`#3 / 113`) | `ban` (`#3 / 113`) | `ban` (`#3 / 113`) |
| **傑** | `kit` (`#3 / 148`) | `git` (`#2 / 94`) | `git` (`#2 / 94`) | `git` (`#2 / 94`) |
| **俊** | `chun` (`#2 / 323`) | `jeun` (`#1 / 131`) | `jun` (`#2 / 207`) | `zeon` (`#1 / 131`) |

- **Additional Verified Benchmarks:** `關` also ranks `#1 / 109` under `guan` (Guangdong / Pinyin-influenced). Uncontested pure-Jyutping keys (`zi`, `zeon`) surface on Page 1, while colliding Jyutping `j-` keys yield Page 1 to Yale and everyday Hong Kong spellings.
- **Exact Interchangeable Sibling Keys (`EQUIVALENT_KEY_GROUPS`):** `ngo`, `or`, `ngoh`, `ngor`, and `oh` return the exact same `156` candidates in the exact same order (`我哦餓阿鵝屙娥柯臥蛾傲俄熬獒嗷...`).
- **HKSCS Plane-2 & Multi-Syllable Ligatures:** Common Hong Kong characters such as `𨋢` (`lip`), `邨` (`tsuen`/`chyun`/`cyun`), and `埗` (`po`/`bou`) plus single-character multi-syllable ligatures like `呎` (`yingchek`/`chek`) and `嗧` (`galeun`/`kalun`) are included natively with zero Private Use Area "tofu" boxes.

---

## Installation & Everyday Use in KeyKeyWin

### Option 1: Built Into KeyKeyWin (Ready Out of the Box)
**[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** ships with **NewYale Cantonese (`新耶魯`, badge `耶`)** built in. Install KeyKeyWin on Windows 11, press `Win + Space` to select **KeyKey**, and switch to **`新耶魯`** via `Ctrl + \` or the Floating Bar.

### Option 2: Import or Update Directly From This Repository
To load the latest `NewYale.cin` from this repository as a custom table in KeyKeyWin:

1. **Recommended (1-click):** Double-click `NewYale.cin` in Windows Explorer, or open **KeyKeyWin Preferences → Generic `.cin` tables** and import `NewYale.cin`. KeyKeyWin automatically seeds the per-module `.plist` with `ComposeWhileTyping = true`, unsuppresses the module, preserves NTFS AppContainer (`ALL APPLICATION PACKAGES`) Read+Execute DACL inheritance, and signals a live config reload.
2. **Manual install:** **Copy** (do not move, so NTFS AppContainer inheritance is preserved) `NewYale.cin` into `%APPDATA%\KeyKey\DataTables\Generic\NewYale.cin`, then reload or restart KeyKeyWin.
3. Select **`新耶魯`** (`NewYale`) from your KeyKeyWin input method menu and start typing.

### Everyday Typing Keys in KeyKeyWin

| Key | Behavior in `NewYale.cin` |
| :--- | :--- |
| `a..z` | Type any Cantonese syllable naturally without tone numbers (`%auto_compose true` updates candidates live on every keystroke) |
| `1–9, 0` | Select a candidate immediately while composing; types normal raw digits when idle (no `%endkey` or numeric `%keyname` conflict) |
| `Space` | Commit the leading/highlighted candidate or flip to the next page (configurable in KeyKeyWin Preferences) |
| `?` / `*` | KeyKeyWin wildcards available while composing to match unknown letters |
| `Ctrl + \` | Cycle between `新耶魯` and your other enabled KeyKeyWin input methods |

---

## Under the Hood: Two-Layer Pipeline & 4-Tier Ranking Architecture

<div align="center">
  <img src="docs/assets/architecture-overview.svg" alt="NewYale Build Pipeline and KeyKeyWin Runtime Architecture" width="980" />
</div>

<br />

Rather than maintaining ad-hoc word overrides or multiplying every variation together, `build_newyale_cin.py` runs a deterministic, six-stage pipeline that keeps total table size cleanly under KeyKeyWin's `250,000`-pair budget (`170,973` pairs).

### 1. Layer A vs. Layer B Separation (Bounded Expansion)
- **Layer A — 1-Hop Spoken Reading Variation (`懶音`, No Chaining):**
  - *Bidirectional initial mergers* (`-0.60` base offset) expand once across **all** Layer B renderers: `m ↔ ng` (excluding `hm`/`hng`), `n- ↔ l-`, `ng- ↔ ∅-` before `a`/`o`/`e`, and `gw- ↔ g-` / `kw- ↔ k-` before `o`.
  - *Bidirectional coda mergers* (`-0.85` offset) expand once across **primary non-Jyutping `0.0`-offset** Layer B keys only (`-ng ↔ -n` and `-k ↔ -t`), accommodating everyday Hong Kong coda habits (`han` 恒, `saan` 生, `min` 明, `sin` 成, `sit` 識, `dat` 得) without combinatorial blowup.
- **Layer B — Six Orthogonal Orthographic Renderers + Pure-Scheme Ligatures:**
  - Each surviving reading renders independently through Yale, Sidney Lau, Traditional HK / British-lineage / English-style habits, EduHK (non-`j*`), Guangdong/Pinyin, and—in its own demoted tier—LSHK Jyutping + EduHK academic `j*`.
  - Multi-syllable single-character ligatures (`呎`, `吋`, `嗧`, `瓩`) take pure-scheme Cartesian products separately (never cross-mixing schemes within one key) and emit Jyutping-only ligatures into the demoted Jyutping tier.

### 2. Explicit 4-Tier `(tier, score)` Ranking (Zero Interleaving)
Every `(key, char)` candidate is ranked by an explicit `(tier, score)` tuple (`lower tier wins`; within a tier, uncompressed empirical frequency `score` governs order, followed by YuetYam rank and Unicode codepoint tie-breakers):

| Tier | Scope | Guarantee |
| :---: | :--- | :--- |
| **`0`** | Non-Jyutping BMP & common HKSCS (`Yale`, `Sidney Lau`, `Traditional HK`, `EduHK non-j*`, `Guangdong`, Layer A `懶音`) | Always owns Page 1 and every BMP position ahead of Jyutping on shared keys |
| **`1`** | LSHK Jyutping, EduHK academic `j- = /j/`, and Jyutping-only ligatures on BMP & common HKSCS | Strictly follows all `tier 0` BMP entries with zero interleaving; preserves full natural Page-1 order on uncontested pure-Jyutping keys (`zi`, `zeon`, `heoi`, `caang`, `ceng`, `cong`) |
| **`2`** | Non-Jyutping non-HKSCS rare-plane (CJK Ext A / Plane-2+ beyond `COMMON_HK_HKSCS_CHARS`) | Strictly follows all BMP/HKSCS entries across all `2,380` keys (`0` BMP-after-rare inversions) |
| **`3`** | Jyutping / academic-`j` non-HKSCS rare-plane | Strictly follows `tier 2` rare-plane entries with zero interleaving |

Across all **15 colliding `j-` keys** (`ji`, `jau`, `jan`, `jat`, `jiu`, `je`, `jyu`, `jyun`, `jyut`, `joeng`, `joek`, `jing`, `jin`, `jung`, `juk`), Yale and everyday Hong Kong BMP entries strictly precede every Jyutping BMP entry. On all `14` colliding keys with fewer than `256` `tier 0` BMP entries, demoted Jyutping BMP words remain reachable inside KeyKeyWin's `256`-candidate `Space` window; on `ji`, all `274` legitimate non-Jyutping `zi` BMP words precede `依` (`#275`), while `依` stays `#1` on both `yi` and `yee`.

### 3. Exact Key-Equivalence & Hong Kong Frequency Hygiene
- **Exact Key-Equivalence Unification (`EQUIVALENT_KEY_GROUPS`):** Takes the best `(tier, score)` candidate union across configured sibling keys (`ngo`, `or`, `ngoh`, `ngor`, `oh`) and writes an identical ordered list (`156` candidates) to every member.
- **0%-Phantom Suppression:** Excludes Rime `0%`-weighted bound/phantom readings unless independently attested in YuetYam's frequency-ranked head (`SingleRank < 15,000`) or the essential Cantonese baseline.
- **Colloquial Reading Protection:** Empirically attested Hong Kong colloquial readings (`SingleRank < 15,000`, `>= 20` YuetYam multi-character phrases, and CanCLID's `>= 5%` active colloquial tier—such as `撐 caang`, `聲`/`醒 seng`, `請 ceng`, `驚 geng`, `命 meng`) keep their full empirical rank instead of taking a minor-reading penalty, while 0-YuetYam Rime-only BMP entries cap at `-7.40`.
- **Constituent-Morpheme Floor:** Bound BMP characters appearing in `>= 25` YuetYam phrases (e.g. `麼` in `什麼`/`甚麼`/`這麼`) receive a `-6.58` floor so `麼` stays `#5` on `moh` strictly ahead of obscure `仫`/`耱`.
- **Hong Kong Standard Variant Promotion & Benzi Hygiene:** Everyday Hong Kong standard glyphs (`床`, `群`, `撐`) inherit empirical corpus weight from variant forms (`牀`, `羣`, `撑`) before capping variants `-1.25` below within their tier; co-standard `恆`/`恒` stay within `0.05` so both sit on Page 1 of `hang`; single-scalar benzi normalization maps archaic YuetYam forms cleanly (`為`/`偽`/`眾`/`呃`/`掂`), and all Private Use Area codepoints are rejected.

---

## Clean-Room Provenance & Permissive License Firewall

### Historical Linguistic Lineage, Original Research & Scholarly References

Reconciling Hong Kong's two historical missionary romanisation branches—the **Continental-vowel diacritic-stripped branch** (*Eitel* 1877; *Dyer Ball* 1883/1888, where stripping acute accents merged `á`/`a → a`, `ó`/`o → o`, `ú`/`u → u`) and the **English-digraph branch** (*1888 Standard Romanization* / *Chalmers* 1859–1870; *Meyer–Wempe* 1935/1947, which preserved `aa` vs. `a`, `oh`/`o`, `oo/ooi/oon/oot`, `oeh`, velar/glottal `-om`/`-op`, and unspelt `j-`/`w-`)—together with mid-20th-century Hong Kong personal/place-name vowel correspondences (`-un/-ut`, `-en`, `-eng`, `-ick`, `-eah`) and the 4-tier candidate ranking architecture is **original historical-phonological research and clean-room synthesis by Keith Li (`Copyright (c) 2026 Keith Li`)**.

Every romanisation converter in `build_newyale_cin.py` was written **100% clean-room** from uncopyrightable linguistic sound-to-letter correspondences applied exclusively to the two SHA-256-pinned pronunciation datasets below—zero external romanisation lookup tables, ID/name lists, or third-party `.cin` files were copied or imported. The phonological rules draw scholarly reference from these primary historical works and peer-reviewed academic studies:

- **Primary Historical Works (19th–Mid-20th Century):**
  - John Chalmers (1859 / 1870), *An English and Cantonese Pocket-Dictionary*, & the **1888 *Standard Romanization*** missionary scheme (codified in Roy T. Cowles, 1914, *A Pocket Dictionary of Cantonese*).
  - Ernst Johann Eitel (1877), *A Chinese Dictionary in the Cantonese Dialect* (Hong Kong: Lane, Crawford & Co.).
  - James Dyer Ball (1883; 2nd ed. 1888), *Cantonese Made Easy* (Hong Kong: China Mail Office).
  - Bernard F. Meyer & Theodore F. Wempe (1935; 3rd ed. 1947), *The Student's Cantonese-English Dictionary* (Hong Kong / Maryknoll, NY).
  - Sidney Lau / 劉錫祥 (1977), *A Practical Cantonese-English Dictionary* (Hong Kong).
- **Peer-Reviewed Hong Kong Historical Linguistics Scholarship (CUHK & EduHK):**
  - Shin Kataoka (片岡新) & Cream Lee (李燕萍) (2008), *"A System without a System: Cantonese Romanization Used in Hong Kong Place and Personal Names"*, *Hong Kong Journal of Applied Linguistics* 11(1): 79–98.
  - Shin Kataoka (片岡新) (2014), *〈「香港政府粵語拼音」：一個亂中有序的系統〉*, *Newsletter of Chinese Language (中國語文通訊)* 93(1): 9–25, T. T. Ng Chinese Language Research Centre, Institute of Chinese Studies, The Chinese University of Hong Kong (CUHK); and Kataoka's CUHK historical missionary Cantonese monographs (2022) on Eitel (1877) and Dyer Ball (1883–1907).
  - Cheng Siu-pong (鄭兆邦) (2014), *〈港澳兩地的政府粵語拼音〉*, *Newsletter of Chinese Language (中國語文通訊)* 93(1): 27–38, The Chinese University of Hong Kong (CUHK).
  - The Education University of Hong Kong (EduHK), Centre for Language in Education, *Comparative Chart of Three Romanization Systems (Yale, Sidney Lau, Meyer–Wempe)*.

### Audited Permissive Inputs (SHA-256 Pinned)
`build_newyale_cin.py` enforces a strict permissive-only license firewall, downloading only **2 explicitly pinned plain-text files** verified by exact 40-hex Git commit SHA and 64-hex SHA-256 digest before ingestion:

| Upstream Source | File / Scope | Pinned Commit / SHA-256 | License | Role in `NewYale.cin` |
| :--- | :--- | :--- | :---: | :--- |
| `yuetyam/jyutping` | `Modules/Preparing/Sources/Preparing/Resources/jyutping.txt` | `d9bcc17fa49ae3398b68cae81e2188d568f7c614` (`30d6722f0c4ba651e3d9cc0ac19bb9f60d7f1b6badc8cbbdfbe5b0449a32915a`) | `CC0-1.0` | Reading-specific Cantonese frequency ranks, colloquial phrase attestation, and constituent-morpheme counts |
| `rime/rime-cantonese` (CanCLID) | `jyut6ping3.chars.dict.yaml` | `259f0e48bba840c3a2e0d117539e96937f3d89bc` (`9b053a594c80eae76545bcdd83239884a49b1ba48b89ca0ab9e8daac79f33013`) | `CC-BY-4.0` | Single-character Cantonese readings, tones, active colloquial tiers, and multi-syllable single-character ligatures (CanCLID & Rime Cantonese contributors; no endorsement is implied) |
| `keithligh/KeyKeyWin` | `EngineRust/src/bin/cooker.rs` hygiene constants | `Copyright (c) 2026 KeyKeyWin Contributors` | `MIT` | Adapted baseline HK hygiene constants (`ESSENTIAL_CANTO_CHARS`, `COMMON_HK_HKSCS_CHARS`, `ARCHAIC_TO_STANDARD`, `YUETYAM_BENZI_NORMALIZATION`) |

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and the `#` header embedded inside `NewYale.cin` for complete attribution notices, SHA-256 digests, and full license-firewall exclusion scope.

---

## Reproducible Build, Verification & Repository Structure

### Prerequisites
- **Python 3.8+** using the standard library only (**zero `pip` packages**, zero third-party runtime dependencies).
- `build_newyale_cin.py` automatically loads `SSL_CERT_FILE`, `CURL_CA_BUNDLE`, or `GIT_SSL_CAINFO` (when set to an existing file) into `ssl.create_default_context()` while enforcing exact 64-hex SHA-256 verification on every downloaded file.

### Build, Verify & Test

```powershell
# 1. Fetch (cached in .cache/corpus/), SHA-256 verify, and deterministically build NewYale.cin
python build_newyale_cin.py

# 2. Verify NewYale.cin on disk matches a fresh in-memory rebuild byte-for-byte
python build_newyale_cin.py --verify

# 3. Run the 10-test suite (license firewall & creator credit, KeyKeyWin .cin conformance,
#    ngo/or/ngoh equivalence, 7-char benchmarks, multi-habit & 懶音 coverage, hygiene,
#    colloquial/morpheme/HK-variant rankings, 4-tier Jyutping demotion, 1888/1947 rules,
#    and bilingual README / SVG visual-asset & CTA integrity)
python -m unittest discover -s tests -v
```

### Repository Structure

```text
NewYale/
├── NewYale.cin                 # Deterministically built UTF-8 (no BOM), LF table for KeyKeyWin
├── build_newyale_cin.py        # Clean-room Python 3.8+ stdlib-only generator & --verify checker
├── docs/
│   └── assets/                 # Custom SVG emblem, EN/zh-HK badges, Star banners & diagrams
├── tests/
│   └── test_newyale_cin.py     # Automated firewall, KeyKeyWin .cin parser, ranking & SVG/README tests
├── THIRD_PARTY_NOTICES.md      # Complete upstream attributions, SHA-256 pins & firewall scope
├── LICENSE                     # MIT License
├── README.md                   # English documentation
└── README.zh-HK.md             # 繁體中文（香港）說明文件
```

---

## Support NewYale

<div align="center">
  <a href="https://github.com/keithligh/NewYale"><img src="docs/assets/badge-star-en.svg" alt="GitHub: Star This Project" height="24" /></a>
  <a href="https://github.com/keithligh/NewYale/releases"><img src="docs/assets/badge-watch-en.svg" alt="Updates: Watch Releases" height="24" /></a>
  <a href="https://github.com/keithligh/KeyKeyWin"><img src="docs/assets/badge-sister-en.svg" alt="For KeyKeyWin: Native .cin Table" height="24" /></a>
  <a href="#our-story--philosophy"><img src="docs/assets/badge-community-en.svg" alt="Heritage: Keep 我手寫我口 Alive" height="24" /></a>
</div>

<br />

If **`NewYale` (`新耶魯`)** lets you type Hong Kong Cantonese comfortably in your own spelling habit without memorizing a brand-new academic system:

- **Star this repository** at the top-right of **[keithligh/NewYale](https://github.com/keithligh/NewYale)** — every Star helps more Hong Kong and overseas Cantonese typists discover this open, clean-room table.
- **Star its sister engine [KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** to support modern Cantonese & Traditional Chinese typing on Windows 11 with offline dynamic frequency learning.
- **Click Watch → Custom → Releases** to stay notified whenever phonological coverage or `NewYale.cin` updates ship.
- **Share missing everyday Hong Kong spellings** by opening an Issue with the character, the spelling you naturally reach for, and an everyday usage example.

---

## Author

NewYale (`新耶魯`) created by **Keith Li**, follow me on [LinkedIn](https://www.linkedin.com/in/keithlihk/) or [keithli.com](https://keithli.com).

NewYale is shared openly alongside its sister project **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** to help Hong Kong and Cantonese speakers type naturally in their own voice. You are warmly welcome to study, build upon, or fork this repository; retaining the creator credit above alongside the license notices in [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) is very much appreciated.

---

## License

- **Generator, clean-room phonological converters, and tests:** **[MIT License](LICENSE)** (baseline Hong Kong character hygiene constants adapted from `keithligh/KeyKeyWin`, MIT, `Copyright (c) 2026 KeyKeyWin Contributors`).
- **Generated table (`NewYale.cin`):** **CC-BY-4.0 Adapted Material** whose original compilation is MIT-licensed; downstream redistribution of `NewYale.cin` remains subject to the **CC-BY-4.0** attribution terms in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and inside the `#` header of `NewYale.cin`.
