<div align="center">
  <img src="docs/assets/logo.png" alt="NewYale Cantonese (新耶魯) Logo" width="108" height="108" />
  <h1>NewYale &nbsp;·&nbsp; 新耶魯</h1>
  <p>
    <strong>Type Hong Kong Cantonese the way you already spell.</strong><br />
    A clean-room, multi-habit <strong>Cantonese phonetic <code>.cin</code> table</strong> uniting six everyday Hong Kong spelling traditions plus 1-hop spoken lazy sounds (<code>懶音</code>) with zero tone numbers, crafted for the offline dynamic learning of <strong><a href="https://github.com/keithligh/KeyKeyMac">KeyKeyMac</a></strong> (macOS) and <strong><a href="https://github.com/keithligh/KeyKeyWin">KeyKeyWin</a></strong> (Windows 11).<br />
    <sub>一套遷就香港人日常拼字習慣的粵語拼音 <code>.cin</code> 碼表，兼容耶魯、香港證件及路牌英拼、劉錫祥、教院、廣東拼法與口語懶音，免打聲調數字，在 KeyKeyMac（macOS）與 KeyKeyWin（Windows 11）即打即有。</sub>
  </p>

  <table>
    <tr>
      <td align="center">
        🍎 <strong>macOS (KeyKeyMac Free Download):</strong> <a href="https://github.com/keithligh/KeyKeyMac">https://github.com/keithligh/KeyKeyMac</a><br />
        🪟 <strong>Windows (KeyKeyWin Free Download):</strong> <a href="https://github.com/keithligh/KeyKeyWin">https://github.com/keithligh/KeyKeyWin</a>
      </td>
    </tr>
  </table>

  <p>
    <sub>NewYale (<code>新耶魯</code>) created by <strong>Keith Li</strong> (<strong>King Wah (Keith) Li · 李勁華</strong>), follow me on <a href="https://www.linkedin.com/in/keithlihk/">LinkedIn</a> or <a href="https://keithli.com">keithli.com</a> &nbsp;·&nbsp; Sister projects: <a href="https://github.com/keithligh/KeyKeyMac"><strong>KeyKeyMac</strong></a> (macOS) / <a href="https://github.com/keithligh/KeyKeyWin"><strong>KeyKeyWin</strong></a> (Windows) / <a href="https://github.com/keithligh/KeyPinyin"><strong>KeyPinyin</strong></a> (啟拼)</sub>
  </p>

  <p>
    <a href="README.md"><strong>繁體中文</strong></a> &nbsp;|&nbsp; <strong>English</strong>
  </p>

  <p>
    <a href="https://github.com/keithligh/NewYale"><img src="docs/assets/badge-star-en.svg" alt="GitHub: Star This Project" height="24" /></a>
    <a href="https://github.com/keithligh/KeyKeyWin"><img src="docs/assets/badge-sister-en.svg" alt="For KeyKeyWin: Native .cin" height="24" /></a>
    <a href="#six-hong-kong-spelling-habits"><img src="docs/assets/badge-habits-en.svg" alt="Spelling: 6 HK Habits + 懶音" height="24" /></a>
    <a href="#type-the-way-you-already-spell"><img src="docs/assets/badge-coverage-en.svg" alt="Lexicon: 27,050 Chars · HKSCS" height="24" /></a>
    <a href="#historical-lineage-and-license-firewall"><img src="docs/assets/badge-cleanroom-en.svg" alt="Heritage: 1888–1947 Clean-Room" height="24" /></a>
    <a href="LICENSE"><img src="docs/assets/badge-license.svg" alt="License: MIT · CC-BY-4.0" height="24" /></a>
    <a href="README.md"><img src="docs/assets/badge-lang-zh.svg" alt="語言: 繁體中文" height="24" /></a>
  </p>

  <p>
    <a href="#our-story">Our Story</a> &nbsp;·&nbsp;
    <a href="#type-the-way-you-already-spell"><strong>Type Your Way</strong></a> &nbsp;·&nbsp;
    <a href="#get-started-on-macos-and-windows">Get Started</a> &nbsp;·&nbsp;
    <a href="#six-hong-kong-spelling-habits">Six Habits</a> &nbsp;·&nbsp;
    <a href="#under-the-hood-clean-room-synthesis">Architecture</a> &nbsp;·&nbsp;
    <a href="#research-methodology-and-normative-specification">Research &amp; Spec</a> &nbsp;·&nbsp;
    <a href="#historical-lineage-and-license-firewall">Heritage &amp; Firewall</a> &nbsp;·&nbsp;
    <a href="#how-to-cite">Cite</a> &nbsp;·&nbsp;
    <a href="#support-newyale">Support</a> &nbsp;·&nbsp;
    <a href="#author">Author</a>
  </p>

  <br />
  <img src="docs/assets/hero-showcase.png" alt="NewYale Multi-Habit Cantonese Input: gwaan, kwan, and guan converging effortlessly onto 關" width="100%" />
</div>

<br />

## Our Story

**Hong Kong Cantonese has never belonged to a single romanisation classroom.** One speaker instinctively types <kbd>gwaan</kbd> (Yale), another types <kbd>kwan</kbd> from Hong Kong ID cards, passports, and street plaques, another writes <kbd>guan</kbd>, and almost everyone glides seamlessly between habits mid-sentence, without ever wanting to memorize tone numbers `1–6`.

**What is Yale Cantonese input?** Developed in the 1950s at Yale University by Parker Po-fei Huang (`黃伯飛`) and Gerard P. Kok (*Speak Cantonese*, 1958) and taught for decades at CUHK's Yale-China Chinese Language Centre, **Cantonese Yale (`耶魯粵語拼音`)** spells Cantonese with intuitive English-friendly consonants (`b/p`, `d/t`, `g/k`, `gw/kw`, `j/ch`, and `y-` for `/j/`) instead of unfamiliar academic symbols. Stripped of textbook tone marks for computer keyboards, toneless **Yale input** became a classic phonetic way to type Cantonese on desktop and `.cin` systems, and **`NewYale` (`新耶魯`)** carries that intuitive Yale backbone forward while welcoming every other spelling habit Hong Kongers naturally type.

**`NewYale` (`新耶魯`) exists to honour 「我手寫我口」 (*writing naturally as Hong Kong speaks*) by adapting the table to people, never the reverse:**

