# NewYale (`新耶魯`) v1.0.0: Normative Specification

**Status:** Stable v1.0.0
**Author:** King Wah (Keith) Li · 李勁華 ([keithli.com](https://keithli.com) · [LinkedIn](https://www.linkedin.com/in/keithlihk/))
**License:** MIT License (clean-room compiler, phonological rules & specification) · CC-BY-4.0 Adapted Material (`NewYale.cin` output; strict `MIT + CC0-1.0 + CC-BY-4.0` data firewall)
**Research Methodology:** Formal proofs, historical-phonological derivations, and verified peer-reviewed bibliography live in [`docs/RESEARCH_METHODOLOGY.md`](RESEARCH_METHODOLOGY.md) (single-file complete edition combining overview, methodology, and specification: [`docs/COMPLETE_REFERENCE.md`](COMPLETE_REFERENCE.md)).

**Open Standard:** `新耶魯` (`NewYale`) is an independent, clean-room Hong Kong Cantonese phonetic standard and deterministic `.cin` specification, freely adoptable across IME engines under the license terms in [`LICENSE`](../LICENSE) and [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md).

---

## 1. Brand Identity & Scope

| Property | Canonical Value |
| :--- | :--- |
| Traditional Chinese Name (`zh-HK` / `zh-TW`) | **新耶魯** |
| Simplified Chinese Name (`zh-CN`) | **新耶鲁** |
| English & Technical Identifier | **NewYale** |
| Universal `.cin` Header Identity | `%ename NewYale`, `%cname 新耶魯`, `%tcname 新耶魯`, `%scname 新耶鲁` |
| Primary Script Target | Native **Hong Kong Traditional Chinese** with `HKSCS` Plane-2 support and single-character multi-syllable ligatures |
| Primary Reference Engines | **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)** (macOS 13+ Universal) & **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** (Windows 11 `x64`/`WOW64 x86`) |

`NewYale` is designed to honor **「我手寫我口」** (*writing naturally as Hong Kong speaks*) by accommodating six everyday Hong Kong Cantonese romanisation traditions plus bounded 1-hop spoken `懶音` mergers in plain lowercase `a–z` keys without tone numbers.

---

## 2. Six Evidence-Based Normative Design Principles

Every normative rule in `NewYale` maps directly to primary philological and peer-reviewed foundations in [`RESEARCH_METHODOLOGY.md`](RESEARCH_METHODOLOGY.md):

1. **Accommodate, Never Simplify:** Unify living Hong Kong spelling habits systematically via clean-room phonological rules over a single internal pivot (`Jyutping` base + tone), never by hand-patching ad-hoc word lists or forcing one prescriptive standard.
2. **Toneless Modeless Selection (Raskin, 2000; Logan, 1988; Tesler, 2012):** Input keys are strictly lowercase ASCII `a..z` (`%keyname` = 26 letters, zero numeric keynames, zero `%endkey`). Digits `1–9, 0` (`%selkey 1234567890`) retain invariant candidate-selection semantics at all times under `%auto_compose true`.
3. **Two-Branch Historical & Acoustic Fidelity (Eitel, 1877; Dyer Ball, 1888; 1888 Standard Romanization; Meyer & Wempe, 1947; Huang & Kok, 1958; Sidney Lau, 1977; Bauer & Benedict, 1997):** Preserve both diacritic-stripped single-`a` and 1888 SR/Meyer–Wempe long `aa*` (strictly excluding short `[ɐ]` from `aa*`), historical velar/glottal `-om/-op`, unspelt `[j]`/`[w]`, Sidney Lau `[ou] -> -o`, voiced-initial single-`a` symmetry, acoustic `[oŋ]/[ok] -> -ong/-ok`, and Kongish spoken rimes (Wetters, 2021; Lau & de Sousa, 2022).
4. **Bounded Single-Hop Spoken `懶音` Expansion (To, McLeod, & Cheung, 2015):** Expand empirically attested initial mergers (`-0.60`) and primary-only coda mergers (`-0.85`) strictly one hop with **zero 2-hop chaining**, bounding the complete table to `179,651 <= 250,000` pairs.
5. **Strict Four-Tier Zero-Interleaving Order (`Tier 0 < Tier 1 < Tier 2 < Tier 3`):** Isolate demoted LSHK Jyutping and EduHK academic `j- = /j/` entries in `Tier 1` (BMP/HKSCS) and `Tier 3` (rare-plane), strictly behind non-Jyutping `Tier 0` (BMP/HKSCS) and `Tier 2` (rare-plane), with zero float compression and zero tier inversions across all `2,488` keys.
6. **Bimodal Corpus Hygiene & Clean-Room Provenance (Trench, 1857; Landau, 2001):** Compile strictly from SHA-256-pinned plain-text corpora (`CC0-1.0` + `CC-BY-4.0`), filter `0%` alphabetical-tail phantoms at `SingleRank < 15,000`, protect active `5%` colloquial Hong Kong readings and bound morphemes, promote Hong Kong standard glyphs, strip all PUA scalars, and verify byte-exact determinism.

---

## 3. Internal Phonological Pivot Inventory

All upstream readings are normalized and parsed by `split_jyutping_toned()` and `split_init_final()` against an exact closed Cantonese phonological inventory before any orthographic rendering occurs:

- **Overt Onsets (`JYUTPING_INITIALS`, `19` items + zero onset `""`):** `ng`, `gw`, `kw`, `b`, `p`, `m`, `f`, `d`, `t`, `n`, `l`, `g`, `k`, `h`, `w`, `z`, `c`, `s`, `j` (longest-prefix matched so `ng/gw/kw` parse ahead of `n/g/k`).
- **Valid Finals (`VALID_FINALS`, `64` items):**
  - Open/long `aa` series (`9`): `aa, aai, aau, aam, aan, aang, aap, aat, aak`
  - Short `a` series (`9`): `a, ai, au, am, an, ang, ap, at, ak`
  - Front mid `e` series (`9`): `e, ei, eu, em, en, eng, ep, et, ek`
  - High front `i` series (`8`): `i, iu, im, in, ing, ip, it, ik`
  - Back rounded `o` series (`9`): `o, oi, ou, om, on, ong, op, ot, ok`
  - High back `u` series (`8`): `u, ui, um, un, ung, up, ut, uk`
  - Front rounded `oe`/`eo` series (`7`): `oe, oeng, oek, oet, eoi, eon, eot`
  - High front rounded `yu` series (`3`): `yu, yun, yut`
  - Syllabic nasals (`2`): `m, ng` (plus aspirated interjections `hm, hng`)
- **Tones:** Digits `1–6` (`TONED_SYLLABLE_RE = r"^([a-z]+)([1-6])$"`). Tones are used internally **exclusively** for Cantonese Yale low-register `-h` (`tones 4, 5, 6`) and are never emitted as `.cin` key characters. Any unrecognized toned syllable raises a hard build error (`unrecognized_single_tokens`).

---

## 4. Normative Two-Layer Phonological Synthesis Contract (`Layer A × Layer B`)

### 4.1 Layer B: Six Orthogonal Orthographic Renderers

When multiple rules emit the same key for one `(char, base)` pair, the highest offset wins (`_merge_key_offset`). Keys exceeding `MAX_KEYSTROKE = 12` are discarded.

| Priority | Renderer Function | Tier Class | Normative Mapping Rules & Offsets |
| :---: | :--- | :---: | :--- |
| **1** | `jyutping_to_yale_keys(base, tone)` | `Non-JP` (`Tier 0 / 2`) | Initials: `z->j`, `c->ch`, `j->""` before `yu/yun/yut` else `y`. Finals: `aa->a`, `oe->eu`, `oeng->eung`, `oek->euk`, `oet/eot->eut`, `eoi->eui`, `eon->eun` (`0.0`). Explicit open `-aa` (`-0.35`). Low-register `-h` on tones `4, 5, 6` inserted before coda `(ng, m, n, p, t, k)` or at end (`-0.35`, including `mh`, `ngh`, `hmh`, `hngh`). |
| **2** | `jyutping_to_sidney_lau_keys(base)` | `Non-JP` (`Tier 0 / 2`) | Special bases: `wu -> (oo -0.25, woo 0.0, wu 0.0)`; `jyu -> (ue -0.25, yu 0.0, yue 0.0)`; `jyun -> (uen -0.25, yuen 0.0)`; `jyut -> (uet -0.25, yuet 0.0)`; `w + ui/un/ut` adds `oo{i/n/t}` (`-0.25`). Initials: `z->j`, `c->ch`, `j->y`. Finals (`0.0` unless noted): `aa->a`, `o->oh/o`, `ou->o`, `u->oo/u`, `ui->ooi/ui`, `un->oon/un`, `ut->oot/ut`, `oe->euh/eu`, `oeng->eung`, `oek->euk`, `eoi->ui`, `eon->un`, `eot/oet->ut`, `yu->(ue 0.0, u -0.25)`, `yun->uen`, `yut->uet`. |
| **3** | `jyutping_to_hk_habitual_keys(base)` | `Non-JP` (`Tier 0 / 2`) | **Branch A & B Base:** Voiceless/traditional initials (`b->p`, `d->t`, `g->k` plus `kw 0.0` before `un/ui/ut`, `k->k` plus `kw -0.35` before `un/ui/ut`, `gw->kw`, `z/c->ch/ts`, `s->s/sh`, `j->y` plus unspelt `"" -0.35` before `i/iu/ip/ik/im/in/ing/it`; special `jyu/jyun/jyut/wu` + unspelt `w + ui/un/ut -> oo* -0.35`). Finals: stripped single-`a` (`0.0`) + 1888 SR/MW long `aa*` (`-0.30`, excluding short `[ɐ]`), `ei->ei/i/ee(-0.35)`, `o->o/oh(-0.35)`, `ou->o`, `u/ui/un/ung/ut/uk` + `oo*` (`-0.35`), `oe->eu`, `oeng->eung`, `oek->euk`, `oet->ut/eut(-0.35)`, `eoi/eon/eot->ui/un/ut`, `yu->u/ue`, `yun->uen`, `yut->uet`. **Symmetric Voiced+Voiceless Habits (`_both_habitual_inits`, never emitting `z-`):** `oi->oy(-0.25)`, `am->um(-0.25)`, `ap->up(-0.30)`, `an->un(-0.35)/en(-0.45)`, `at->ut(-0.35)`, `ang->eng(-0.40)`, `ak->uck(-0.40)`, `au->ow(-0.25)`, `aai->ai(-0.25)/ay(-0.30)`, `aau..aak->a*(-0.25)`, `ou->oo(-0.25)`, `o->or(-0.25)/aw(-0.35)`, `ok->ock(-0.40)`, `ung->ong(-0.45)`, `uk->ok(-0.45)`, `e->eah/ea(-0.35)`, `ei/ai->ay(-0.30)`, `ik->ick(-0.35)`, `iu->ew/iew(-0.30)`, `oe->oeh(-0.25)/ur(-0.30)/er(-0.35)`, `oeng->eong/oeng(-0.25)/ueng(-0.30)`, `oek->oek(-0.25)/uek(-0.30)`, `i->ee(-0.30)`. **Historical Velar/Glottal/Zero (`"", g, k, h, ng`):** `am->om(-0.25)`, `ap->op(-0.30)`. **Attested Specifics:** `zi/ci->tsz/tze(-0.25)`, `si->sze(-0.15)/sz(-0.35)`, `ji->yee(-0.25)`, `joeng->young(-0.25)`, `di->d(-0.35)`. |
| **4** | `jyutping_to_eduhk_keys(base)` | `Non-JP` (`Tier 0 / 2`) | Non-academic-`j` keys (`-0.15`): `z->dz`, `c->ts`; `eoi->oey`, `eon->oen`, `eot/oet->oet`, `yu->y/yue`, `yun->yn/yuen`, `yut->yt/yuet`; zero-onset `jyu/jyun/jyut -> y/yn/yt` (`-0.25`). Academic `j*` forms route to Priority 6. |
| **5** | `jyutping_to_guangdong_keys(base)` | `Non-JP` (`Tier 0 / 2`) | All `-0.25`: `gw/kw -> gu/ku` (preserving `fin`, plus `aa* -> a*`, plus `ong -> ang`), `c/s -> q/x` before `i*` or `yu*` (dropping `y` in `yu*`), and `aau/au -> ao` across `_both_habitual_inits(init)` plus `zao` for `z`. |
| **6 (Last)** | `_render_jyutping_last_keys(base)` | `JP-Last` (`Tier 1 / 3`) | Exact toneless LSHK Jyutping base (`0.0`) plus EduHK academic `j*` forms (`jyu -> jy/jyue`, `jyun -> jyn/jyuen`, `jyut -> jyt/jyuet` at `-0.15`). Routed strictly to `Tier 1` (BMP/HKSCS) or `Tier 3` (rare-plane). |

### 4.2 Layer A: Bounded 1-Hop Spoken `懶音` Expansion

1. **Initial Mergers (`expand_spoken_initial_bases`, `SPOKEN_INITIAL_OFFSET = -0.60`):**
   - Bidirectional `m <-> ng` (excluding `hm`, `hng`).
   - Bidirectional `n <-> l` when target base is phonotactically valid (`split_init_final != None`).
   - Bidirectional `ng <-> ""` when `fin[0] in ("a", "o", "e")` and `fin not in ("m", "ng")`.
   - Bidirectional `gw <-> g` and `kw <-> k` when `fin.startswith("o")`.
   - Rendered across all Layer B renderers (with `JP-Last` staying in `Tier 1 / 3`); **MUST NOT** chain into coda mergers.
2. **Coda Mergers (`expand_spoken_coda_bases`, `SPOKEN_CODA_OFFSET = -0.85`):**
   - Exact 10-pair bidirectional `CODA_MERGER_MAP`: `aang<->aan`, `ang<->an`, `eng<->en`, `ing<->in`, `ong<->on`, `aak<->aat`, `ak<->at`, `ek<->et`, `ik<->it`, `ok<->ot`.
   - Rendered **exclusively** onto primary `0.0`-offset non-Jyutping keys (`_render_primary_layer_b`: `Yale`, `Sidney Lau`, `Traditional HK`); **MUST NOT** chain with initial mergers or emit into `Tier 1 / 3`.

### 4.3 Multi-Syllable Single-Character Ligatures & Exact Equivalence Groups

1. **Multi-Syllable Ligatures (`呎`, `吋`, `嗧`, `瓩`):** Non-`0%` multi-token single-character rows from `rime/rime-cantonese` score at `_compute_rime_only_score(ch, info) - 0.10`. Keys are generated as pure-scheme `0.0`-offset Cartesian products in priority order (`Yale`, `Sidney Lau`, `Traditional HK` -> `Non-JP` tier; then `LSHK` -> `JP-Last` tier), deduplicated, capped at `MAX_LIGATURE_KEYS = 24` and `MAX_KEYSTROKE = 12`.
2. **Exact Sibling-Key Equivalence Unification (`EQUIVALENT_KEY_GROUPS`):** Before `_apply_archaic_variant_guard`, the configured equivalence group `("ngo", "or", "ngoh", "ngor", "oh")` is unified to the best-`(tier, score)` candidate union so every sibling emits the exact same `156`-entry sequence.

---

## 5. Four-Tier Ranking, Corpus Scoring & Hong Kong Hygiene Contract

### 5.1 Total Ordering Key

Within every `.cin` key bucket, candidates sort deterministically by the 4-tuple:

```python
(tier, -score, best_yy_rank.get(ch, 999_999), ord(ch))
```

- `Tier 0` (`TIER_NON_JYUTPING_BMP`): Non-Jyutping BMP or `ch in COMMON_HK_HKSCS_CHARS` (`43` characters).
- `Tier 1` (`TIER_JYUTPING_BMP`): Jyutping / academic-`j*` BMP or `ch in COMMON_HK_HKSCS_CHARS`.
- `Tier 2` (`TIER_NON_JYUTPING_RARE`): Non-Jyutping CJK Ext-A (`0x3400..0x4DBF`) or non-BMP (`> 0xFFFF`) outside `COMMON_HK_HKSCS_CHARS`.
- `Tier 3` (`TIER_JYUTPING_RARE`): Jyutping / academic-`j*` CJK Ext-A or non-BMP outside `COMMON_HK_HKSCS_CHARS`.

### 5.2 Corpus Gating, Scoring & Orthography Constants

| Constant / Rule | Normative Value | Purpose |
| :--- | :--- | :--- |
| `YY_ZERO_PCT_ATTESTATION_MAX_RANK` | `15_000` | Rejects Rime `0%` phantom readings unless attested in YuetYam's frequency-ranked head (`SingleRank < 15,000`) or `ESSENTIAL_CANTO_CHARS` (`111` entries). |
| YuetYam base log-rank score | `clip(-2.10 - 1.25 * log10(eff_rank + 1), -8.8, -2.10)` | Primary Rime readings (`unweighted` or `>= 20%`) bound `eff_rank = min(pair_rank, max(best_yy_rank[ch], 1500))`. Rare-plane non-HKSCS receives `-2.20` clipped to `[-9.5, -8.2]`. |
| Colloquial minor-reading exemption | `max_explicit_pct >= 5.0` AND `eff_rank < 15,000` AND `yy_phrase_pair_counts >= 20` | Exempts active Hong Kong spoken variants (`撐, 聲, 請, 驚, 命`) from the `-1.50` minor-reading (`<= 10%`) penalty. |
| Bound-morpheme phrase floor | `MORPHEME_PHRASE_SCORE_FLOOR = -6.58` at `>= 25` YuetYam phrases | Protects high-frequency bound BMP morphemes (`麼 #5` on `moh`) without displacing top-3,500 standalone benchmarks (`柏 -6.351`). |
| Zero-YuetYam Rime-only BMP cap | `clip(-8.6 + 1.2 * (pct / 100.0), -8.8, -7.40)` | Prevents obscure Rime-only BMP glyphs from outranking empirical HK words; rare-plane non-HKSCS receives `-2.40` clipped to `[-9.5, -8.4]`. |
| `YUETYAM_BENZI_NORMALIZATION` | `𧦠->呃`, `𠶧->掂`, `爲->為`, `僞->偽`, `衆->眾` | Single-scalar normalization applied on YuetYam ingest with Unicode `NFC`. |
| `ARCHAIC_TO_STANDARD` | `喫->吃`, `个->個`, `爲->為`, `僞->偽`, `衆->眾`, `牀->床`, `羣->群`, `撑->撐` | Promotes standard HK glyph to peak rank and caps archaic variant at `std_score - 1.25` in the same tier (never lifting archaic forms upward). |
| `HK_COSTANDARD_PAIRS` | `("恆", "恒")` (`COSTANDARD_PARITY_GAP = 0.05`) | Keeps accepted Hong Kong co-standard glyphs within `0.05` in the higher tier. |
| Character Hygiene | Zero PUA (`U+E000..U+F8FF`, `>= U+F0000`), single-scalar NFC Han characters only | Guarantees zero tofu boxes and strict Unicode compliance. |

---

## 6. Normative `.cin` Artifact Format & Verified Checksum

`NewYale.cin` conforms strictly to OpenVanilla `.cin` v1 and `KeyKeyMac` / `KeyKeyWin` (`EngineRust/src/cin.rs`):

| Specification Field | Normative / Verified Value |
| :--- | :--- |
| Encoding & Line Endings | UTF-8 (no BOM), LF (`\n`), zero NUL bytes |
| Required Directives | `%gen_inp`, `%ename NewYale`, `%cname 新耶魯`, `%tcname 新耶魯`, `%scname 新耶鲁`, `%encoding UTF-8`, `%selkey 1234567890`, `%auto_compose true`, `%max_keystroke 12` |
| Prohibited Directives | No `%endkey`; `%keyname` strictly `a..z` (`26` lowercase letters) |
| Key & Character Scale | `2,488` distinct keys · `27,050` unique characters (`18,593` BMP/HKSCS + `8,457` rare-plane) · `179,651` pairs (`130,414` BMP/HKSCS + `49,237` rare-plane) · max key length `9` |
| Key-Length Distribution | Len `1`: `8` · Len `2`: `130` · Len `3`: `784` · Len `4`: `956` · Len `5`: `464` · Len `6`: `95` · Len `7`: `31` · Len `8`: `12` · Len `9`: `8` |
| Artifact Size & SHA-256 | `1,566,004` bytes · `96490cf63fdc0b373b754fbd6c2f7742d8b5972221b3bed51484ffe2b99e2b1a` |
| Standalone Header Compliance | Embeds creator credit (`Keith Li`), MIT notice, pinned Git commit SHAs, SHA-256 digests, and full `CC-BY-4.0` attribution inside `#` header comments |

---

## 7. Host Engine Requirements & Conformance Verification

A conformant `NewYale` host engine:
1. **MUST** preserve exact `%chardef` row order as the cold-start prior (`Tier 0 < Tier 1 < Tier 2 < Tier 3`, `0` tier inversions).
2. **MUST** keep `%selkey 1234567890` invariant during composition and support live composition (`%auto_compose true`) over lowercase `a..z` keys.
3. **SHOULD** enable offline local dynamic frequency personalization (`use_dynamic_frequency = true`, as implemented via SQLite WAL in **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)** and **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)**) so each typist's chosen character under shared multi-habit keys rises immediately to `#1`.
4. **SHOULD** support composition wildcards (`?` / `*`) for uncertain spellings.

### Conformance Certification Commands

```powershell
python build_newyale_cin.py --verify
python -m unittest discover -s tests -v
```

A `0` exit code from `--verify` (confirming exact SHA-256 `96490cf63fdc0b373b754fbd6c2f7742d8b5972221b3bed51484ffe2b99e2b1a`) and `10/10 OK` from `tests/test_newyale_cin.py` certify full `NewYale v1.0.0` conformance.

---

## 8. Academic Citation

```text
Li, King Wah (Keith). (2026). NewYale (新耶魯): A Clean-Room Multi-Habit Hong Kong Cantonese Phonological Standard and Four-Tier Adaptive Lexicon (Version 1.0.0) [Computer software and specification]. https://github.com/keithligh/NewYale

李勁華（2026）。《新耶魯（NewYale）：開放式多習慣香港粵語音韻標準與四層零交錯確定性單字碼表》（1.0.0 版）［電腦軟件與技術規範］。https://github.com/keithligh/NewYale
```
