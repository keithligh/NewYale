# NewYale (`新耶魯`) v1.0.0: Formal Research Methodology & Historical-Phonological Foundations

**Status:** Stable v1.0.0
**Author:** King Wah (Keith) Li · 李勁華 ([keithli.com](https://keithli.com) · [LinkedIn](https://www.linkedin.com/in/keithlihk/))
**License:** MIT License (clean-room compiler, phonological rules & specification) · CC-BY-4.0 Adapted Material (`NewYale.cin` output; strict `MIT + CC0-1.0 + CC-BY-4.0` data firewall)
**Companion Documents:** [`COMPLETE_REFERENCE.md`](COMPLETE_REFERENCE.md) (Single-File Complete Edition) · [`SPECIFICATION.md`](SPECIFICATION.md) · [`PORTING_GUIDE.md`](PORTING_GUIDE.md) · [`CITATION.cff`](../CITATION.cff) · [`README.md`](../README.md) · [`README.en.md`](../README.en.md)

---

## 1. Epistemological Premise & Falsifiable Engineering Methodology

**`NewYale` (`新耶魯`) is not an ad-hoc word list or a patchwork of manual spelling overrides.** Every orthographic branch, vowel correspondence, single-hop sound-merger bound, candidate tier boundary, bimodal corpus filter, and Hong Kong variant-hygiene rule in this standard is derived from primary historical philology (1859–1977) and peer-reviewed scholarship across six scientific disciplines:

1. **Historical Cantonese Philology & Hong Kong Onomastic Phonology** (the two-branch 19th-century missionary bifurcation, diacritic stripping in colonial civil registries, and mid-20th-century English-orthography regularizations)
2. **Synchronic Hong Kong Cantonese Sociophonetics** (empirically documented onset, labiovelar, and alveolar-velar coda mergers known collectively as `懶音`)
3. **Human-Computer Interaction, Skill Automaticity & Adaptive Personalization** (toneless modelessness, memory-instance consistency, and static-prior / local-posterior Bayesian co-design)
4. **Information Theory & Graphemic Collision Algebra** (zero-interleaving lexicographic tiering across colliding orthographic systems, specifically resolving the `j- = /ts/` vs. `j- = /j/` collision)
5. **Corpus Forensics & Statistical Lexicography** (bimodal rank-gap separation of attested Hong Kong speech from alphabetical *fanqie* tails, colloquial reading protection, bound-morpheme attenuation, and Hong Kong orthographic hygiene)
6. **Clean-Room Intellectual Property Engineering & Reproducible Science** (strict separation of uncopyrightable phonological sound-correspondence rules from SHA-256-pinned plain-text pronunciation corpora)

### Four-Stage Formal Research-to-Implementation Pipeline

No rule enters [`build_newyale_cin.py`](../build_newyale_cin.py) unless it passes all four methodological stages:

| Stage | Methodological Question | Formal Output in `NewYale` |
| :--- | :--- | :--- |
| **1. Philological & Theoretical Derivation** | What documented historical romanisation branch, acoustic vowel realization, spoken merger, or cognitive mechanism causes Hong Kong speakers to spell a syllable in a given way? | Explicit derivation grounded in primary dictionaries (1859–1977) and peer-reviewed linguistics/HCI scholarship (Sections 2 to 7 below). |
| **2. Mathematical Invariant & Noise-Floor Bound** | What formal algebraic constraint accommodates the habit cleanly **without** leaking short `[ɐ]` into long `aa*`, hijacking uncontested keys, triggering combinatorial explosion, or interleaving tiers? | Closed-form bounds: 1-hop non-chaining `Layer A`, `4`-tier lexicographic product `(tier, -score, best_yy_rank, ord(char))`, `15,000`-rank bimodal gate, `179,651 <= 250,000` pair ceiling. |
| **3. Deterministic Clean-Room Corpus Synthesis** | Can the complete `.cin` table be compiled offline from content-addressed, permissively licensed plain-text pronunciation datasets with zero third-party `.cin` tables or name lists copied? | Two SHA-256-pinned upstream corpora (`CC0-1.0` + `CC-BY-4.0`) + `MIT` baseline hygiene constants compiled deterministically (`python build_newyale_cin.py --verify`). |
| **4. Falsifiable Verification** | What executable counterexample would disprove our claim if a phonological, ranking, hygiene, or firewall invariant broke? | `10` comprehensive automated test suites in [`tests/test_newyale_cin.py`](../tests/test_newyale_cin.py) locking every historical branch, Page-1 benchmark, `j-` collision boundary, rare-plane boundary, and license-firewall rule. |

---

## 2. Domain I: Historical Philology of Hong Kong Cantonese Romanisation (1859–1977)

### 2.1 Resolving the "System Without a System" Paradox

Hong Kong personal names, birth certificates, identity cards, passports, and bilingual street plaques have long puzzled observers because the same Cantonese syllable routinely surfaces in multiple English spellings (`關` as `Kwan`, `Kwaan`, `Gwaan`, `Gwan`, or `Guan`; `張` as `Cheung`, `Cheong`, `Tseung`, `Jeung`, or `Chueng`; `柏`/`百`/`白` as `Pak`, `Paak`, or `Bak`). Kataoka & Lee (2008), Kataoka (2014), and Cheng (2014) demonstrated that Hong Kong's conventional romanisation is not random noise, but a layered historical sedimentation ("a system without a system" / 「一個亂中有序的系統」).

**Original Research Contribution (King Wah (Keith) Li / 李勁華, 2026):** Rather than copying any external name table or ad-hoc lookup list, `NewYale` proves that living Hong Kong spellings decompose cleanly into **two orthogonal 19th-century missionary branches** plus **four modern pedagogical, acoustic, and vernacular regularizations**, all expressible as deterministic clean-room functions over a single internal phonological pivot (`Jyutping` initial + final + tone).

### 2.2 Branch A: The Continental-Vowel Diacritic-Stripped Lineage (Eitel 1877; Dyer Ball 1883/1888)

In *A Chinese Dictionary in the Cantonese Dialect* (Eitel, 1877) and *Cantonese Made Easy* (Dyer Ball, 1883; 2nd ed. 1888), German and British missionary lexicographers followed Continental European vowel values and distinguished long vs. short vowels primarily with **acute diacritics** (`á` vs. `a`, `ó` vs. `o`, `ú` vs. `u`), while using single voiceless letters (`p, t, k, kw, ch/ts, s/sh`) with spiritus asper (`p'`, `t'`, `k'`, `ch'`) for aspiration.

When British colonial clerks, postal telegraphers, and civil registries transcribed Chinese names onto typewriters and ASCII forms, both the spiritus asper and acute vowel diacritics were dropped systematically:

1. **Aspiration Merger:** Unaspirated `/p, t, k, kʷ, ts/` and aspirated `/pʰ, tʰ, kʰ, kʷʰ, tsʰ/` merged visually into `p, t, k, kw, ch/ts` (`關` `kwan`, `柏` `pak`, `志` `chi`, `家` `ka`, `賓` `pan`, `傑` `kit`, `俊` `chun`).
2. **Diacritic-Stripped Vowel Length Collapse:** Stripping acute accents merged long `/aː/` (`á`) and short `/ɐ/` (`a`) into single `a` (`kwan` 關, `pak` 柏/百/白, `ka` 家, `ta` 打), merged `ó/o -> o`, and yielded labialized velar `kwun` (`觀`, as in *Kwun Tong* 觀塘).

In [`build_newyale_cin.py`](../build_newyale_cin.py), `jyutping_to_hk_habitual_keys()` synthesizes this entire branch clean-room at primary offset `0.0`.

### 2.3 Branch B: The English-Digraph Missionary Lineage (Chalmers 1859/1870; 1888 Standard Romanization; Meyer & Wempe 1935/1947)

A parallel Anglophone missionary lineage initiated by John Chalmers (1859, 1870), codified as the **1888 *Standard Romanization*** (documented in Cowles, 1914), and refined in Bernard F. Meyer and Theodore F. Wempe's *The Student's Cantonese-English Dictionary* (1935; 3rd ed. 1947) replaced Continental diacritics with **English vowel digraphs**, yielding four distinctive phonological signatures still visible across Hong Kong today:

1. **Preserved Long `aa*` with Voiceless Initials (`-0.30` offset, strict short-`[ɐ]` exclusion):** Unlike stripped Eitel/Dyer Ball, 1888 Standard Romanization and Meyer–Wempe retained doubled `aa` exclusively for phonological `/aː/` before codas (`paak` 百/白, `taai` 大, `taan` 單, `kaai` 街, `kaan` 間, `kwaan` 關, `tsaam`/`chaam` 站, `shaam` 三, `shaan` 山). Crucially, short `/ɐ/` syllables (`北 bak1`, `新 san1`, `心 sam1`) **never** take `aa*`; `NewYale` encodes this exact phonological contrast and enforces negative non-leakage assertions in `test_historical_1888_sr_1947_meyer_wempe_and_ed_ccc_rules`.
2. **Retention of 19th-Century Velar/Glottal/Zero `[ɔm]/[ɔp]` (`-om` at `-0.25`, `-op` at `-0.30`):** Historical 19th-century Cantonese pronounced labial-coda syllables after velar, glottal, and zero initials (`g, k, h, ng, ∅`) with rounded `[ɔm]` / `[ɔp]` before later labial dissimilation merged them with `[ɐm]` / `[ɐp]` (Kataoka, 2014). This explains enduring Hong Kong toponyms and surnames: `hom` (`磡` *Hung Hom* 紅磡, `含`, `堪`), `hop` (`合` *Wo Hop Shek* 和合石), `kom` (`甘`/`柑`), `kop` (`鴿`), `om` (`庵`), and `op` (`噏` via Layer A).
3. **Unspelt Homorganic Glides `[j]` and `[w]` (`-0.35` offset):** 1888 Standard Romanization and Meyer–Wempe omitted overt `y-` before high front vowels (`i` 衣/醫/意, `iu` 姚/要, `im` 嚴, `in` 賢, `ip` 葉, `it` 熱, `ue` 余, `uen` 袁, `uet` 月, plus pre-1960 `un` 元/袁) and omitted overt `w-` before rounded back `oo*` (`oo` 胡, `ooi` 會, `oon` 碗/換, `oot` 活).
4. **Mid-Front Rounded `[œː]` as `oeh` (`-0.25` offset):** Meyer–Wempe represented open `/œː/` as `oeh` (`hoeh` 靴, `koeh` 鋸, `toeh` 朵), complementing Sidney Lau's `euh` (`heuh`, `geuh`, `deuh`).

### 2.4 Modern Pedagogical, Acoustic & Everyday Hong Kong Regularizations (1958–2022)

Four additional living traditions complete the Layer B synthesis:

1. **Cantonese Yale Backbone (Huang & Kok, 1958):** Developed at Yale University and taught for decades at CUHK's Yale-China Chinese Language Centre, Yale maps unaspirated/aspirated stops to intuitive English voicing pairs (`b/p, d/t, g/k, gw/kw, j/ch`), writes palatal `/j/` as `y-`, distinguishes open `-a` from medial `-aa-`, and marks low-register Yang tones (`4–6`) with post-nuclear `-h` (`_insert_yale_low_h`, `-0.35` offset: `ngoh` 我, `haih` 係, `giht` 傑, `yuhn` 元, `yuht` 月, `mh` 唔, `ngh` 吳) plus explicit open `-aa` (`gaa`, `baa`, `maa`, `-0.35`).
2. **Sidney Lau (1977) & Acoustic Vowel Realizations (Bauer & Benedict, 1997; Zee, 1999):** Acoustic formant measurements by Bauer & Benedict (1997) and Zee (1999) confirm two critical phonetic realities of modern Hong Kong Cantonese:
   - The diphthong transcribed phonemically as `/ou/` is realized with a short, weak off-glide close to cardinal `[o]`, explaining why Sidney Lau (1977) and decades of Hong Kong typists spell `好` as `ho`, `高`/`告` as `go`, `都`/`到` as `do`, `部`/`報` as `bo`, and `做`/`早` as `jo` (`"ou": [("o", 0.0)]` in `jyutping_to_sidney_lau_keys`), reserving `-oh`/`-or`/`-aw` for open `/ɔː/` (`boh` 波, `doh` 多, `goh` 哥, `law` 羅).
   - The rimes transcribed phonemically as `/uŋ/` and `/uk/` have lowered, back-rounded acoustic nuclei `[oŋ]` and `[ok]` (Bauer & Benedict, 1997), driving pervasive everyday `-ong` (`dong` 東, `gong` 工/公, `long` 龍, `hong` 紅, `jong` 中, `yong` 用) and `-ok` (`fok` 服/福, `lok` 六, `dok` 讀, `ok` 屋) spellings (`-0.45` offset via `_both_habitual_inits`).
3. **Voiced-Initial Symmetry, Mid-20th-Century Code-Book & Kongish Rimes (Cheng, 2014; Wetters, 2021; Lau & de Sousa, 2022):**
   - **Voiced single-`a` symmetry (`-0.25`):** Everyday Hong Kong street signs (*Dai Fat Street* 大發街) and informal typing apply `[aː] -> a*` symmetrically across voiced initials (`gwan` 關, `dai` 大, `gai` 街/解, `dan` 但/單/蛋, `ban` 班/辦, `bat` 八, `bak` 白/百, `bau` 包) via `_both_habitual_inits(init)`. Crucially, `_both_habitual_inits("z")` yields `("j", "ch", "ts")` and **never** emits `z-`, preventing Tier-0 `ou -> o` or `ung -> ong` from hijacking uncontested pure-Jyutping `zo` (`咗 #1`).
   - **Mid-20th-century short `[ɐ]` English-orthography shifts:** `-un/-ut` (`-0.35`: `sun` 新, `chun` 陳/真, `kut` 吉 *Kut Shing Street*, `put` 畢, `yut` 日), `-en` (`-0.45`: `sen` 晨), `-eng` (`-0.40`: `heng` 恆/恒/杏 *Heng Fa Chuen*, `teng` 鄧), and street-sign `-ck` codas (`-uck` `-0.40` `tuck` 德 *Po Tuck Street*; `-ock` `-0.40` `lock` 樂, `kwock` 郭; `-ick` `-0.35` `yick` 益/易).
   - **Surname, vowel-metathesis, and Kongish spoken rimes:** `-oy` (`choy/tsoy` 蔡), `-um/-up` (`yum` 任/飲, `lum` 林, `shum` 岑, `yup` 入), `-ow` (`yow` 丘/邱, `chow` 周), `-oo` (`soo` 蘇), `-or/-aw` (`or` 柯/我, `law` 羅), `-ay` (`may` 美, `tay` 睇), `-ew/-iew` (`yew` 姚, `chew/chiew` 趙), `-eong/-oeng` (`leong` 梁, `cheong` 張), `-ueng/-uek` metathesis (`-0.30`: `shueng` 想, `chueng/jueng` 張, `lueng` 兩, `yueng` 樣/楊, `hueng` 香), `-ee` (`dee` 啲, `yee` 怡/意), `tsz/tze` 慈/子, `sze/sz` 施/司, `young` 楊, `d` 啲, and Kongish `-eah/-ea` (`cheah/chea` 謝/車) and `-ur/-er` (`hur` 靴, `jer` 啫) documented by Wetters (2021) and Lau & de Sousa (2022).
4. **EduHK / ILE (`教院拼音`) & Guangdong / Pinyin-Influenced Cantonese:** Accommodates non-`j*` EduHK (`dz/ts`, `-oey/-oen/-oet`, `-y/-yn/-yt` at `-0.15/-0.25`) and Mainland/Guangdong habits (`gw/kw -> gu/ku`, `c/s -> q/x` before `i*/yu*`, `-aau/-au -> -ao` at `-0.25`, e.g. `guan` 關 `#1`, `guang` 廣, `bao` 包).

---

## 3. Domain II: Synchronic Hong Kong Cantonese Sound Mergers (`懶音`) & Bounded Single-Hop Composition

### 3.1 Empirical Sociophonetic Foundation

Decades of quantitative sociophonetic fieldwork in Hong Kong Cantonese (Yeung, 1980; Bourgerie, 1990; Bauer & Benedict, 1997; Zee, 1999; To, McLeod, & Cheung, 2015) document five widespread synchronic mergers among native Hong Kong speakers:

1. **Alveolar Nasal / Lateral Onset Merger:** `/n-/ <-> /l-/` (`你 nei -> lei/li/lee`, `男 naam -> laam/lam`, `女 neoi -> lui`).
2. **Velar Nasal Onset Elision & Hypercorrection:** `/ŋ-/ <-> ∅-` before non-high vowels `a, o, e` (`我 ngo -> o/or`, `牛 ngau -> au/ow`, `噏 ngap -> ap -> up`, `愛 oi -> ngoi`, `安 on -> ngon`).
3. **Syllabic Nasal Merger:** `/m̩/ <-> /ŋ̩/` (`唔 m -> ng`, `五 ng -> m`), strictly excluding aspirated interjections `hm` and `hng`.
4. **Pre-Rounded Labiovelar Delabialization:** `/kʷ-, kʷʰ-/ <-> /k-, kʰ-/` before `o*` (`國 gwok -> gok/kok`, `廣 gwong -> gong`, `過 gwo -> go/gor/kor`).
5. **Alveolar-Velar Nasal & Stop Coda Mergers:** `/-ŋ/ <-> /-n/` and `/-k/ <-> /-t/` across the five compatible nuclei `aa, a, e, i, o` (`生 saang -> saan`, `恒 hang -> han`, `明 ming -> min`, `成 sing -> sin`, `識 sik -> sit`, `得 dak -> dat`), codified in the 10-pair bidirectional `CODA_MERGER_MAP`.

### 3.2 Bounded Single-Hop Expansion Theorem (Preventing Combinatorial Explosion)

Let $\mathcal{M}_I(b)$ denote the set of 1-hop initial-merger bases of canonical Jyutping base $b$, $\mathcal{M}_C(b)$ its 1-hop coda-merger base (cardinality $\le 1$), $\mathcal{R}(b, t)$ the full Layer B non-Jyutping renderer set, and $\mathcal{R}_0(b)$ the primary (`offset == 0.0`) non-Jyutping subset (`Yale`, `Sidney Lau`, `Traditional HK`).

An unconstrained transitive closure applying $\mathcal{M}_I \circ \mathcal{M}_C$ across all orthographic variants would inflate candidate counts multiplicatively ($O(|\mathcal{M}_I| \cdot |\mathcal{M}_C| \cdot |\mathcal{R}|)$), exceeding the `250,000`-pair engine memory envelope while flooding short `a–z` keys with 2-hop false positives. `NewYale` enforces a **strictly additive, single-hop expansion operator**:

$$K_{\text{non-JP}}(b, t) = \underbrace{\mathcal{R}(b, t)}_{\text{offset } 0.0} \;\cup\; \underbrace{\bigcup_{b' \in \mathcal{M}_I(b)} \bigl(\mathcal{R}(b', t) + \Delta_I\bigr)}_{\Delta_I = -0.60,\ \text{no coda chain}} \;\cup\; \underbrace{\bigcup_{b'' \in \mathcal{M}_C(b)} \bigl(\mathcal{R}_0(b'') + \Delta_C\bigr)}_{\Delta_C = -0.85,\ \text{primary non-JP only}}$$

where duplicate `(key, char)` hits retain strictly the highest-ranking `(tier, score)` tuple via `_merge_bucket_candidate`. Similarly, multi-syllable single-character measurement ligatures (`呎`, `吋`, `嗧`, `瓩`) take pure-scheme primary Cartesian products ($\bigcup_{S \in \{\text{Yale, Lau, HK}\}} \prod_i S_0(b_i)$, capped at `MAX_LIGATURE_KEYS = 24` and `MAX_KEYSTROKE = 12`) with zero cross-scheme hybridization.

**Empirical Bound Result:** Across all `27,050` unique surviving characters, this bounded architecture compiles to exactly **`2,488` keys** and **`179,651` `(key, char)` pairs** (`71.86%` of the `250,000`-pair ceiling, max key length `9`), keeping the complete UTF-8 artifact compact at `1,566,004` bytes (`~1.49 MiB`).

---

## 4. Domain III: Cognitive-Motor Ergonomics, Toneless Modelessness & Adaptive Personalization

### 4.1 Toneless Modeless Selection & Instance Automaticity

Human-computer interaction theory (Raskin, 2000; Tesler, 2012) demonstrates that hidden modes cause unavoidable errors because human conscious attention remains anchored on the semantic message being written rather than input state. Gordon D. Logan's *Instance Theory of Automatization* (1988) and Timothy A. Salthouse's transcription-typing pipeline model (1986) further establish that fluent typing speed depends on **consistent stimulus-to-response mapping**.

In everyday Hong Kong Cantonese typing, requiring tone numbers `1–6` introduces two compounding cognitive bottlenecks: (1) forcing explicit metalinguistic tone classification (`3` vs. `6`, or `2` vs. `5`) mid-sentence, and (2) hijacking numeric keys `1–6` away from candidate selection. `NewYale` eliminates tone-digit modes completely:
- `%keyname` is strictly lowercase `a..z` (`26` alphabetic keys, zero numeric keynames, zero `%endkey`).
- `%selkey 1234567890` preserves invariant digit-selection muscle memory across all states (`%auto_compose true`).

### 4.2 Static Cold-Start Prior vs. Local Bayesian Dynamic Posterior

Uniting six Hong Kong spelling habits into toneless `a–z` keys intentionally creates controlled homographic overlap (for example, `kwan` legitimately represents both traditional HK `關` and Yale `昆`/`坤`; `pak` represents both `柏`/`百`/`白` and Yale `拍`/`魄`; `chun` represents both `俊`/`陳`/`真` and Yale `春`). Under Shannon's noisy-channel framework (1948), `NewYale` solves this through a **two-stage static-prior / local-posterior co-design**:

1. **Cold-Start Prior (`NewYale.cin`, Static Order):** Empirically calibrated frequencies guarantee that every benchmark character lands directly on **Page 1 (`#1–#10`)** on first use across every major habit (`關`: `gwaan #1`, `kwan #2`, `gwan #2`, `kwaan #1`, `guan #1`; `柏`: `paak #5`, `pak #10`; `志`: `ji #5`, `chi #7`, `zi #5`; `家`: `ga #1`, `gaa #1`, `ka #1`; `賓`: `ban #8`, `pan #10`; `傑`: `git #2`, `kit #3`; `俊`: `jeun #1`, `chun #2`, `jun #2`, `dzoen #1`, `zeon #1`).
2. **Personal Posterior (`KeyKeyMac` & `KeyKeyWin`, Offline SQLite WAL):** Host engines enabling `use_dynamic_frequency = true` update each individual writer's local selection posterior $P_u(c \mid k)$ offline in SQLite WAL with zero cloud telemetry, promoting the writer's own habitual character to `#1` after a single selection. This formalizes why static OS `.cin` loaders (which freeze candidate order permanently) cannot realize multi-habit Cantonese convergence, whereas `KeyKeyMac` (macOS) and `KeyKeyWin` (Windows 11) unlock its full ergonomic design.

### 4.3 Exact Sibling-Key Equivalence Closure (`EQUIVALENT_KEY_GROUPS`)

For the deeply interchangeable Hong Kong spellings of `我` (`G = ("ngo", "or", "ngoh", "ngor", "oh")`), minor orthographic offsets (`-0.25` vs. `-0.35` vs. `-0.60`) would otherwise cause subtle ordering divergence across sibling keys. `NewYale` applies a formal **best-rank union closure** (`_unify_equivalent_key_groups`) before archaic-variant guarding:

$$U(G)(c) = \min_{\preceq} \bigl\{ (T_k(c),\ -S_k(c)) : k \in G,\ c \in B_k \bigr\}, \qquad \forall k \in G:\ B_k \leftarrow U(G)$$

This mathematically guarantees that all five sibling keys (`ngo`, `or`, `ngoh`, `ngor`, `oh`) emit the **exact same `156` candidates in the exact same order**, beginning with `我` (`#1`), `哦`, `餓`, `阿`, `鵝`, `屙`, `娥`, `柯`, `臥`, `蛾`, `傲`.

---

## 5. Domain IV: Graphemic Collision Algebra & Strict Four-Tier Zero-Interleaving Total Order

### 5.1 The `j- = /ts/` vs. `j- = /j/` Collision & Impossibility of Flat Penalty Separation

A structural conflict exists between everyday Hong Kong spelling traditions and academic LSHK Jyutping (1993) / EduHK notation:
- In **Cantonese Yale, Sidney Lau, and English-influenced Hong Kong spelling**, `j-` represents the affricate `/ts/` (`知, 志, 就, 走, 真, 張, 中, 俊`), while `/j/` is written `y-` (`依, 有, 人, 一, 要, 嘢, 魚, 元, 月, 楊, 用`).
- In **LSHK Jyutping and EduHK academic notation**, `j-` represents IPA `/j/` (`ji` 依, `jau` 有, `jan` 人, `jat` 一, `jyu` 魚, `jyun` 元, `jyut` 月, `joeng` 楊, `jung` 用).

Exactly **15 keys** collide across these two phoneme classes:
`ji`, `jau`, `jan`, `jat`, `jiu`, `je`, `jyu`, `jyun`, `jyut`, `joeng`, `joek`, `jing`, `jin`, `jung`, `juk`.

**Proposition (Impossibility of Flat Additive-Offset Non-Interleaving):** Under a single scalar score $S(k, c)$ bounded on $[-9.50, -2.10]$, any finite Jyutping penalty $\Delta_{\text{JP}} \in (-6.0, 0)$ leaves high-frequency Jyutping words (`一 -2.25`, `有 -2.32`, `人 -2.45`, `要 -2.48`) scoring strictly higher than legitimate mid-tail Yale `/ts/` BMP words (`-6.5` to `-8.6`, e.g., `肘`, `帚`, `甄`, `疹`, `姪`, `窒`, `貯`, `桌`, `鵲`, `灼`, `剩`, `贖`, `簇`), causing uncontrolled interleaving; conversely, pushing $\Delta_{\text{JP}} < -7.0$ pushes Jyutping BMP words behind rare CJK Extension A/Plane-2 non-Jyutping characters.

### 5.2 Strict Lexicographic Product Order (`Tier 0 < Tier 1 < Tier 2 < Tier 3`)

`NewYale` resolves both hazards cleanly via an explicit **four-tier lexicographic product sort** (`(tier, -score, best_yy_rank, ord(char))`):

| Tier | Partition Membership | Ordering Guarantee |
| :---: | :--- | :--- |
| **`0`** | Non-Jyutping BMP & `43` `COMMON_HK_HKSCS_CHARS` (`Yale`, `Sidney Lau`, `Traditional HK`, `EduHK non-j*`, `Guangdong`, `Layer A 懶音`) | Strictly precedes every `Tier 1`, `Tier 2`, and `Tier 3` entry on every key (`0` inversions). |
| **`1`** | LSHK Jyutping, EduHK academic `j*` (`jy, jyue, jyn, jyuen, jyt, jyuet`), and Jyutping-only ligatures on BMP & `COMMON_HK_HKSCS_CHARS` | Strictly follows all `Tier 0` BMP entries on colliding `j-` keys with **zero interleaving**, while preserving natural Page-1 order on uncontested pure-Jyutping keys (`zi`, `zeon`, `zo`, `heoi`, `keoi`, `ceot`, `zoeng`, `coeng`). |
| **`2`** | Non-Jyutping rare-plane CJK (`U+3400..U+4DBF` Ext-A and `> U+FFFF` Plane-2+ outside `COMMON_HK_HKSCS_CHARS`) | Strictly follows all BMP/HKSCS entries across all `2,488` keys (`0` BMP-after-rare inversions). |
| **`3`** | Jyutping / academic-`j` rare-plane CJK | Strictly follows `Tier 2` rare-plane entries with **zero interleaving**. |

### 5.3 Verified Empirical Partition Across `NewYale.cin` & All 15 Colliding `j-` Keys

Direct verification against `NewYale.cin` confirms:
- **Global Plane Separation:** `130,414` BMP/HKSCS pairs (`18,593` unique characters) strictly precede `49,237` rare-plane pairs (`8,457` unique characters) across all `2,488` keys (`18,593 + 8,457 = 27,050` unique characters; `130,414 + 49,237 = 179,651` pairs; `0` inversions).
- **Complete 15-Key Colliding `j-` Boundary Audit:** Across all `14` colliding keys having fewer than `256` `Tier 0` entries, the demoted `Tier 1` Jyutping head remains reachable inside `KeyKeyMac` / `KeyKeyWin`'s `256`-candidate `Space` window; on `ji`, all `274` legitimate `Tier 0` `zi` BMP entries precede `依` (`#275`), while `依` remains `#1` on both `yi` and `yee`:

| Colliding Key | Total Candidates | `Tier 0` Non-Jyutping BMP Span | `Tier 1` Jyutping Onset (Leading Chars) | `Tier 2+3` Rare-Plane Onset | Within `256` Window? |
| :--- | :---: | :---: | :--- | :---: | :---: |
| **`ji`** | `740` | `#1–#274` (`274`) | `#275` (`依, 而, 以, 二`) | `#519` | `yi`/`yee` `#1` |
| **`jau`** | `416` | `#1–#126` (`126`) | `#127` (`有, 友, 又, 由`) | `#281` | Yes |
| **`jan`** | `376` | `#1–#140` (`140`) | `#141` (`人, 因, 忍, 印`) | `#277` | Yes |
| **`jat`** | `137` | `#1–#73` (`73`) | `#74` (`一, 日, 逸, 壹`) | `#108` | Yes |
| **`jiu`** | `228` | `#1–#57` (`57`) | `#58` (`要, 妖, 腰, 堯`) | `#167` | Yes |
| **`je`** | `92` | `#1–#37` (`37`) | `#38` (`嘢, 野, 夜, 惹`) | `#70` | Yes |
| **`jyu`** | `447` | `#1–#74` (`74`) | `#75` (`語, 於, 魚, 與`) | `#316` | Yes |
| **`jyun`** | `354` | `#1–#61` (`61`) | `#62` (`完, 遠, 圓, 園`) | `#250` | Yes |
| **`jyut`** | `142` | `#1–#57` (`57`) | `#58` (`月, 粵, 越, 閱`) | `#115` | Yes |
| **`joeng`** | `222` | `#1–#72` (`72`) | `#73` (`羊, 樣, 楊, 養`) | `#171` | Yes |
| **`joek`** | `126` | `#1–#50` (`50`) | `#51` (`若, 約, 藥, 弱`) | `#95` | Yes |
| **`jing`** | `437` | `#1–#171` (`171`) | `#172` (`應, 英, 形, 影`) | `#300` | Yes |
| **`jin`** | `453` | `#1–#171` (`171`) | `#172` (`現, 言, 煙, 燕`) | `#316` | Yes |
| **`jung`** | `346` | `#1–#135` (`135`) | `#136` (`用, 容, 勇, 佣`) | `#245` | Yes |
| **`juk`** | `193` | `#1–#78` (`78`) | `#79` (`肉, 玉, 慾, 欲`) | `#145` | Yes |

---

## 6. Domain V: Bimodal Corpus Forensics, Colloquial Protection & Hong Kong Orthographic Hygiene

### 6.1 Discovery of the `14,374`-Rank Bimodal Gap in `yuetyam/jyutping`

Cross-auditing pinned `rime/rime-cantonese` (`jyut6ping3.chars.dict.yaml`, `34,375` lines) against pinned `yuetyam/jyutping` (`jyutping.txt`, `185,704` lines) uncovered a sharp bimodal structure across all `279` unique strictly-`0%`-weighted Rime single-character `(char, base)` pairs:

1. **Empirically Ranked HK Cantonese Head (`SingleRank <= 9,182`, `27` unique pairs):** Genuine everyday Cantonese readings that Rime marks `0%` (e.g., `刷 saat` rank `419`, `餅 bing` `995`, `廳 ting` `1,042`, `唔 ng` `3,954`, `鱲 lap` `9,182`).
2. **Zero-Density Gap (`9,183 <= SingleRank <= 23,555`, `0` pairs):** A `14,374`-rank empty gap separating empirical frequency ranking from bulk dictionary backfill.
3. **Alphabetical *Fanqie* Backfill Tail (`SingleRank >= 23,556`, starting at line `167,938`, `176` unique pairs) + Absent (`76` pairs):** Archaic or bound *fanqie* phantom readings (`強 goeng6` `23,556`, `排 bik1` `23,673`, `份 ban1` `24,763`, `足 zyu3` `33,404`, and absent `家 ze1`; `27 + 176 + 76 = 279`).

Centering `YY_ZERO_PCT_ATTESTATION_MAX_RANK = 15,000` inside `[9,182, 23,556]` retains all `27` empirically attested Hong Kong readings (plus `ESSENTIAL_CANTO_CHARS`) while cleanly rejecting all `252` phantom/tail pairs.

### 6.2 Log-Rank Scoring, CanCLID `5%` Colloquial Exemption & Bound-Morpheme Floor

1. **Log-Rank Empirical Prior:** For YuetYam-attested pairs with effective rank $r_{\text{eff}}(c, b)$ (bounded by $\min(r(c, b), \max(r_{\text{best}}(c), 1500))$ when Rime marks the reading primary, i.e., unweighted or $\ge 20\%$):
   $$S_{\text{YY}}(c, b) = \text{clip}\!\bigl(-2.10 - 1.25 \log_{10}(r_{\text{eff}}(c, b) + 1),\ [-8.80, -2.10]\bigr)$$
   Non-exempt rare-plane glyphs in YuetYam receive $-2.20$ clipped to $[-9.50, -8.20]$.
2. **CanCLID `5%` Active Colloquial Reading Exemption:** CanCLID annotates living Hong Kong colloquial pronunciations at `5%` (`撐 caang` `SingleRank=1,044`, `44` phrases; `聲 seng` `243` phrases; `請 ceng` `36` phrases; `驚 geng` `55` phrases; `命 meng` `134` phrases) versus rare literary alternates at `3%` (`迫 baak1`). `NewYale` therefore exempts minor readings ($\le 10\%$) from the $-1.50$ penalty **if and only if** $p_{\text{Rime}} \ge 5.0\%$ AND $r_{\text{eff}} < 15,000$ AND $N_{\text{phrases}}(c, b) \ge 20$ (counted across valid 2-to-6-character YuetYam compounds without ever emitting multi-character entries).
3. **Constituent Bound-Morpheme Floor:** BMP characters occurring in $N_{\text{phrases}}(c, b) \ge 25$ multi-character YuetYam compounds (e.g., `麼 mo` in `什麼`/`甚麼`, `31` phrases) receive $\max(S, -6.58)$. Calibrating `-6.58` strictly below top-3,500 standalone benchmarks (`柏 -6.351`) and strictly above mid-tail rare glyphs (`饃 -6.665`, `蘑 -6.756`, `仫 -6.934`, `耱 -6.990`) places `麼` at `#5` on `moh` without perturbing benchmark `(pak, 柏)` `#10`.
4. **Zero-YuetYam Rime-Only BMP Cap:** Because Rime's `%` column reflects intra-character reading share rather than corpus frequency, BMP characters completely absent from YuetYam are capped at `[-8.80, -7.40]` (`-8.6 + 1.2 * (pct / 100.0)`), preventing `100%`-share obscure glyphs from outranking frequent Hong Kong characters.

### 6.3 Hong Kong Orthographic Hygiene & Descriptive Lexicographic Completeness

1. **Unicode NFC & Zero-PUA Guarantee:** Every emitted character is a single Unicode scalar in NFC; Private Use Area codepoints (`U+E000..U+F8FF`, `>= U+F0000`) and non-Han control/surrogate scalars are rejected at ingest (`0` PUA in `NewYale.cin`).
2. **Single-Scalar *Benzi* Normalization (`YUETYAM_BENZI_NORMALIZATION`):** Normalizes rare YuetYam archaic *benzi* scalars (`𧦠 U+279A0 -> 呃`, `𠶧 U+20DA7 -> 掂`, `爲 -> 為`, `僞 -> 偽`, `衆 -> 眾`) to standard Hong Kong usage.
3. **Hong Kong Standard Promotion, Monotone Variant Cap & Co-Standard Parity (`_apply_archaic_variant_guard`):**
   - For `ARCHAIC_TO_STANDARD` (`喫->吃`, `个->個`, `爲->為`, `僞->偽`, `衆->眾`, `牀->床`, `羣->群`, `撑->撐`), the standard Hong Kong glyph inherits the peak `(tier, score)` of the pair, and the archaic/variant form in the same tier is monotonically capped at $s_{\text{std}} - 1.25$ (never promoted upward).
   - For `HK_COSTANDARD_PAIRS` (`("恆", "恒")`), both accepted Hong Kong forms align within `COSTANDARD_PARITY_GAP = 0.05` in the higher tier so neither is buried behind unrelated homophones.
4. **Descriptive Lexicography (Trench, 1857; Landau, 2001):** Following modern scientific lexicography, `NewYale` preserves the full attested Hong Kong Cantonese character lexicon (`27,050` characters including `43` `COMMON_HK_HKSCS_CHARS` such as `𨋢, 邨, 埗, 鰂, 鱲` and multi-syllable measurement ligatures `呎, 吋, 嗧, 瓩`) without arbitrary lexical censorship.

---

## 7. Domain VI: Clean-Room Provenance & Reproducible Content-Addressed Compilation

To guarantee long-term legal safety for open-source and commercial IME ecosystems (`KeyKeyMac`, `KeyKeyWin`, and downstream adopters), `NewYale` enforces a **strict permissive-only license firewall**:

- **Zero Copied Romanisation Tables:** Every phonological converter in `build_newyale_cin.py` is authored 100% clean-room from uncopyrightable linguistic sound-correspondence rules (`MIT License`, `Copyright (c) 2026 Keith Li`).
- **Content-Addressed Corpus Pinning:** Both plain-text upstream pronunciation inputs are pinned by 40-character Git commit SHA and verified by 64-character SHA-256 digest before ingestion:
  1. `yuetyam/jyutping` (`CC0-1.0`, commit `d9bcc17fa49ae3398b68cae81e2188d568f7c614`, SHA-256 `30d6722f0c4ba651e3d9cc0ac19bb9f60d7f1b6badc8cbbdfbe5b0449a32915a`).
  2. `rime/rime-cantonese` (`CC-BY-4.0`, CanCLID, commit `259f0e48bba840c3a2e0d117539e96937f3d89bc`, SHA-256 `9b053a594c80eae76545bcdd83239884a49b1ba48b89ca0ab9e8daac79f33013`).
  3. Baseline Hong Kong hygiene constants adapted from `keithligh/KeyKeyWin` (`MIT`).
- **Byte-Exact Determinism:** `python build_newyale_cin.py --verify` rebuilds `NewYale.cin` in memory using Python 3.8+ stdlib only and asserts byte-for-byte identity (`1,566,004` bytes, SHA-256 `96490cf63fdc0b373b754fbd6c2f7742d8b5972221b3bed51484ffe2b99e2b1a`).

---

## 8. Mechanism-to-Research Traceability Matrix

| `NewYale` Mechanism | Formal Rule / Parameter | Academic & Primary-Source Backing | Code Owner & Verification Lock |
| :--- | :--- | :--- | :--- |
| Two-branch historical HK synthesis | Eitel/Dyer Ball `a*` (`0.0`) + 1888 SR/MW long `aa*` (`-0.30`, short-`[ɐ]` excluded), `-om/-op` (`-0.25/-0.30`), unspelt `[j]`/`[w]` (`-0.35`), `oeh` (`-0.25`) | Chalmers (1859/1870); Eitel (1877); Dyer Ball (1883/1888); Cowles (1914); Meyer & Wempe (1935/1947); Kataoka & Lee (2008); Kataoka (2014); Cheng (2014) | `build_newyale_cin.py` (`jyutping_to_hk_habitual_keys`); `test_historical_1888_sr_1947_meyer_wempe_and_ed_ccc_rules` |
| Yale, Sidney Lau & acoustic rimes | Yale low-register `-h` (`-0.35`); Sidney Lau `[ou] -> -o` (`0.0`); acoustic `[oŋ]/[ok]` -> `-ong/-ok` (`-0.45`); voiced single-`a` (`-0.25`); `-ueng/-uek` (`-0.30`); Kongish `-eah/-ea/-er` (`-0.35`) | Huang & Kok (1958); Sidney Lau (1977); Bauer & Benedict (1997); Zee (1999); Wetters (2021); Lau & de Sousa (2022) | `build_newyale_cin.py` (`jyutping_to_yale_keys`, `jyutping_to_sidney_lau_keys`, `_both_habitual_inits`); `test_all_hk_spelling_habits_schemes_and_lazy_sounds`, `test_colloquial_morpheme_benchmark_and_hk_variant_rankings` |
| Bounded 1-hop `懶音` expansion | `SPOKEN_INITIAL_OFFSET = -0.60` (`n↔l`, `ng↔∅`, `m↔ng`, `gw/kw↔g/k`); `SPOKEN_CODA_OFFSET = -0.85` (10-pair `-ng↔-n`, `-k↔-t`, primary non-JP only); zero 2-hop chaining | Yeung (1980); Bourgerie (1990); Bauer & Benedict (1997); Zee (1999); To, McLeod, & Cheung (2015) | `build_newyale_cin.py` (`expand_spoken_initial_bases`, `expand_spoken_coda_bases`, `CODA_MERGER_MAP`); `test_all_hk_spelling_habits_schemes_and_lazy_sounds` |
| Toneless modelessness & dynamic posterior | `%keyname a..z`, `%selkey 1234567890`, `%auto_compose true`, zero `%endkey`; Page-1 static priors + SQLite WAL `use_dynamic_frequency = true` | Raskin (2000); Tesler (2012); Logan (1988); Salthouse (1986); Shannon (1948) | `build_newyale_cin.py` (`render_cin_bytes`); `test_keykeywin_cin_format_conformance`, `test_seven_benchmark_characters_across_schemes` |
| Sibling-key equivalence closure | `EQUIVALENT_KEY_GROUPS = (("ngo", "or", "ngoh", "ngor", "oh"),)` -> identical `156`-entry sequence (`我 #1`) | Noisy-channel equivalence partitioning (Shannon, 1948) | `build_newyale_cin.py` (`_unify_equivalent_key_groups`); `test_ngo_or_ngoh_identical_candidates` |
| 4-tier zero-interleaving `j-` collision order | `(tier, -score, best_yy_rank, ord(char))` across `Tier 0 < 1 < 2 < 3`; `0` inversions across `2,488` keys & `15` colliding `j-` keys | LSHK Jyutping (1993); EduHK Comparative Chart; strict lexicographic product ordering | `build_newyale_cin.py` (`_candidate_tier`, `_is_better_rank`); `test_jyutping_demoted_last_behind_yale_and_hk_habits` |
| Bimodal corpus forensics & HK hygiene | `15,000`-rank cutoff in `[9,182, 23,556]`; `>= 5%` + `>= 20` phrases colloquial exemption; `-6.58` floor at `>= 25` phrases; `ARCHAIC_TO_STANDARD` `-1.25` cap; `0.05` `恆/恒` parity; NFC & `0` PUA | Trench (1857); Landau (2001); `HKSCS-2016`; Unicode NFC (`UAX #15`) | `build_newyale_cin.py` (`_apply_archaic_variant_guard`, `normalize_single_char`); `test_noise_floor_benzi_and_archaic_hygiene`, `test_colloquial_morpheme_benchmark_and_hk_variant_rankings` |
| Clean-room provenance & determinism | SHA-256-pinned `CC0-1.0` + `CC-BY-4.0` inputs; MIT clean-room rules; `1,566,004` bytes byte-exact verification | Reproducible computational linguistics & permissive-only license firewall | `build_newyale_cin.py` (`PINNED_SOURCES`, `--verify`); `test_license_firewall_and_no_excluded_credits_in_cin` |

---

## 9. Concluding Synthesis, Methodological Scope & Academic Citation

### 9.1 Unified Cross-Disciplinary Synthesis

Hong Kong Cantonese phonetic input has historically been trapped between two flawed extremes: rigid academic standards that force everyday speakers to memorize unfamiliar letter values (`j- = /j/`, `z/c`, `eoi/eon`) and tone digits `1–6`, or unprincipled manual patch tables carrying uncertain provenance and chaotic candidate ordering. **`NewYale` (`新耶魯`)** demonstrates that reconciling 19th-century two-branch missionary philology (Chalmers, 1859/1870; Eitel, 1877; Dyer Ball, 1883/1888; Meyer & Wempe, 1935/1947), modern pedagogical and acoustic Cantonese phonology (Huang & Kok, 1958; Sidney Lau, 1977; Bauer & Benedict, 1997; Kataoka & Lee, 2008; Wetters, 2021; Lau & de Sousa, 2022), empirically bounded single-hop `懶音` mergers (To, McLeod, & Cheung, 2015), modeless ergonomic selection (Raskin, 2000; Logan, 1988), strict four-tier lexicographic collision algebra, bimodal corpus forensics, and clean-room content-addressed compilation resolves this tension completely within a compact, deterministic `1.49 MiB` single-character `.cin` table that adapts instantaneously under `KeyKeyMac` and `KeyKeyWin`'s local SQLite WAL dynamic learning.

### 9.2 Methodological Scope Boundaries & Open Empirical Horizons

Every falsifiable standard states its boundaries explicitly. First, `NewYale.cin` is intentionally a **single-character `.cin` lexicon** engineered to supply calibrated cold-start priors for dynamic-frequency `.cin` hosts (`KeyKeyMac` and `KeyKeyWin`) and to serve as the phonological scheme layer inside continuous Smart Cantonese phrase engines; it deliberately omits cloud telemetry and neural black-box ranking in favor of 100% offline privacy and byte-exact cross-platform reproducibility. Second, Layer A intentionally limits spoken `懶音` expansion to single-hop non-chaining shifts so combinatorial density stays well below `250,000` pairs; multi-feature simultaneous departures rely on host wildcard search (`?`/`*`) or continuous phrase context. Third, while all `2,488` keys, `15` colliding `j-` boundaries, Page-1 benchmarks, and bimodal corpus thresholds are mechanically verified today, longitudinal user studies measuring keystroke-per-character (KSPC), cold-start hit rate across age cohorts in Hong Kong, and convergence speed under SQLite WAL personalization remain open empirical avenues directly enabled by this reproducible clean-room artifact.

### 9.3 Academic Citation (APA, Chinese Academic & BibTeX)

Researchers, linguists, educators, and IME implementers referencing `NewYale` (`新耶魯`), its clean-room phonological rules, or this methodology monograph may cite:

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

---

## 10. Verified Academic Bibliography, Primary Historical Works & Standards

### 10.1 Primary Historical Cantonese Dictionaries & Romanisation Systems (1859–1977)
- **Chalmers, J. [湛約翰] (1859; 3rd ed. 1870).** *An English and Cantonese Pocket-Dictionary, for the Use of Those Who Wish to Learn the Spoken Language of Canton Province*. Hong Kong: London Missionary Society Press.
- **Cowles, R. T. (1914).** *A Pocket Dictionary of Cantonese: Cantonese-English with English-Cantonese Index* (codifying the 1888 *Standard Romanization* missionary scheme). Hong Kong: Kelly & Walsh.
- **Dyer Ball, J. [波爾] (1883; 2nd ed. 1888).** *Cantonese Made Easy: A Book of Simple Sentences in the Cantonese Dialect*. Hong Kong: China Mail Office.
- **Eitel, E. J. [歐德理] (1877).** *A Chinese Dictionary in the Cantonese Dialect*. Hong Kong: Lane, Crawford & Co.
- **Huang, P. P.-f. [黃伯飛], & Kok, G. P. (1958).** *Speak Cantonese*. New Haven, CT: Institute of Far Eastern Languages, Yale University.
- **Lau, S. [劉錫祥] (1977).** *A Practical Cantonese-English Dictionary*. Hong Kong: Government Printer.
- **Meyer, B. F., & Wempe, T. F. (1935; 3rd ed. 1947).** *The Student's Cantonese-English Dictionary*. Hong Kong: St. Louis Industrial School / Maryknoll, NY: Field Afar Press.

### 10.2 Hong Kong Cantonese Phonology, Onomastics & Sociophonetics
- **Bauer, R. S., & Benedict, P. K. (1997).** *Modern Cantonese Phonology* (*Trends in Linguistics: Studies and Monographs*, Vol. 102). Berlin & New York: Mouton de Gruyter.
- **Bourgerie, D. S. (1990).** *A Quantitative Study of Sociolinguistic Variation in Cantonese* (Doctoral dissertation). The Ohio State University.
- **Cheng, S.-p. [鄭兆邦] (2014).** 〈港澳兩地的政府粵語拼音〉 [Government Cantonese Romanization in Hong Kong and Macau]. *Newsletter of Chinese Language (中國語文通訊)*, 93(1), 27–38. T. T. Ng Chinese Language Research Centre, Institute of Chinese Studies, The Chinese University of Hong Kong (CUHK).
- **Kataoka, S. [片岡新] (2014).** 〈「香港政府粵語拼音」：一個亂中有序的系統〉 [Hong Kong Government Cantonese Romanization: An Orderly System in Apparent Chaos]. *Newsletter of Chinese Language (中國語文通訊)*, 93(1), 9–25. T. T. Ng Chinese Language Research Centre, CUHK.
- **Kataoka, S. [片岡新] (2022).** Historical Missionary Cantonese Linguistic Monographs (on Eitel 1877 and Dyer Ball 1883–1907). Hong Kong: The Chinese University of Hong Kong.
- **Kataoka, S. [片岡新], & Lee, C. [李燕萍] (2008).** A system without a system: Cantonese romanization used in Hong Kong place and personal names. *Hong Kong Journal of Applied Linguistics*, 11(1), 79–98.
- **Lau, C. M. [劉擇明], & de Sousa, H. (2022).** The influence of orthographic repertoire on written Cantonese across different jurisdictions. Paper presented at the *35th Paris Meeting on East Asian Linguistics (JLAO35)*, Workshop on "East Asian Writing Systems in Contact", CRLAO, EHESS, Paris, 7–9 July 2022.
- **The Education University of Hong Kong (EduHK), Centre for Language in Education.** *Comparative Chart of Three Romanization Systems (Yale, Sidney Lau, Meyer–Wempe)*.
- **To, C. K. S., McLeod, S., & Cheung, P. S. P. (2015).** Phonetic variations and sound changes in Hong Kong Cantonese: Diachronic review, synchronic study and implications for speech sound assessment. *Clinical Linguistics & Phonetics*, 29(5), 333–353 (`doi:10.3109/02699206.2014.1003329`).
- **Wetters, R. (2021).** "Kong Girl Phonetics": Loose Cantonese romanization in the 2019 Hong Kong protest movement. *Sino-Platonic Papers*, No. 317. Department of East Asian Languages and Civilizations, University of Pennsylvania (SOAS, University of London).
- **Yeung, H. S. W. (1980).** *Some Aspects of Phonological Variations in the Cantonese Spoken in Hong Kong* (M.A. thesis). The University of Hong Kong.
- **Zee, E. (1999).** Chinese (Hong Kong Cantonese). In *Handbook of the International Phonetic Association: A Guide to the Use of the International Phonetic Alphabet* (pp. 58–60). Cambridge: Cambridge University Press.

### 10.3 Human-Computer Interaction, Information Theory & Descriptive Lexicography
- **Landau, S. I. (2001).** *Dictionaries: The Art and Craft of Lexicography* (2nd ed.). Cambridge: Cambridge University Press.
- **Logan, G. D. (1988).** Toward an instance theory of automatization. *Psychological Review*, 95(4), 492–527.
- **Raskin, J. (2000).** *The Humane Interface: New Directions for Designing Interactive Systems*. Boston, MA: Addison-Wesley.
- **Salthouse, T. A. (1986).** Perceptual, cognitive, and motoric aspects of transcription typing. *Psychological Bulletin*, 99(3), 303–319.
- **Shannon, C. E. (1948).** A mathematical theory of communication. *Bell System Technical Journal*, 27(3), 379–423.
- **Tesler, L. (2012).** A personal history of modeless text editing and cut/copy-paste. *interactions*, 19(4), 70–75.
- **Trench, R. C. (1857).** *On Some Deficiencies in Our English Dictionaries* (*Transactions of the Philological Society*). London: John W. Parker & Son.

### 10.4 Character Encoding & Cantonese Phonetic Standards
- **Linguistic Society of Hong Kong (LSHK) (1993).** *The Linguistic Society of Hong Kong Cantonese Romanization Scheme (`Jyutping` / 粵拼)*.
- **Hong Kong Special Administrative Region.** *Hong Kong Supplementary Character Set (`HKSCS-2016`)*.
- **Unicode Consortium.** *Unicode Standard Annex #15: Unicode Normalization Forms (`NFC`)* and *Unicode Standard Annex #38: Unicode Han Database (`Unihan`)*.