- **Accommodate, never simplify:** Rather than enforcing one orthodox standard or patching fragile word lists by hand, `NewYale` synthesizes Hong Kong's living spelling traditions systematically through clean-room phonological rules while keeping the complete table compact (`2,488` keys · `27,050` characters · `179,651` pairs).
- **Designed to grow smarter in KeyKeyMac & KeyKeyWin:** Overlapping Hong Kong spelling habits naturally share plain `a–z` keys. Paired with its sister IME engines **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)** (macOS) and **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** (Windows 11) (`use_dynamic_frequency = true`, backed by offline local SQLite WAL), every typist finds their character immediately and watches their own choices rise effortlessly to `#1`.
- **Everyday Hong Kong habits first; LSHK Jyutping accommodated last:** Because far fewer Hong Kong speakers practically type academic Jyutping (`粵拼`) day to day, and because its `j- = /j/` convention (<kbd>jau</kbd> 有, <kbd>jan</kbd> 人, <kbd>ji</kbd> 依) collides directly with everyday Yale and English-style `j-` (<kbd>jau</kbd> 就/走, <kbd>jan</kbd> 真, <kbd>ji</kbd> 知/志), `NewYale` places LSHK Jyutping and EduHK's academic `j-` keys in a dedicated **lowest-priority tier**. Uncontested pure-Jyutping keys (<kbd>zi</kbd>, <kbd>zeon</kbd>, <kbd>heoi</kbd>, <kbd>keoi</kbd>, <kbd>ceot</kbd>) keep their natural Page-1 order, while colliding `j-` keys always protect Page 1 for Yale and everyday Hong Kong habits.

<p align="center">
  <a href="https://github.com/keithligh/NewYale"><img src="docs/assets/star-banner-en.svg" alt="Star NewYale on GitHub to help more Hong Kong and overseas Cantonese speakers discover it" width="100%" /></a>
</p>

---

## Type the Way You Already Spell

Every everyday spelling below lands directly on **Page 1 (`#1–#10`)** in `NewYale.cin` with plain `a–z` keys and zero tone numbers, even before KeyKeyMac / KeyKeyWin's dynamic frequency learning begins:

| Target | Everyday Hong Kong Keys That All Find It (Initial Rank) | Traditions United |
| :---: | :--- | :--- |
| **關** | <kbd>gwaan</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>kwan</kbd> <sub>#2</sub> &nbsp;·&nbsp; <kbd>gwan</kbd> <sub>#2</sub> &nbsp;·&nbsp; <kbd>kwaan</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>guan</kbd> <sub>#1</sub> | Yale · Eitel / HKID · Single-`a` · 1888 SR / Meyer–Wempe · Guangdong |
| **好 / 高 / 都 / 大 / 想** | <kbd>ho</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>go</kbd> <sub>#6</sub> &nbsp;·&nbsp; <kbd>do</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>dai</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>shueng</kbd> <sub>#1</sub> | Sidney Lau / HK single `-o` (`[ou]`), single-`a` (`[aː]`), habitual `-ueng` |
| **我** | <kbd>ngo</kbd> · <kbd>or</kbd> · <kbd>ngoh</kbd> · <kbd>ngor</kbd> · <kbd>oh</kbd> <sub>#1 · exact same `156` ordered entries</sub> | Interchangeable sibling key equivalence |
| **俊** | <kbd>jeun</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>chun</kbd> <sub>#2</sub> &nbsp;·&nbsp; <kbd>jun</kbd> <sub>#2</sub> &nbsp;·&nbsp; <kbd>dzoen</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>zeon</kbd> <sub>#1</sub> | Yale · HKID · Sidney Lau · EduHK · Pure Jyutping |
| **磡 / 姚 / 新 / 蔡** | <kbd>hom</kbd> <sub>#9</sub> &nbsp;·&nbsp; <kbd>iu</kbd> <sub>#6</sub> &nbsp;·&nbsp; <kbd>sun</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>choy</kbd> <sub>#10</sub> | 1888 SR / Meyer–Wempe `-om`, unspelt `i-`, HK `[ɐ]`, surname `-oy` |
| **你 / 識 / 生** | <kbd>lei</kbd>/<kbd>li</kbd>/<kbd>lee</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>sit</kbd> <sub>#2</sub> &nbsp;·&nbsp; <kbd>saan</kbd> <sub>#4</sub> | 1-hop spoken `懶音` (`n ↔ l`, `-k ↔ -t`, `-ng ↔ -n`) |

### Seven-Character Cross-Method Benchmark (Initial Ranks Before Dynamic Learning)

All 7 classic Hong Kong ID-style benchmark characters land on **Page 1 (`#1–#10`)** across Traditional HK, Cantonese Yale, Sidney Lau, Guangdong, and uncontested Jyutping keys, while keeping Yale's aspirated counterparts right alongside them (`昆`/`坤` on <kbd>kwan</kbd>, `拍`/`魄` on <kbd>pak</kbd>, `癡`/`次`/`慈` on <kbd>chi</kbd>, `卡` on <kbd>ka</kbd>, `貧`/`噴` on <kbd>pan</kbd>, `揭`/`潔` on <kbd>kit</kbd>, `春` on <kbd>chun</kbd>):

| Character | Traditional HK | Yale | Sidney Lau | Jyutping (Lowest Priority) |
| :---: | :--- | :--- | :--- | :--- |
| **關** | <kbd>kwan</kbd> <sub>#2 / 211</sub> | <kbd>gwaan</kbd> <sub>#1 / 27</sub> | <kbd>gwaan</kbd> <sub>#1 / 27</sub> | <kbd>gwaan</kbd> <sub>#1 / 27</sub> |
| **柏** | <kbd>pak</kbd> <sub>#10 / 172</sub> | <kbd>paak</kbd> <sub>#5 / 62</sub> | <kbd>paak</kbd> <sub>#5 / 62</sub> | <kbd>paak</kbd> <sub>#5 / 62</sub> |
| **志** | <kbd>chi</kbd> <sub>#7 / 627</sub> | <kbd>ji</kbd> <sub>#5 / 740</sub> | <kbd>ji</kbd> <sub>#5 / 740</sub> | <kbd>zi</kbd> <sub>#5 / 383</sub> |
| **家** | <kbd>ka</kbd> <sub>#1 / 106</sub> | <kbd>ga</kbd> <sub>#1 / 88</sub> | <kbd>ga</kbd> <sub>#1 / 88</sub> | <kbd>gaa</kbd> <sub>#1 / 88</sub> |
| **賓** | <kbd>pan</kbd> <sub>#10 / 257</sub> | <kbd>ban</kbd> <sub>#8 / 150</sub> | <kbd>ban</kbd> <sub>#8 / 150</sub> | <kbd>ban</kbd> <sub>#8 / 150</sub> |
| **傑** | <kbd>kit</kbd> <sub>#3 / 148</sub> | <kbd>git</kbd> <sub>#2 / 94</sub> | <kbd>git</kbd> <sub>#2 / 94</sub> | <kbd>git</kbd> <sub>#2 / 94</sub> |
| **俊** | <kbd>chun</kbd> <sub>#2 / 323</sub> | <kbd>jeun</kbd> <sub>#1 / 131</sub> | <kbd>jun</kbd> <sub>#2 / 207</sub> | <kbd>zeon</kbd> <sub>#1 / 131</sub> |

