# 新耶魯 (`NewYale.cin`) — Multi-Habit Hong Kong Cantonese Table for KeyKeyWin

A clean-room, deterministic, license-firewalled Cantonese `.cin` input table (**`新耶魯`** / **`NewYale`**) built for **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)**.

Every Hong Kong speaker has their own romanisation habit—most type Cantonese Yale, traditional Hong Kong personal/place-name spellings, casual English-style spellings, Sidney Lau, or EduHK/ILE, and many mix them from word to word. **`NewYale.cin`** brings these practical methods together in one balanced, compact table so you can spell naturally and still find the character you want—while strict LSHK Jyutping is still accommodated for completeness at the **lowest priority** because far fewer people practically type it in everyday use (and KeyKeyWin's built-in dynamic frequency, `use_dynamic_frequency = true`, still automatically pushes your most frequently and recently chosen words to the front).

## Table Summary (`NewYale.cin`)

- **Display names:** `NewYale` (`en`), `新耶魯` (`zh-HK` / `zh-TW`), `新耶鲁` (`zh-CN`)
- **Format:** UTF-8 (without BOM), LF (`\n`), `%selkey 1234567890`, `%auto_compose true`, `%max_keystroke 12`, `%keyname` strictly `a..z` (no digits or `%endkey`, so `1..9, 0` select live candidates immediately and type raw numbers when idle; `?` / `*` remain available as KeyKeyWin wildcards while composing)
- **Coverage:** `2,278` distinct keys · `27,050` unique single characters (including common HKSCS glyphs and multi-syllable single-character ligatures) · `160,070` `(key, char)` entries · max key length `9` · `1,391,838` bytes (~1.4 MB)
- **SHA-256:** `f771916ba352172d14e82f93db35c7efc5b65ec9060aecd1e649077e0eabe164`

## Two-Layer Accommodation Pipeline

Rather than using brittle single-word patches or brute-force cross-products, `build_newyale_cin.py` separates **spoken reading variation (Layer A)** from **orthographic rendering (Layer B)**, then runs **exact key-equivalence unification**:

### Layer A — 1-Hop Spoken Reading Expansion (`懶音`, No Chaining)

- **Bidirectional initial mergers** (`-0.60` base offset, rendered across **all** Layer B schemes): `m <-> ng` (`唔` under `ng`, `五`/`吳` under `m`; excluding `hm`/`hng`), `n- <-> l-` (`lei`/`li`/`lee` 你, `laam`/`lam` 男/南, `lui` 女), `ng- <-> ∅-` before `a`/`o`/`e` (`o`/`or` 我, `au`/`ow` 牛, `up` 噏, `ngoi` 愛, `ngon` 安), and `gw- <-> g-` / `kw- <-> k-` before `o` (`gok`/`kok` 國, `gong` 廣, `go`/`gor`/`kor` 過).
- **Bidirectional coda mergers** (`-0.85` offset, rendered across **primary non-Jyutping `0.0` offset** Layer B keys only to keep the table compact): `-ng <-> -n` (`aang<->aan`, `ang<->an`, `eng<->en`, `ing<->in`, `ong<->on` — e.g. `han` 恒, `saan` 生, `min` 明, `sin` 成) and `-k <-> -t` (`aak<->aat`, `ak<->at`, `ek<->et`, `ik<->it`, `ok<->ot` — e.g. `sit` 識, `dat` 得).

### Layer B — Six Orthogonal Orthographic Renderers

1. **Cantonese Yale (`耶魯拼音`):** Toneless forms (`gwaan`, `paak`, `ji`, `ga`, `ban`, `git`, `jeun`, `yu`, `yun`, `yut`), explicit open-`aa` aliases (`gaa`, `baa`, `maa`, `saa`, `waa`), and low-register `-h` forms for tones `4–6` (`ngoh` 我, `haih` 係, `giht` 傑, `yuhn` 元, `yuht` 月, `mh` 唔, `ngh` 吳).
2. **Sidney Lau (`劉錫祥拼音`):** `-oh` (`boh` 波, `doh` 多, `goh` 哥/個, `gwoh` 過, `hoh` 何, `joh` 左, `loh` 羅, `oh` 柯/我), `-oo`/`-ooi`/`-oon`/`-oot` (`goo` 古, `booi` 杯, `gooi` 攰, `boon` 本, `goon` 觀/管, `boot` 撥, `poon` 潘, `woo` 胡), `-ui`/`-un`/`-ut` (`dui` 對, `jui` 最, `gui` 居, `kui` 佢, `dun` 敦, `jun` 俊/進, `jut` 卒, `chut` 出), and `-ue`/`-uen`/`-uet` + habitual `-u` (`jue`/`ju` 豬/主/住, `duen` 段, `guen` 娟, `juen` 轉, `duet` 奪, `juet` 絕, `yuen` 元, `yuet` 月).
3. **Traditional Hong Kong Personal/Place-Name, English-Style & Historical British Cantonese Romanization (Clean-Room):** Rooted in 19th-century British Cantonese romanization (*Standard Romanization* of 1888 and *Meyer–Wempe* of 1947) and synthesized clean-room in `build_newyale_cin.py` from phonological sound-to-letter rules—without importing or copying any external name list or lookup table:
   - Unaspirated stop merger (`b/d/g/gw -> p/t/k/kw`, plus `gun/gui/gut -> kwun/kwui/kwut` for `kwun` 觀/官 and `kun/kui/kut -> kwun/kwui/kwut` at `-0.35`, with combined `-0.70` when paired with `-oon/-ooi/-oot`), `z/c -> ch, ts`, `s -> s, sh`, `aa* -> a*`, `ei -> ei, i, ee` (`lei`/`li`/`lee` 李/你), `ou -> o` (`ko` 高, `lo` 盧, `o` 澳), `tsz`/`tze` (慈/子), `sze`/`sz` (施/司), `ah`/`wah` (阿/華), and zero-glide `ip`/`ik`/`im`/`in`/`ing`/`it` (`ip` 葉).
   - Everyday surname, English-style, and Meyer-Wempe habits: `-oi -> -oy` (`choy`/`tsoy` 蔡, `hoy` 開, `loy` 來, `joy` 在), `-am -> -um` (`yum` 任/飲, `lum` 林, `gum`/`kum` 金/咁, `sum`/`shum` 岑/心), `-ap -> -up` (`up` 噏 via Layer A `ngap -> ap`, `yup` 入, `lup` 粒, `sup` 十), `-au -> -ow` (`yow` 丘/邱, `chow` 周, `kow` 九, `low` 劉, `how` 侯, `ow` 歐/牛), `-ou -> -oo` (`soo` 蘇, `loo` 盧, `too` 杜, `koo` 高), `-o -> -or, -aw` across all habitual initials (`or` 柯/哦/屙/我/餓/鵝, `chor` 楚, `jor` 咗, `gor`/`kor` 個/哥/過, `lor` 囉, `wor` 喎, `sor` 傻, `ngor` 我; `law` 羅, `haw` 何, `jaw` 咗), `-ei`/`-ai`/`-aai -> -ay` (`may` 美, `kay` 琪, `gay` 基, `fay` 飛, `lay` 嚟, `day` 哋, `tay` 睇, `way` 偉), `-iu -> -ew, -iew` (`yew` 姚, `chew` 趙, `lew` 廖, `siew` 蕭), `-oe -> -ur` (`hur` 靴), `-oeng -> -eong, -oeng` and `-oek -> -oek` (`cheong`/`choeng` 張, `leong` 梁, `yeong`/`yoeng` 楊, `tsoeng` 將, `shoeng` 上, `koeng` 強, `choek` 著) + `young` (楊), open `-i -> -ee` (`dee` 啲, `see` 詩/思, `chee`/`jee` 志/知, `yee` 怡/意), and `d` (`啲`).
4. **EduHK / ILE (`教院拼音`):** `dz-`/`ts-` initials (`dzoeng` 張, `tsoeng` 長), `-oey`/`-oen`/`-oet` (`hoey` 去, `soey` 水, `dzoen` 俊, `tsoet` 出), and `-y`/`-yn`/`-yt` (`sy` 書, `syn` 孫, `syt` 雪, plus `y` 魚, `yn` 元, `yt` 月). EduHK's academic `j- = /j/` spellings (`jy*` and `j-` bases) follow LSHK Jyutping in the last-place tier below.
5. **Guangdong / Pinyin-Influenced Cantonese:** Labiovelar `gw-`/`kw-` -> `gu-`/`ku-` with `aa -> a` reduction and `-ong -> -ong, -ang` (`guaan`/`guan` 關, `guong`/`guang` 廣, `gua` 瓜, `kuai` 葵, `guo` 過, `guok` 國), palatal `c-`/`s-` -> `q-`/`x-` before `i*` and `yu*` (`qi` 次, `qing` 青, `xi` 思, `xu` 書), and `-aau`/`-au -> -ao` across habitual initials plus `z -> zao` (`bao` 包, `mao` 貓, `gao` 搞, `chao` 炒, `zao`/`jao` 走).
6. **LSHK Jyutping (`粵拼`, Lowest-Priority Accommodation Tier):** Because far fewer Hong Kong speakers practically use strict academic Jyutping for everyday input—and its `j- = /j/` convention clashes directly with everyday Yale and English-style `j-` spellings—Jyutping is kept accommodated for completeness at the lowest priority rather than competing with mainstream habits. Exact toneless Jyutping bases (`zi`, `ci`, `zoeng` 張, `coeng` 長, `hoeng` 香, `heoi` 去, `keoi` 佢, `seoi` 水, `zeon` 俊, `ceot` 出, `jau` 有, `jan` 人, `jat` 一, `jyu` 魚, `jyun` 元, `jyut` 月, `goek` 腳) and EduHK's academic `j- = /j/` spellings are ranked using an explicit 4-tier `(tier, score)` tuple (`0`: non-Jyutping BMP/HKSCS, `1`: Jyutping/academic-`j` BMP/HKSCS, `2`: non-Jyutping rare-plane, `3`: Jyutping/academic-`j` rare-plane) — behind Cantonese Yale, Sidney Lau, Traditional HK, EduHK (non-`j*`), Guangdong, and 1-hop spoken `懶音` expansions, with zero interleaving across BMP or rare-plane tiers. On shared `j-` keys (`ji`, `jau`, `jan`, `jat`, `jiu`, `je`, `jyu`, `jyun`, `jyut`, `joeng`, `joek`, `jing`, `jin`, `jung`, `juk`), Yale/HK words own Page 1 and every attested non-Jyutping BMP word precedes every Jyutping BMP word (remaining inside KeyKeyWin's 256-candidate `Space` window across the 14 colliding `j-` keys with `< 256` non-Jyutping BMP entries; on `ji`, all `274` non-Jyutping `zi` BMP entries precede `依` at `#275`, while `依` remains `#1` on `yi` and `yee`). Pure-Jyutping keys (`zi`, `zeon`, `heoi`, `caang`, `ceng`, `cong`) retain their full natural Page-1 order.