- **Additional Verified Benchmarks:** `關` also ranks `#1 / 109` under <kbd>guan</kbd> (Guangdong), `#1 / 29` under <kbd>kwaan</kbd> (1888 SR / Meyer–Wempe), and `#2 / 130` under <kbd>gwan</kbd> (everyday voiced single-`a` habit).
- **Exact Interchangeable Sibling Keys:** <kbd>ngo</kbd>, <kbd>or</kbd>, <kbd>ngoh</kbd>, <kbd>ngor</kbd>, and <kbd>oh</kbd> return the exact same `156` candidates in the exact same order (`我哦餓阿鵝屙娥柯臥蛾傲俄熬獒嗷...`).
- **Authentic Hong Kong Characters & Ligatures:** Common HKSCS Plane-2 glyphs (`𨋢` <kbd>lip</kbd>, `邨` <kbd>tsuen</kbd>/<kbd>chyun</kbd>/<kbd>cyun</kbd>, `埗` <kbd>po</kbd>/<kbd>bou</kbd>) and single-character multi-syllable ligatures (`呎` <kbd>yingchek</kbd>/<kbd>chek</kbd>, `嗧` <kbd>galeun</kbd>/<kbd>kalun</kbd>) work natively with zero Private Use Area "tofu" boxes.

---

## Get Started on macOS and Windows

🍎 **macOS (KeyKeyMac Free Download):**
https://github.com/keithligh/KeyKeyMac

🪟 **Windows (KeyKeyWin Free Download):**
https://github.com/keithligh/KeyKeyWin

### Option 1: Built Into KeyKeyMac (macOS) and KeyKeyWin (Windows 11) Out of the Box
- **🍎 macOS ([KeyKeyMac](https://github.com/keithligh/KeyKeyMac), macOS 13+ Apple Silicon & Intel Universal):** Install KeyKeyMac and press <kbd>Control</kbd> + <kbd>Space</kbd> (or the Globe key `🌐`) to select **KeyKey**. Continuous **Smart Cantonese** uses **NewYale** as its default scheme, and the **`新耶魯`** single-character table is also bundled and switchable from the Floating Bar or input menu.
- **🪟 Windows 11 ([KeyKeyWin](https://github.com/keithligh/KeyKeyWin), `x64` & `WOW64 x86`):** Install KeyKeyWin and press <kbd>Win</kbd> + <kbd>Space</kbd> to select **KeyKey**. Continuous **Smart Cantonese** likewise defaults to **NewYale**, and you can switch to the bundled **`新耶魯`** single-character table anytime via <kbd>Ctrl</kbd> + <kbd>\</kbd> or the Floating Bar.

### Option 2: Import or Update Directly From This Repository
1. **🍎 macOS (KeyKeyMac):** Open **KeyKey Preferences (`KeyKeyPreferences.app`) → Generic** and import `NewYale.cin` in one click (or open `NewYale.cin` directly with `KeyKeyPreferences.app`; preferences and personal user data live in `~/Library/Application Support/KeyKey`).
2. **🪟 Windows 11 (KeyKeyWin):** Double-click `NewYale.cin` in Windows Explorer, or open **KeyKeyWin Preferences → Generic `.cin` tables** and import `NewYale.cin`. KeyKeyWin seeds `ComposeWhileTyping = true`, preserves NTFS AppContainer (`ALL APPLICATION PACKAGES`) Read+Execute permissions, and reloads live (for manual placement, **copy** rather than move `NewYale.cin` into `%APPDATA%\KeyKey\DataTables\Generic\NewYale.cin`).
3. Choose **`新耶魯`** (`NewYale`) from your KeyKey input menu and start typing naturally (both platforms share identical `.plist` preferences and offline SQLite WAL user-dictionary formats).

### Everyday Typing Keys

| Key | Behavior in `NewYale.cin` |
| :--- | :--- |
| <kbd>a</kbd>–<kbd>z</kbd> | Type any Cantonese syllable naturally without tone numbers (`%auto_compose true` refreshes candidates live on every keystroke) |
| <kbd>1</kbd>–<kbd>9</kbd>, <kbd>0</kbd> | Select a candidate immediately while composing; outputs normal digits when idle (zero numeric `%keyname` or `%endkey` conflict) |
| <kbd>Space</kbd> | Commit the leading/highlighted candidate or advance to the next page (configurable in KeyKey Preferences) |
| <kbd>?</kbd> / <kbd>*</kbd> | KeyKey wildcards available mid-composition whenever you are unsure of a letter |
| <kbd>Ctrl</kbd> + <kbd>\</kbd> | Cycle between `新耶魯` and your other enabled KeyKey input methods |

### Why KeyKeyMac & KeyKeyWin (and Not Static OS Table Loaders)?
Because `NewYale.cin` intentionally unites overlapping Hong Kong spelling conventions into shared plain `a–z` keys (<kbd>kwan</kbd>, <kbd>pak</kbd>, <kbd>chi</kbd>, <kbd>chun</kbd>), static OS table loaders (such as macOS built-in `.cin` import or Windows Table Text Service) freeze candidate order forever. **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)** (macOS) and **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** (Windows 11) share the same pure-Rust engine and track your selections locally in an offline SQLite WAL database (`use_dynamic_frequency = true`) so the exact characters you type automatically rise to `#1` while natively honoring `%auto_compose true`, `%selkey 1234567890`, and pure `a–z` composition.

---

## Six Hong Kong Spelling Habits

| Priority | Habit / Layer | What It Covers | Everyday Examples |
| :---: | :--- | :--- | :--- |
| **1** | **Cantonese Yale (`耶魯拼音`)** | Toneless standard Yale, explicit open-`aa` aliases (<kbd>gaa</kbd>, <kbd>baa</kbd>, <kbd>maa</kbd>, <kbd>saa</kbd>, <kbd>waa</kbd>), and low-register `-h` forms for tones `4–6` | <kbd>gwaan</kbd> 關 · <kbd>paak</kbd> 柏 · <kbd>ji</kbd> 志 · <kbd>ga</kbd>/<kbd>gaa</kbd> 家 · <kbd>ban</kbd> 賓 · <kbd>git</kbd>/<kbd>giht</kbd> 傑 · <kbd>jeun</kbd> 俊 · <kbd>ngoh</kbd> 我 · <kbd>haih</kbd> 係 · <kbd>yuhn</kbd> 元 · <kbd>yuht</kbd> 月 · <kbd>mh</kbd> 唔 · <kbd>ngh</kbd> 吳 |
| **2** | **Sidney Lau (`劉錫祥拼音`)** | Broadcast-style `-oh` (`[ɔː]`) and single `-o` (`[ou]`), `-euh`/`-eu`, `-oo`/`-ooi`/`-oon`/`-oot` (plus unspelt `oo`/`ooi`/`oon`/`oot`), `-ui`/`-un`/`-ut`, `-ue`/`-uen`/`-uet`, and habitual `-u` | <kbd>ho</kbd> 好 · <kbd>go</kbd> 高/告 · <kbd>do</kbd> 都/到 · <kbd>bo</kbd> 部/報 · <kbd>jo</kbd> 做/早 · <kbd>boh</kbd> 波 · <kbd>doh</kbd> 多 · <kbd>goh</kbd> 哥/個 · <kbd>gwoh</kbd> 過 · <kbd>loh</kbd> 羅 · <kbd>heuh</kbd> 靴 · <kbd>goo</kbd> 古 · <kbd>booi</kbd> 杯 · <kbd>gooi</kbd> 攰 · <kbd>boon</kbd> 本 · <kbd>goon</kbd> 觀 · <kbd>ooi</kbd> 會 · <kbd>oon</kbd> 碗 · <kbd>oot</kbd> 活 · <kbd>dui</kbd> 對 · <kbd>jui</kbd> 最 · <kbd>jun</kbd> 俊 · <kbd>chut</kbd> 出 · <kbd>jue</kbd>/<kbd>ju</kbd> 豬/主/住 · <kbd>juen</kbd> 轉 · <kbd>juet</kbd> 絕 · <kbd>yuen</kbd> 完/元 · <kbd>yuet</kbd> 月 |
| **3** | **Traditional HK Personal/Place-Name & English-Style Habits (Clean-Room)** | Unites stripped Eitel/Dyer-Ball (`a` for `aa/a`, `p/t/k/kw/ch/ts/s/sh`, `kwun` 觀) with 1888 Standard Romanization & 1935/1947 Meyer–Wempe (long `aa*`, `oeh`, velar/glottal `-om`/`-op`, unspelt `[j]` `i/iu/im/in/ip/it/ue/uen/uet/un` & `[w]` `oo/ooi/oon/oot`), plus everyday HK voiced single-`a` (`gwan`, `dai`, `dan`, `ban`, `bak`, `bau`), `-ueng`/`-uek` metathesis, acoustic `[oŋ]/[ok]` (`-ong`/`-ok`), street-sign `-uck`/`-ock`, and English/Kongish rimes (`-un/-ut/-en/-eng`, `-oy`, `-um`, `-up`, `-ow`, `-oo`, `-or`, `-aw`, `-ay`, `-ew`/`-iew`, `-ick`, `-eah`/`-ea`, `-ur`/`-er`, `-eong`/`-oeng`, `-ee`) | <kbd>kwan</kbd>/<kbd>kwaan</kbd>/<kbd>gwan</kbd> 關 · <kbd>pak</kbd>/<kbd>paak</kbd>/<kbd>bak</kbd> 柏/百/白 · <kbd>dai</kbd>/<kbd>taai</kbd> 大 · <kbd>gai</kbd>/<kbd>kaai</kbd> 街 · <kbd>dan</kbd> 但/蛋 · <kbd>ban</kbd> 班/辦 · <kbd>bat</kbd> 八 · <kbd>bau</kbd> 包 · <kbd>shueng</kbd> 想 · <kbd>chueng</kbd>/<kbd>jueng</kbd> 張 · <kbd>lueng</kbd> 兩 · <kbd>yueng</kbd> 樣/楊 · <kbd>hueng</kbd> 香 · <kbd>dong</kbd> 東 · <kbd>gong</kbd> 工 · <kbd>long</kbd> 龍 · <kbd>hong</kbd> 紅 · <kbd>jong</kbd> 中 · <kbd>yong</kbd> 用 · <kbd>fok</kbd> 服/福 · <kbd>lok</kbd> 六 · <kbd>dok</kbd> 讀 · <kbd>ok</kbd> 屋 · <kbd>tuck</kbd> 德 · <kbd>lock</kbd> 樂 · <kbd>jer</kbd> 啫 · <kbd>chea</kbd>/<kbd>cheah</kbd> 謝 · <kbd>shaan</kbd> 山 · <kbd>chi</kbd> 志 · <kbd>ka</kbd> 家 · <kbd>pan</kbd>/<kbd>pun</kbd> 賓 · <kbd>kit</kbd> 傑 · <kbd>chun</kbd> 俊/陳/真 · <kbd>kwun</kbd> 觀/君 · <kbd>hom</kbd> 磡/含 · <kbd>hop</kbd> 合 · <kbd>kom</kbd> 甘/柑 · <kbd>iu</kbd> 姚 · <kbd>ip</kbd> 葉 · <kbd>un</kbd> 元/袁 · <kbd>hoeh</kbd> 靴 · <kbd>sun</kbd> 新 · <kbd>kut</kbd> 吉 · <kbd>heng</kbd> 恆/杏 · <kbd>yick</kbd> 益/易 · <kbd>tsz</kbd>/<kbd>tze</kbd> 慈/子 · <kbd>sze</kbd>/<kbd>sz</kbd> 施/司 · <kbd>choy</kbd>/<kbd>tsoy</kbd> 蔡 · <kbd>yum</kbd> 任/飲 · <kbd>lum</kbd> 林 · <kbd>shum</kbd> 岑 · <kbd>yow</kbd> 丘/邱 · <kbd>soo</kbd> 蘇 · <kbd>or</kbd> 柯/我 · <kbd>law</kbd> 羅 · <kbd>may</kbd> 美 · <kbd>yew</kbd> 姚 · <kbd>leong</kbd> 梁 · <kbd>young</kbd> 楊 · <kbd>yee</kbd> 怡/意 · <kbd>dee</kbd>/<kbd>d</kbd> 啲 |
| **4** | **EduHK / ILE (`教院拼音`, non-`j*`)** | `dz-`/`ts-` initials, `-oey`/`-oen`/`-oet`, and `-y`/`-yn`/`-yt` (academic `j- = /j/` keys move to Priority 6) | <kbd>dzoeng</kbd> 張 · <kbd>tsoeng</kbd> 長 · <kbd>hoey</kbd> 去 · <kbd>soey</kbd> 水 · <kbd>dzoen</kbd> 俊 · <kbd>tsoet</kbd> 出 · <kbd>sy</kbd> 書 · <kbd>syn</kbd> 孫 · <kbd>syt</kbd> 雪 · <kbd>y</kbd> 魚 · <kbd>yn</kbd> 元 · <kbd>yt</kbd> 月 |
| **5** | **Guangdong / Pinyin-Influenced Cantonese** | Labiovelar `gw/kw → gu/ku` with `aa → a` and `-ong → -ong/-ang`, palatal `c/s → q/x` before `i*`/`yu*`, and `-aau/-au → -ao` | <kbd>guan</kbd> 關 · <kbd>guang</kbd> 廣 · <kbd>gua</kbd> 瓜 · <kbd>kuai</kbd> 葵 · <kbd>qi</kbd> 次 · <kbd>qing</kbd> 青 · <kbd>xi</kbd> 思 · <kbd>xu</kbd> 書 · <kbd>bao</kbd> 包 · <kbd>mao</kbd> 貓 · <kbd>gao</kbd> 搞 · <kbd>chao</kbd> 炒 · <kbd>zao</kbd> 走 |
| **Layer A** | **1-Hop Spoken `懶音` Mergers** | Single-hop initial mergers (`n ↔ l`, `ng ↔ ∅` on `a/o/e`, `m ↔ ng`, `gw/kw ↔ g/k` before `o`) and coda mergers (`-ng ↔ -n`, `-k ↔ -t`) without multi-hop chaining | <kbd>lei</kbd>/<kbd>li</kbd>/<kbd>lee</kbd> 你 · <kbd>laam</kbd>/<kbd>lam</kbd> 男/南 · <kbd>lui</kbd> 女 · <kbd>o</kbd>/<kbd>or</kbd> 我 · <kbd>au</kbd>/<kbd>ow</kbd> 牛 · <kbd>up</kbd> 噏 · <kbd>ngoi</kbd> 愛 · <kbd>ngon</kbd> 安 · <kbd>ng</kbd> 唔 · <kbd>gok</kbd>/<kbd>kok</kbd> 國 · <kbd>gong</kbd> 廣 · <kbd>go</kbd>/<kbd>gor</kbd>/<kbd>kor</kbd> 過 · <kbd>han</kbd> 恒 · <kbd>saan</kbd> 生 · <kbd>min</kbd> 明 · <kbd>sin</kbd> 成 · <kbd>sit</kbd> 識 · <kbd>dat</kbd> 得 |
| **6 (Last)** | **LSHK Jyutping (`粵拼`) & Academic `j-`** | Exact toneless Jyutping bases and EduHK academic `j*` spellings in a dedicated lowest-priority tier (`tier 1` BMP / `tier 3` rare) | Uncontested: <kbd>zi</kbd> 志 · <kbd>zeon</kbd> 俊 · <kbd>heoi</kbd> 去 · <kbd>keoi</kbd> 佢 · <kbd>ceot</kbd> 出 · <kbd>zoeng</kbd> 張 · <kbd>coeng</kbd> 長 · Colliding `j-` (after Yale/HK): <kbd>jau</kbd> 有 · <kbd>jan</kbd> 人 · <kbd>jat</kbd> 一 · <kbd>jyu</kbd> 魚 · <kbd>jyun</kbd> 完/元 · <kbd>jyut</kbd> 月 · <kbd>jy</kbd>/<kbd>jyue</kbd> 魚 |

---

## Under the Hood: Clean-Room Synthesis

<p align="center">
  <img src="docs/assets/architecture-overview-en.svg" alt="NewYale Clean-Room Phonological Synthesis and 4-Tier Zero-Interleaving Architecture" width="100%" />
</p>

Instead of maintaining ad-hoc word patches or exploding every phonetic rule together, `build_newyale_cin.py` runs a clean, deterministic pipeline staying comfortably inside KeyKeyMac and KeyKeyWin's `250,000`-pair budget (`179,651` pairs):

- **Bounded Layer A × Layer B Synthesis:** Spoken `懶音` mergers expand strictly one hop (initials across all Layer B renderers; codas `-ng ↔ -n` and `-k ↔ -t` across primary non-Jyutping keys only), while multi-syllable single-character ligatures (`呎`, `吋`, `嗧`, `瓩`) take pure-scheme Cartesian products without cross-mixing schemes.
- **Explicit 4-Tier Zero-Interleaving Sort:** Every `(key, char)` pair sorts by `(tier, score)` so everyday Hong Kong and Yale BMP/HKSCS entries (`Tier 0`) always precede demoted LSHK Jyutping (`Tier 1`) across all **15 colliding `j-` keys**, and rare CJK extension planes (`Tier 2` / `Tier 3`) never intrude ahead of BMP/HKSCS characters.
- **Hong Kong Corpus & Glyph Hygiene:** Empirical frequency gating removes `0%` phantom readings, protects active Hong Kong colloquial pronunciations (`撐`, `聲`, `請`, `驚`, `命`) and bound morphemes (`麼`), promotes Hong Kong standard glyphs (`床`, `群`, `撐`, co-standard `恆`/`恒`), and strips every Private Use Area glyph.

<details>
<summary><strong>4-Tier Ranking Guarantees, Colliding <code>j-</code> Keys &amp; Frequency Hygiene Details</strong></summary>

<br />

| Tier | Scope | Guarantee |
| :---: | :--- | :--- |
| **`0`** | Non-Jyutping BMP & common HKSCS (`Yale`, `Sidney Lau`, `Traditional HK`, `EduHK non-j*`, `Guangdong`, Layer A `懶音`) | Always owns Page 1 and every BMP position ahead of Jyutping on shared keys |
| **`1`** | LSHK Jyutping, EduHK academic `j- = /j/`, and Jyutping-only ligatures on BMP & common HKSCS | Strictly follows all `tier 0` BMP entries with zero interleaving; preserves natural Page-1 order on uncontested pure-Jyutping keys (`zi`, `zeon`, `heoi`, `keoi`, `ceot`, `caang`, `ceng`, `cong`) |
| **`2`** | Non-Jyutping non-HKSCS rare-plane (CJK Ext A / Plane-2+ beyond `COMMON_HK_HKSCS_CHARS`) | Strictly follows all BMP/HKSCS entries across all `2,488` keys (`0` BMP-after-rare inversions) |
| **`3`** | Jyutping / academic-`j` non-HKSCS rare-plane | Strictly follows `tier 2` rare-plane entries with zero interleaving |

- **All 15 Colliding `j-` Keys (`ji`, `jau`, `jan`, `jat`, `jiu`, `je`, `jyu`, `jyun`, `jyut`, `joeng`, `joek`, `jing`, `jin`, `jung`, `juk`):** Yale and everyday Hong Kong BMP entries strictly precede every Jyutping BMP entry. Across all `14` colliding keys with fewer than `256` `tier 0` BMP entries, demoted Jyutping BMP words stay inside KeyKeyMac / KeyKeyWin's `256`-candidate `Space` window; on `ji`, all `274` legitimate non-Jyutping `zi` BMP words precede `依` (`#275`), while `依` remains `#1` on both `yi` and `yee`.
- **Layer A Bounded Offsets:** Bidirectional initial mergers (`-0.60` base offset: `m ↔ ng` excluding `hm`/`hng`, `n- ↔ l-`, `ng- ↔ ∅-` before `a/o/e`, `gw/kw ↔ g/k` before `o`) and bidirectional coda mergers (`-0.85` offset: `-ng ↔ -n`, `-k ↔ -t` on primary `0.0`-offset non-Jyutping keys).
- **Exact Key-Equivalence Unification (`EQUIVALENT_KEY_GROUPS`):** Takes the best `(tier, score)` candidate union across `ngo`, `or`, `ngoh`, `ngor`, and `oh` and writes the exact same `156`-entry ordered list to every sibling.
- **Hong Kong Frequency Hygiene:** Rejects `0%`-weighted Rime bound/phantom readings unless empirically attested in YuetYam's ranked head (`SingleRank < 15,000`) or the essential baseline; exempts active Hong Kong colloquial readings (`SingleRank < 15,000`, `>= 20` YuetYam multi-character phrases, CanCLID `>= 5%` tier) from minor-reading penalties while capping 0-YuetYam Rime-only BMP entries at `-7.40`; applies a `-6.58` constituent-morpheme floor at `>= 25` phrases (`麼` stays `#5` on `moh` ahead of `仫`/`耱`); promotes Hong Kong standard glyphs (`床 > 牀`, `群 > 羣`, `撐 > 撑`, `0.05` parity for `恆`/`恒`) and normalizes single-scalar YuetYam benzi forms (`為`/`偽`/`眾`/`呃`/`掂`).

</details>

<details>
<summary><strong>Exact <code>NewYale.cin</code> Artifact Specification &amp; SHA-256 Digest</strong></summary>

<br />

| Artifact Specification | Value |
| :--- | :--- |
| **Localized Names** | `NewYale` (`en`) · `新耶魯` (`zh-HK` / `zh-TW`) · `新耶鲁` (`zh-CN`) |
| **Target Engines** | **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)** (macOS) & **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** (Windows 11) (bundled natively as `新耶魯` on both platforms, or importable under Generic `.cin` tables) |
| **Encoding & Directives** | UTF-8 (no BOM), LF (`\n`), `%selkey 1234567890`, `%auto_compose true`, `%max_keystroke 12`, `%keyname` strictly `a..z` (zero digit conflicts or `%endkey`) |
| **Lexicon & Key Scope** | `2,488` distinct keys · `27,050` unique single characters (including common HKSCS Plane-2 glyphs & multi-syllable ligatures) · `179,651` `(key, char)` pairs · max key length `9` |
| **File Size & SHA-256** | `1,566,004` bytes (`~1.49 MiB`) · `96490cf63fdc0b373b754fbd6c2f7742d8b5972221b3bed51484ffe2b99e2b1a` |
| **Licensing** | Generator, clean-room converters & tests: **MIT** · Generated `NewYale.cin`: **MIT** compilation / **CC-BY-4.0** Adapted Material |

</details>

---

## Research Methodology and Normative Specification

**`NewYale` (`新耶魯`)** is not an ad-hoc table of manual overrides. Every phonological branch, vowel correspondence, single-hop `懶音` bound, tier boundary, bimodal corpus filter, and Hong Kong orthography rule is derived from **1859–1977 historical Cantonese philology** (Chalmers, 1859/1870; Eitel, 1877; Dyer Ball, 1883/1888; Meyer & Wempe, 1935/1947; Huang & Kok, 1958; Sidney Lau, 1977; Kataoka & Lee, 2008; Kataoka, 2014; Cheng, 2014), **synchronic Hong Kong Cantonese acoustic & sociophonetic scholarship** (Bauer & Benedict, 1997; Zee, 1999; To, C. K. S., McLeod, & Cheung, 2015; Wetters, 2021; Lau & de Sousa, 2022), **cognitive-motor HCI & noisy-channel personalization** (Shannon, 1948; Salthouse, 1986; Logan, 1988; Raskin, 2000; Tesler, 2012), **four-tier zero-interleaving `j-` collision algebra**, **bimodal corpus forensics**, and **descriptive lexicography** (Trench, 1857; Landau, 2001):

| Academic & Technical Document | Scope & Authority |
| :--- | :--- |
| **[`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)** | Formal research methodology monograph: 6 disciplinary domains, algebraic invariants, empirical audit of all 15 colliding `j-` keys, bimodal corpus gap proof, mechanism traceability matrix, and complete bibliography |
| **[`docs/SPECIFICATION.md`](docs/SPECIFICATION.md)** | Normative technical specification: closed internal pivot (`19` overt initials + zero, `64` finals), Layer A × Layer B synthesis contract, 4-tier sort tuple, hygiene constants, and `.cin` verification contract |
| **[`docs/COMPLETE_REFERENCE.md`](docs/COMPLETE_REFERENCE.md)** | Consolidated single-file monograph uniting overview, formal methodology, normative specification, concluding synthesis, citations, and bibliography |
| **[`docs/PORTING_GUIDE.md`](docs/PORTING_GUIDE.md)** | Engine integration & porting guide for `KeyKeyMac`, `KeyKeyWin`, OpenVanilla, LIME HD, Fcitx5, IBus, gcin/hime, and custom continuous lattice engines |
| **[`CITATION.cff`](CITATION.cff)** | Standard Citation File Format 1.2.0 metadata powering GitHub's native "Cite this repository" APA and BibTeX sidebar widget |

---

## Historical Lineage and License Firewall

Reconciling Hong Kong's two historical missionary romanisation branches (the **Continental-vowel diacritic-stripped branch** of *Eitel* 1877 and *Dyer Ball* 1883/1888, where stripping acute accents merged `á`/`a → a`, `ó`/`o → o`, `ú`/`u → u`; and the **English-digraph branch** of *1888 Standard Romanization* / *Chalmers* 1859–1870 and *Meyer–Wempe* 1935/1947, which preserved `aa` vs. `a`, `oh`/`o`, `oo/ooi/oon/oot`, `oeh`, velar/glottal `-om`/`-op`, and unspelt `j-`/`w-`), together with mid-20th-century Hong Kong personal/place-name correspondences (`-un/-ut`, `-en`, `-eng`, `-ick`, `-eah`) and the 4-tier candidate ranking architecture, is **original historical-phonological research and clean-room synthesis by King Wah (Keith) Li · 李勁華 (`Copyright (c) 2026 Keith Li`)**.

Every romanisation converter in `build_newyale_cin.py` is written **100% clean-room** from uncopyrightable linguistic sound-to-letter rules applied exclusively to the two SHA-256-pinned plain-text pronunciation datasets below, with zero external lookup tables, ID/name lists, or third-party `.cin` files copied or imported:

| Upstream Source | File / Scope | Pinned Commit / SHA-256 | License | Role in `NewYale.cin` |
| :--- | :--- | :--- | :---: | :--- |
| `yuetyam/jyutping` | `Modules/Preparing/Sources/Preparing/Resources/jyutping.txt` | `d9bcc17fa49ae3398b68cae81e2188d568f7c614` (`30d6722f0c4ba651e3d9cc0ac19bb9f60d7f1b6badc8cbbdfbe5b0449a32915a`) | `CC0-1.0` | Reading-specific Cantonese frequency ranks, colloquial phrase attestation & morpheme counts |
| `rime/rime-cantonese` (CanCLID) | `jyut6ping3.chars.dict.yaml` | `259f0e48bba840c3a2e0d117539e96937f3d89bc` (`9b053a594c80eae76545bcdd83239884a49b1ba48b89ca0ab9e8daac79f33013`) | `CC-BY-4.0` | Single-character Cantonese readings, tones, active colloquial tiers & ligatures (CanCLID & Rime Cantonese contributors; no endorsement is implied) |
| `keithligh/KeyKeyWin` | `EngineRust/src/bin/cooker.rs` hygiene constants | `Copyright (c) 2026 KeyKeyWin Contributors` | `MIT` | Adapted baseline HK hygiene constants (`ESSENTIAL_CANTO_CHARS`, `COMMON_HK_HKSCS_CHARS`, `ARCHAIC_TO_STANDARD`, `YUETYAM_BENZI_NORMALIZATION`) |

See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) and the `#` header inside `NewYale.cin` for complete attribution notices, SHA-256 digests, and full license-firewall exclusion scope.

<details>
<summary><strong>Primary Historical Sources (1859–1977) &amp; Cantonese Linguistics Scholarship</strong></summary>

<br />

- **Primary Historical Works (19th–Mid-20th Century):**
  - John Chalmers (1859 / 1870), *An English and Cantonese Pocket-Dictionary*, & the **1888 *Standard Romanization*** missionary scheme (codified in Roy T. Cowles, 1914, *A Pocket Dictionary of Cantonese*).
  - Ernst Johann Eitel (1877), *A Chinese Dictionary in the Cantonese Dialect* (Hong Kong: Lane, Crawford & Co.).
  - James Dyer Ball (1883; 2nd ed. 1888), *Cantonese Made Easy* (Hong Kong: China Mail Office).
  - Bernard F. Meyer & Theodore F. Wempe (1935; 3rd ed. 1947), *The Student's Cantonese-English Dictionary* (Hong Kong / Maryknoll, NY).
  - Parker Po-fei Huang / 黃伯飛 & Gerard P. Kok (1958), *Speak Cantonese* (New Haven: Institute of Far Eastern Languages, Yale University).
  - Sidney Lau / 劉錫祥 (1977), *A Practical Cantonese-English Dictionary* (Hong Kong).
- **Hong Kong Cantonese Phonology & Historical Linguistics Scholarship:**
  - Shin Kataoka (片岡新) & Cream Lee (李燕萍) (2008), *"A System without a System: Cantonese Romanization Used in Hong Kong Place and Personal Names"*, *Hong Kong Journal of Applied Linguistics* 11(1): 79–98.
  - Shin Kataoka (片岡新) (2014), *〈「香港政府粵語拼音」：一個亂中有序的系統〉*, *Newsletter of Chinese Language (中國語文通訊)* 93(1): 9–25, T. T. Ng Chinese Language Research Centre, Institute of Chinese Studies, The Chinese University of Hong Kong (CUHK); and Kataoka's CUHK historical missionary Cantonese monographs (2022) on Eitel (1877) and Dyer Ball (1883–1907).
  - Cheng Siu-pong (鄭兆邦) (2014), *〈港澳兩地的政府粵語拼音〉*, *Newsletter of Chinese Language (中國語文通訊)* 93(1): 27–38, The Chinese University of Hong Kong (CUHK).
  - The Education University of Hong Kong (EduHK), Centre for Language in Education, *Comparative Chart of Three Romanization Systems (Yale, Sidney Lau, Meyer–Wempe)*.
  - Robert S. Bauer & Paul K. Benedict (1997), *Modern Cantonese Phonology* (Berlin / New York: Mouton de Gruyter), documenting Cantonese acoustic realizations of `[ou]`, `[oŋ]` (`-ung`), and `[ok]` (`-uk`).
  - Eric Zee (1999), *"Chinese (Hong Kong Cantonese)"*, in *Handbook of the International Phonetic Association* (pp. 58–60, Cambridge University Press).
  - Carol K. S. To, Sharynne McLeod, & Pamela S. P. Cheung (2015), *"Phonetic variations and sound changes in Hong Kong Cantonese: Diachronic review, synchronic study and implications for speech sound assessment"*, *Clinical Linguistics & Phonetics* 29(5): 333–353 (`doi:10.3109/02699206.2014.1003329`), alongside Yeung (1980) and Bourgerie (1990) on Hong Kong sociophonetic mergers.
  - Ruth Wetters (2021), *"“Kong Girl Phonetics”: Loose Cantonese Romanization in the 2019 Hong Kong Protest Movement"*, *Sino-Platonic Papers* No. 317 (Department of East Asian Languages and Civilizations, University of Pennsylvania; SOAS, University of London).
  - Chaak Ming Lau (劉擇明) & Hilário de Sousa (2022), *"The Influence of Orthographic Repertoire on Written Cantonese across Different Jurisdictions"*, paper presented at the 35th Paris Meeting on East Asian Linguistics (`JLAO35`), Workshop on "East Asian Writing Systems in Contact", CRLAO, EHESS, Paris (7–9 July 2022).
- **Human-Computer Interaction, Information Theory & Descriptive Lexicography (complete bibliography in [`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md) §10):**
  - Claude E. Shannon (1948), *A Mathematical Theory of Communication*; Timothy A. Salthouse (1986); Gordon D. Logan (1988), *Instance Theory of Automatization*; Jef Raskin (2000), *The Humane Interface*; Larry Tesler (2012); Richard C. Trench (1857); Sidney I. Landau (2001), *Dictionaries: The Art and Craft of Lexicography*.

</details>

<details>
<summary><strong>Reproducible Build, Automated Verification &amp; Repository Structure (Python 3.8+, Zero Dependencies)</strong></summary>

<br />

Requires **Python 3.8+** using the standard library only (zero `pip` packages; automatically respects `SSL_CERT_FILE`, `CURL_CA_BUNDLE`, or `GIT_SSL_CAINFO` while verifying exact 64-hex SHA-256 digests on every downloaded corpus):

```powershell
# 1. Fetch (cached in .cache/corpus/), SHA-256 verify, and deterministically build NewYale.cin
python build_newyale_cin.py

# 2. Verify NewYale.cin on disk matches a fresh in-memory rebuild byte-for-byte
python build_newyale_cin.py --verify

# 3. Run the 10-test suite (license firewall & creator credit, KeyKeyWin .cin conformance,
#    ngo/or/ngoh equivalence, 7-char benchmarks, multi-habit & 懶音 coverage, hygiene,
#    colloquial/morpheme/HK-variant rankings, 4-tier Jyutping demotion, 1888/1947 rules,
#    and bilingual README / visual asset integrity)
python -m unittest discover -s tests -v
```

```text
NewYale/
├── NewYale.cin                 # Deterministically built UTF-8 (no BOM), LF table for KeyKeyMac / KeyKeyWin
├── build_newyale_cin.py        # Clean-room Python 3.8+ stdlib-only generator & --verify checker
├── CITATION.cff                # Citation File Format 1.2.0 metadata for GitHub "Cite this repository"
├── docs/
│   ├── RESEARCH_METHODOLOGY.md # Original academic methodology, historical phonology & formal invariants
│   ├── SPECIFICATION.md        # Normative technical specification & 4-tier ranking contract
│   ├── COMPLETE_REFERENCE.md   # Single-file complete academic and technical reference monograph
│   ├── PORTING_GUIDE.md        # Cross-platform and custom IME engine integration guide
│   └── assets/                 # Architectural icon, hero showcase, Double-Bezel banners, architecture card & 24px badges
├── tests/
│   └── test_newyale_cin.py     # Automated firewall, KeyKeyWin .cin parser, ranking & visual/README tests
├── THIRD_PARTY_NOTICES.md      # Complete upstream attributions, SHA-256 pins & firewall scope
├── LICENSE                     # MIT License
├── README.md                   # 繁體中文（香港）主說明文件 (Default)
└── README.en.md                # English documentation
```

</details>

---

## Support NewYale

<p align="center">
  <a href="https://github.com/keithligh/NewYale"><img src="docs/assets/badge-star-en.svg" alt="GitHub: Star This Project" height="24" /></a>&nbsp;
  <a href="https://github.com/keithligh/NewYale/releases"><img src="docs/assets/badge-watch-en.svg" alt="Updates: Watch Releases" height="24" /></a>&nbsp;
  <a href="https://github.com/keithligh/KeyKeyWin"><img src="docs/assets/badge-sister-en.svg" alt="For KeyKeyWin: Native .cin" height="24" /></a>
</p>

If **`NewYale` (`新耶魯`)** lets you write Hong Kong Cantonese naturally in the spelling habit you already use, please click **Star** at the top-right of **[keithligh/NewYale](https://github.com/keithligh/NewYale)** (and star its sister IME engines **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)** for macOS and **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** for Windows 11). A star is the best way to help more Hong Kong and overseas Cantonese speakers discover this clean-room table; you can also follow **[Releases](https://github.com/keithligh/NewYale/releases)** (or **Watch → Custom → Releases**) for phonological updates, or open an Issue to suggest everyday Hong Kong spellings with real usage examples.

---

## How to Cite

If you reference **`NewYale` (`新耶魯`)**, its clean-room phonological converters, normative specification, or research methodology monograph ([`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)) in academic publications, corpus benchmarks, or downstream IME documentation, please cite (or export directly from [`CITATION.cff`](CITATION.cff)):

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

## Author

NewYale (`新耶魯`) created by **Keith Li** (**King Wah (Keith) Li · 李勁華**), follow me on [LinkedIn](https://www.linkedin.com/in/keithlihk/) or [keithli.com](https://keithli.com).

NewYale is shared openly alongside its sister projects **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)** (macOS), **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** (Windows 11), and **[KeyPinyin (`啟拼`)](https://github.com/keithligh/KeyPinyin)** (Traditional Chinese Hanyu Pinyin standard) so Hong Kong and Cantonese speakers can type naturally in their own voice. You are warmly welcome to study, build upon, or fork this repository; retaining the creator credit above alongside the license notices in [`LICENSE`](LICENSE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) is very much appreciated.

---

## License

- **Generator, clean-room phonological converters, and tests:** **[MIT License](LICENSE)** (baseline Hong Kong character hygiene constants adapted from `keithligh/KeyKeyWin`, MIT, `Copyright (c) 2026 KeyKeyWin Contributors`).
- **Generated table (`NewYale.cin`):** **CC-BY-4.0 Adapted Material** whose original compilation is MIT-licensed; downstream redistribution of `NewYale.cin` remains subject to the **CC-BY-4.0** attribution terms in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) and inside the `#` header of `NewYale.cin`.