### Exact Key-Equivalence Unification & Hong Kong Frequency Hygiene

Before variant hygiene runs, `EQUIVALENT_KEY_GROUPS` unifies sibling keys that Hong Kong speakers treat interchangeably by taking the max-score candidate union across the group and writing an identical copy to every member. Currently `ngo`, `or`, `ngoh`, `ngor`, and `oh` all return the exact same `156` candidates in the exact same order (`我哦餓阿鵝屙娥柯臥蛾傲俄熬獒嗷...`).

Candidate ranking also uses multi-character rows already present in `yuetyam/jyutping` (`CC0-1.0`) to keep everyday Hong Kong characters on Page 1:
- **Colloquial reading protection:** Empirically attested Hong Kong colloquial readings (`SingleRank < 15,000`, `>= 20` YuetYam phrases, and CanCLID's `>= 5%` active colloquial tier, e.g. `撐 caang`, `聲/醒 seng`, `請 ceng`, `驚 geng`, `命 meng`) keep their empirical rank instead of receiving the minor-reading penalty, while 0-YuetYam Rime-only BMP entries cap at `-7.40`.
- **Constituent-morpheme floor:** Bound BMP characters appearing in `>= 25` YuetYam phrases (e.g. `麼` in `什麼`/`甚麼`/`這麼`) receive a `-6.58` floor so `麼` stays `#5` on `moh` ahead of obscure `仫`/`耱`.
- **Hong Kong standard variant promotion & parity:** Everyday HK forms (`床`, `群`, `撐`) inherit empirical corpus weight from orthodox/variant counterparts (`牀`, `羣`, `撑`) before capping variants `-1.25` below, and co-standard `恆`/`恒` stay within `0.05` so both sit on Page 1 of `hang`.

## Sample Cross-Method Lookup (Initial Spot-Check Ranks Before Learning)

| Character | Traditional HK | Yale | Sidney Lau | Jyutping (Lowest Priority) |
| :---: | :--- | :--- | :--- | :--- |
| 關 | `kwan` (`#2 / 211`) | `gwaan` (`#1 / 27`) | `gwaan` (`#1 / 27`) | `gwaan` (`#1 / 27`) |
| 柏 | `pak` (`#10 / 172`) | `paak` (`#2 / 24`) | `paak` (`#2 / 24`) | `paak` (`#2 / 24`) |
| 志 | `chi` (`#7 / 627`) | `ji` (`#5 / 740`) | `ji` (`#5 / 740`) | `zi` (`#5 / 383`) |
| 家 | `ka` (`#1 / 106`) | `ga` (`#1 / 88`) | `ga` (`#1 / 88`) | `gaa` (`#1 / 88`) |
| 賓 | `pan` (`#10 / 257`) | `ban` (`#3 / 113`) | `ban` (`#3 / 113`) | `ban` (`#3 / 113`) |
| 傑 | `kit` (`#3 / 148`) | `git` (`#2 / 94`) | `git` (`#2 / 94`) | `git` (`#2 / 94`) |
| 俊 | `chun` (`#1 / 196`) | `jeun` (`#1 / 131`) | `jun` (`#1 / 131`) | `zeon` (`#1 / 131`) |

*Note: `關` also ranks `#1 / 109` under `guan` (Guangdong / Pinyin-influenced renderer). Uncontested pure-Jyutping keys (`zi`, `zeon`) still surface on Page 1, whereas colliding Jyutping `j-` keys yield Page 1 to Yale and everyday Hong Kong spellings. All positions above are static initial ranks observed before KeyKeyWin's dynamic-frequency learning (`use_dynamic_frequency = true`).*

## Installation in KeyKeyWin

1. **Recommended:** Open **KeyKeyWin Preferences** and import `NewYale.cin` under **Generic `.cin` tables** (this automatically seeds the default per-module `.plist` with `ComposeWhileTyping = true`, unsuppresses the module, preserves NTFS AppContainer Read+Execute DACL inheritance, and signals a config reload). If installing manually instead, **copy** (do not move, so NTFS AppContainer inheritance is preserved) `NewYale.cin` into `%APPDATA%\KeyKey\DataTables\Generic\NewYale.cin` and then reload or restart KeyKeyWin.
2. Select **`新耶魯`** (`NewYale`) from your KeyKeyWin input method menu.
3. Type using whichever Cantonese spelling feels natural, then press `1..9, 0` to pick from the live popup or `Space` to browse pages.

## Reproducible Build & Verification

Requires **Python 3.8+** (standard library only, zero `pip` packages):

```powershell
# Download (cached in .cache/corpus/), verify SHA-256 digests, and build NewYale.cin
python build_newyale_cin.py

# Verify NewYale.cin matches a fresh in-memory rebuild byte-for-byte
python build_newyale_cin.py --verify

# Run license firewall, KeyKeyWin `.cin` format, multi-habit, and hygiene tests
python -m unittest discover -s tests -v
```

`build_newyale_cin.py` automatically loads `SSL_CERT_FILE`, `CURL_CA_BUNDLE`, or `GIT_SSL_CAINFO` (when set to an existing file) into `ssl.create_default_context()` while enforcing exact 64-hex SHA-256 verification on every downloaded upstream file.

## License & Upstream Data

- **Generator, phonological rules, and tests:** [MIT License](LICENSE) (baseline HK character hygiene constants adapted from `keithligh/KeyKeyWin`, MIT, `Copyright (c) 2026 KeyKeyWin Contributors`). `NewYale.cin` is CC-BY-4.0 Adapted Material whose original compilation is MIT-licensed; downstream redistribution of `NewYale.cin` remains subject to the **CC-BY-4.0** attribution terms below.
- **Historical linguistic lineage & clean-room synthesis:** Traditional Hong Kong personal-name, surname, and place-name spellings credit 19th-century British Cantonese romanization (*Standard Romanization* of 1888 and *Meyer–Wempe* of 1947), alongside Cantonese Yale, Sidney Lau, and EduHK/ILE phonological conventions. All romanisation converters in `build_newyale_cin.py` were implemented clean-room from uncopyrightable linguistic sound correspondences applied to the two pronunciation corpora below, with zero external romanisation tables copied.
- **Upstream corpora used (2 SHA-256-pinned plain-text files):**
  1. `yuetyam/jyutping` @ `d9bcc17fa49ae3398b68cae81e2188d568f7c614` (`jyutping.txt`) — **CC0-1.0**
  2. `rime/rime-cantonese` @ `259f0e48bba840c3a2e0d117539e96937f3d89bc` (`jyut6ping3.chars.dict.yaml`) — **CC-BY-4.0** (CanCLID & Rime Cantonese contributors; no endorsement is implied)
- See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and the `#` header inside `NewYale.cin` for full attributions, SHA-256 digests, and firewall details.
