<div align="center">
  <img src="docs/assets/logo.png" alt="新耶魯粵語輸入法（NewYale）標誌" width="108" height="108" />
  <h1>新耶魯 &nbsp;·&nbsp; NewYale</h1>
  <p>
    <strong>沿用你最熟悉的香港粵語拼法，毋須重新學過一套拼音。</strong><br />
    一套 100% 淨室研發的多習慣<strong>香港粵語拼音 <code>.cin</code> 單字碼表</strong>，融會六大日常香港拼法傳統與單步口語 <code>懶音</code>，免打聲調數字，專為姊妹輸入法引擎 <strong><a href="https://github.com/keithligh/KeyKeyMac">KeyKeyMac</a></strong>（macOS）與 <strong><a href="https://github.com/keithligh/KeyKeyWin">KeyKeyWin</a></strong>（Windows 11）的離線動態詞頻學習而設。<br />
    <sub>A clean-room, multi-habit Hong Kong Cantonese <code>.cin</code> table uniting Yale, ID-card &amp; street-sign English, Sidney Lau, EduHK, Guangdong, and spoken lazy sounds without tone numbers, built for KeyKeyMac (macOS) and KeyKeyWin (Windows 11).</sub>
  </p>

  <table>
    <tr>
      <td align="center">
        🍎 <strong>macOS 版（KeyKeyMac 免費下載）：</strong><a href="https://github.com/keithligh/KeyKeyMac">https://github.com/keithligh/KeyKeyMac</a><br />
        🪟 <strong>Windows 版（KeyKeyWin 免費下載）：</strong><a href="https://github.com/keithligh/KeyKeyWin">https://github.com/keithligh/KeyKeyWin</a>
      </td>
    </tr>
  </table>

  <p>
    <sub>新耶魯（<code>NewYale</code>）created by <strong>Keith Li</strong>（<strong>李勁華 · King Wah (Keith) Li</strong> 原創研發），歡迎追蹤 <a href="https://www.linkedin.com/in/keithlihk/">LinkedIn</a> 或瀏覽 <a href="https://keithli.com">keithli.com</a> &nbsp;·&nbsp; 姊妹專案：<a href="https://github.com/keithligh/KeyKeyMac"><strong>KeyKeyMac</strong></a>（macOS）／ <a href="https://github.com/keithligh/KeyKeyWin"><strong>KeyKeyWin</strong></a>（Windows）／ <a href="https://github.com/keithligh/KeyPinyin"><strong>KeyPinyin</strong></a>（啟拼）</sub>
  </p>

  <p>
    <strong>繁體中文</strong> &nbsp;|&nbsp; <a href="README.en.md"><strong>English</strong></a>
  </p>

  <p>
    <a href="https://github.com/keithligh/NewYale"><img src="docs/assets/badge-star-zh.svg" alt="GitHub: 按 Star 支持專案" height="24" /></a>
    <a href="https://github.com/keithligh/KeyKeyWin"><img src="docs/assets/badge-sister-zh.svg" alt="專屬引擎: KeyKeyWin .cin" height="24" /></a>
    <a href="#六大香港拼法傳統與口語懶音"><img src="docs/assets/badge-habits-zh.svg" alt="拼法兼容: 六大習慣 + 懶音" height="24" /></a>
    <a href="#即打即有沿用你最自然的香港拼法"><img src="docs/assets/badge-coverage-zh.svg" alt="收字規模: 27,050 漢字 · HKSCS" height="24" /></a>
    <a href="#百年音韻傳承與寬鬆授權防火牆"><img src="docs/assets/badge-cleanroom-zh.svg" alt="音韻傳承: 1888–1947 淨室考證" height="24" /></a>
    <a href="LICENSE"><img src="docs/assets/badge-license.svg" alt="License: MIT · CC-BY-4.0" height="24" /></a>
    <a href="README.en.md"><img src="docs/assets/badge-lang-en.svg" alt="Docs: English" height="24" /></a>
  </p>

  <p>
    <a href="#設計初衷">設計初衷</a> &nbsp;·&nbsp;
    <a href="#即打即有沿用你最自然的香港拼法"><strong>即打即有</strong></a> &nbsp;·&nbsp;
    <a href="#在-macos-與-windows-即開即用">啟用教學</a> &nbsp;·&nbsp;
    <a href="#六大香港拼法傳統與口語懶音">六大拼法</a> &nbsp;·&nbsp;
    <a href="#底層架構淨室音韻合成與四層排序">底層架構</a> &nbsp;·&nbsp;
    <a href="#研究方法論與學術規範">研究與規範</a> &nbsp;·&nbsp;
    <a href="#百年音韻傳承與寬鬆授權防火牆">考證與防火牆</a> &nbsp;·&nbsp;
    <a href="#引用格式">引用格式</a> &nbsp;·&nbsp;
    <a href="#支持新耶魯">支持專案</a> &nbsp;·&nbsp;
    <a href="#作者">作者</a>
  </p>

  <br />
  <img src="docs/assets/hero-showcase.png" alt="新耶魯多習慣香港粵語輸入：gwaan、kwan、guan 皆可直出「關」" width="100%" />
</div>

<br />

## 設計初衷

**香港人的粵語拼音從來不是單一標準。** 有人從小跟從耶魯拼音打 <kbd>gwaan</kbd>，有人習慣香港身份證、護照與街道名牌的 <kbd>kwan</kbd>，有人慣打 <kbd>guan</kbd>，更多人會在同一句話內自然混用不同拼法與口語懶音，而且日常打字幾乎不會輸入聲調數字 `1–6`。

**甚麼是「耶魯粵語輸入法」？** **耶魯粵語拼音（`Cantonese Yale`）** 由黃伯飛（Parker Po-fei Huang）與 Gerard P. Kok 於 1950 年代在美國耶魯大學創製（1958 年出版《*Speak Cantonese*》），並經香港中文大學雅禮中國語文研習所沿用數十年，以貼近英語直覺的聲母（`b/p`、`d/t`、`g/k`、`gw/kw`、`j/ch` 及代表 `/j/` 的 `y-`）拼寫粵音而廣受歡迎。省去教科書聲調符號後，免打數字的 **耶魯拼音輸入法** 成為早期電腦與 `.cin` 平台最經典易上手的粵語輸入方案之一；**「新耶魯」（`NewYale`）** 正是承襲這套直覺易讀的耶魯骨架，再全面兼容香港人日常慣用的各種拼法。

**「新耶魯」（`NewYale`）以「我手寫我口」為核心，由碼表去遷就每位香港人，而非要人遷就碼表：**

- **只包容，不簡化：** 不強行將全港習慣削足適履為單一「正統」標準，也不靠零碎人手補丁，而是透過系統化淨室音韻規則融會各大香港常用拼法，同時保持整份碼表輕巧精煉（`2,488` 個拼鍵 · `27,050` 個單字 · `179,651` 項鍵字對應）。
- **為 KeyKeyMac 與 KeyKeyWin 動態學習而生：** 多習慣拼法會自然共用純 `a–z` 拼鍵；配合姊妹輸入法引擎 **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)**（macOS）與 **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)**（Windows 11）的離線本地 SQLite WAL 動態詞頻學習（`use_dynamic_frequency = true`），無論起初用哪種拼法都即時搵到目標字，而且愈打愈自動排到第一位。
- **香港日常拼法優先；LSHK 粵拼殿後兼容：** 由於現實中較少香港人以學院派粵拼（`Jyutping`）作日常輸入，且其 `j- = /j/` 規則（如 <kbd>jau</kbd> 有、<kbd>jan</kbd> 人、<kbd>ji</kbd> 依）會與耶魯及港式英文 `j-`（<kbd>jau</kbd> 就/走、<kbd>jan</kbd> 真、<kbd>ji</kbd> 知/志）正面衝突，故「新耶魯」將 LSHK 粵拼及教院學術 `j-` 設為**最低優先層級**。無衝突的純粵拼鍵（<kbd>zi</kbd>、<kbd>zeon</kbd>、<kbd>heoi</kbd>、<kbd>keoi</kbd>、<kbd>ceot</kbd>）完全保留自然首頁排序，碰撞 `j-` 鍵則始終讓耶魯與日常港式拼法穩佔首頁。

<p align="center">
  <a href="https://github.com/keithligh/NewYale"><img src="docs/assets/star-banner-zh.svg" alt="在 GitHub 為新耶魯點按 Star，讓更多香港及海外粵語用家認識這套開源碼表" width="100%" /></a>
</p>

---

## 即打即有：沿用你最自然的香港拼法

以下日常例子全數僅需純 `a–z` 字母、毋須聲調數字，在 KeyKeyMac／KeyKeyWin 開始動態學習前即直接落在 **第 1 頁（`#1–#10`）**：

| 目標漢字 | 全部可即時打出該字的常見香港拼法（初始順位） | 融會拼法傳統 |
| :---: | :--- | :--- |
| **關** | <kbd>gwaan</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>kwan</kbd> <sub>#2</sub> &nbsp;·&nbsp; <kbd>gwan</kbd> <sub>#2</sub> &nbsp;·&nbsp; <kbd>kwaan</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>guan</kbd> <sub>#1</sub> | 耶魯 · 歐德理／香港證件 · 單 `a` · 1888 標準／Meyer–Wempe · 廣東拼法 |
| **好 / 高 / 都 / 大 / 想** | <kbd>ho</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>go</kbd> <sub>#6</sub> &nbsp;·&nbsp; <kbd>do</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>dai</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>shueng</kbd> <sub>#1</sub> | 劉錫祥／日常單 `-o`（`[ou]`）、單 `a`（`[aː]`）與 `-ueng` 習慣 |
| **我** | <kbd>ngo</kbd> · <kbd>or</kbd> · <kbd>ngoh</kbd> · <kbd>ngor</kbd> · <kbd>oh</kbd> <sub>#1 · 完全一致的 `156` 個候選字序</sub> | 完全等效同義鍵組 |
| **俊** | <kbd>jeun</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>chun</kbd> <sub>#2</sub> &nbsp;·&nbsp; <kbd>jun</kbd> <sub>#2</sub> &nbsp;·&nbsp; <kbd>dzoen</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>zeon</kbd> <sub>#1</sub> | 耶魯 · 港式證件 · 劉錫祥 · 教院 · 純粵拼 |
| **磡 / 姚 / 新 / 蔡** | <kbd>hom</kbd> <sub>#9</sub> &nbsp;·&nbsp; <kbd>iu</kbd> <sub>#6</sub> &nbsp;·&nbsp; <kbd>sun</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>choy</kbd> <sub>#10</sub> | 1888 標準／Meyer–Wempe `-om`、零聲母 `i-`、港式 `[ɐ]`、姓氏 `-oy` |
| **你 / 識 / 生** | <kbd>lei</kbd>/<kbd>li</kbd>/<kbd>lee</kbd> <sub>#1</sub> &nbsp;·&nbsp; <kbd>sit</kbd> <sub>#2</sub> &nbsp;·&nbsp; <kbd>saan</kbd> <sub>#4</sub> | 單步香港口語 `懶音`（`n ↔ l`、`-k ↔ -t`、`-ng ↔ -n`） |

### 七大香港證件基準字跨系統實測（動態學習前初始順位）

七個經典香港證件英文基準字在港式傳統、耶魯、劉錫祥、廣東拼法及無衝突粵拼鍵上**全數直達首頁（`#1–#10`）**，同時完整保留耶魯原本送氣對應字（<kbd>kwan</kbd> 昆/坤、<kbd>pak</kbd> 拍/魄、<kbd>chi</kbd> 癡/次/慈、<kbd>ka</kbd> 卡、<kbd>pan</kbd> 貧/噴、<kbd>kit</kbd> 揭/潔、<kbd>chun</kbd> 春）：

| 漢字 | 港式傳統拼法 | 耶魯拼音 | 劉錫祥拼音 | 粵拼（最低優先） |
| :---: | :--- | :--- | :--- | :--- |
| **關** | <kbd>kwan</kbd> <sub>#2 / 211</sub> | <kbd>gwaan</kbd> <sub>#1 / 27</sub> | <kbd>gwaan</kbd> <sub>#1 / 27</sub> | <kbd>gwaan</kbd> <sub>#1 / 27</sub> |
| **柏** | <kbd>pak</kbd> <sub>#10 / 172</sub> | <kbd>paak</kbd> <sub>#5 / 62</sub> | <kbd>paak</kbd> <sub>#5 / 62</sub> | <kbd>paak</kbd> <sub>#5 / 62</sub> |
| **志** | <kbd>chi</kbd> <sub>#7 / 627</sub> | <kbd>ji</kbd> <sub>#5 / 740</sub> | <kbd>ji</kbd> <sub>#5 / 740</sub> | <kbd>zi</kbd> <sub>#5 / 383</sub> |
| **家** | <kbd>ka</kbd> <sub>#1 / 106</sub> | <kbd>ga</kbd> <sub>#1 / 88</sub> | <kbd>ga</kbd> <sub>#1 / 88</sub> | <kbd>gaa</kbd> <sub>#1 / 88</sub> |
| **賓** | <kbd>pan</kbd> <sub>#10 / 257</sub> | <kbd>ban</kbd> <sub>#8 / 150</sub> | <kbd>ban</kbd> <sub>#8 / 150</sub> | <kbd>ban</kbd> <sub>#8 / 150</sub> |
| **傑** | <kbd>kit</kbd> <sub>#3 / 148</sub> | <kbd>git</kbd> <sub>#2 / 94</sub> | <kbd>git</kbd> <sub>#2 / 94</sub> | <kbd>git</kbd> <sub>#2 / 94</sub> |
| **俊** | <kbd>chun</kbd> <sub>#2 / 323</sub> | <kbd>jeun</kbd> <sub>#1 / 131</sub> | <kbd>jun</kbd> <sub>#2 / 207</sub> | <kbd>zeon</kbd> <sub>#1 / 131</sub> |

- **額外實測：** 「關」於廣東拼法 <kbd>guan</kbd> 排 `#1 / 109`、於 1888 標準／Meyer–Wempe <kbd>kwaan</kbd> 排 `#1 / 29`、於日常濁聲母單 `a` 習慣 <kbd>gwan</kbd> 亦排 `#2 / 130`。
- **完全等效同義鍵組：** <kbd>ngo</kbd>、<kbd>or</kbd>、<kbd>ngoh</kbd>、<kbd>ngor</kbd> 與 <kbd>oh</kbd> 輸出完全一致的 `156` 個候選字及排序（`我哦餓阿鵝屙娥柯臥蛾傲俄熬獒嗷...`）。
- **道地香港字與多音節合文：** 原生支援常見 HKSCS 第二平面漢字（`𨋢` <kbd>lip</kbd>、`邨` <kbd>tsuen</kbd>/<kbd>chyun</kbd>/<kbd>cyun</kbd>、`埗` <kbd>po</kbd>/<kbd>bou</kbd>）及單字多音節合文（`呎` <kbd>yingchek</kbd>/<kbd>chek</kbd>、`嗧` <kbd>galeun</kbd>/<kbd>kalun</kbd>），絕無私用區（PUA）豆腐亂碼。

---

## 在 macOS 與 Windows 即開即用

🍎 **macOS 版（KeyKeyMac 免費下載）：**
https://github.com/keithligh/KeyKeyMac

🪟 **Windows 版（KeyKeyWin 免費下載）：**
https://github.com/keithligh/KeyKeyWin

### 方式一：KeyKeyMac（macOS）與 KeyKeyWin（Windows 11）原生內建（開箱即用）
- **🍎 macOS（[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)，支援 macOS 13+ Apple Silicon 與 Intel 通用版）：** 安裝 KeyKeyMac 後按 <kbd>Control</kbd> + <kbd>Space</kbd>（或地球儀鍵 `🌐`）切換至 **KeyKey**。連續整句**智慧粵語**已預設採用**新耶魯**方案，亦同時內建 **`新耶魯`** 單字碼表，可透過浮動工具列或選單列隨時切換。
- **🪟 Windows 11（[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)，支援 `x64` 與 `WOW64 x86`）：** 安裝 KeyKeyWin 後按 <kbd>Win</kbd> + <kbd>Space</kbd> 切換至 **KeyKey**。連續整句**智慧粵語**同樣預設採用**新耶魯**方案，亦可按 <kbd>Ctrl</kbd> + <kbd>\</kbd> 或懸浮工具列選取 **`新耶魯`** 單字碼表即可打字。

### 方式二：直接匯入本儲存庫最新版本
1. **🍎 macOS（KeyKeyMac）：** 開啟 **KeyKey 偏好設定（`KeyKeyPreferences.app`）→ 通用** 一鍵匯入 `NewYale.cin`（或直接以 `KeyKeyPreferences.app` 開啟 `NewYale.cin`；設定與個人詞庫存放於 `~/Library/Application Support/KeyKey`）。
2. **🪟 Windows 11（KeyKeyWin）：** 在 Windows 檔案總管直接雙擊 `NewYale.cin`，或開啟 **KeyKeyWin 偏好設定 → 通用 `.cin` 碼表** 匯入 `NewYale.cin`。KeyKeyWin 會自動設定 `ComposeWhileTyping = true`、保留 NTFS AppContainer（`ALL APPLICATION PACKAGES`）讀取權限並即時重載（若需手動放置，請**複製**至 `%APPDATA%\KeyKey\DataTables\Generic\NewYale.cin` 而非剪下移動）。
3. 於 KeyKey 輸入法選單揀選 **`新耶魯`**（`NewYale`）即可流暢書寫（macOS 與 Windows 雙平台完全相容 `.plist` 設定及本地 SQLite WAL 個人詞庫）。

### 日常打字按鍵

| 按鍵 | 在 `NewYale.cin` 中的行為 |
| :--- | :--- |
| <kbd>a</kbd>–<kbd>z</kbd> | 直接輸入香港粵語拼音，免打聲調數字（`%auto_compose true` 逐鍵即時刷新候選字） |
| <kbd>1</kbd>–<kbd>9</kbd>、<kbd>0</kbd> | 組字期間即時選字；空閒狀態正常輸出數字（絕無數字 `%keyname` 或 `%endkey` 衝突） |
| <kbd>Space</kbd> | 送出首位／反白候選字，或翻往下一頁（可於 KeyKey 偏好設定自由切換） |
| <kbd>?</kbd> / <kbd>*</kbd> | 組字期間忘記個別字母時可直接使用 KeyKey 萬用字元查詢 |
| <kbd>Ctrl</kbd> + <kbd>\</kbd> | 在 `新耶魯` 與其他已啟用的 KeyKey 輸入法之間一鍵輪換 |

### 為何必須配合 KeyKeyMac 與 KeyKeyWin（而非系統內建靜態碼表載入器）？
正因 `NewYale.cin` 刻意將多種日常香港拼法匯聚於共用純 `a–z` 拼鍵（如 <kbd>kwan</kbd>、<kbd>pak</kbd>、<kbd>chi</kbd>、<kbd>chun</kbd>），一般靜態碼表載入器（例如 macOS 內建 `.cin` 匯入或 Windows Table Text Service）永遠只會維持固定排序；唯有搭配 **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)**（macOS）與 **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)**（Windows 11）的本地離線 SQLite WAL 動態詞頻學習（`use_dynamic_frequency = true`），你習慣選用的漢字才會自動攀升至 `#1`，同時原生支援 `%auto_compose true`、`%selkey 1234567890` 與純 `a–z` 即時組字。

---

## 六大香港拼法傳統與口語懶音

| 優先序 | 拼法傳統／合成層 | 覆蓋範圍與特色 | 日常實例 |
| :---: | :--- | :--- | :--- |
| **1** | **粵語耶魯拼音（`Yale`）** | 無聲調標準耶魯、顯式長音 `aa` 別名（<kbd>gaa</kbd>、<kbd>baa</kbd>、<kbd>maa</kbd>、<kbd>saa</kbd>、<kbd>waa</kbd>）及陽聲調（4–6 調）`-h` 標記 | <kbd>gwaan</kbd> 關 · <kbd>paak</kbd> 柏 · <kbd>ji</kbd> 志 · <kbd>ga</kbd>/<kbd>gaa</kbd> 家 · <kbd>ban</kbd> 賓 · <kbd>git</kbd>/<kbd>giht</kbd> 傑 · <kbd>jeun</kbd> 俊 · <kbd>ngoh</kbd> 我 · <kbd>haih</kbd> 係 · <kbd>yuhn</kbd> 元 · <kbd>yuht</kbd> 月 · <kbd>mh</kbd> 唔 · <kbd>ngh</kbd> 吳 |
| **2** | **劉錫祥拼音（`Sidney Lau`）** | 香港廣播界常見 `-oh`（`[ɔː]`）與單 `-o`（`[ou]`）、`-euh`/`-eu`、`-oo`/`-ooi`/`-oon`/`-oot`（含無 `w-` 寫法）、`-ui`/`-un`/`-ut`、`-ue`/`-uen`/`-uet` 及習慣 `-u` | <kbd>ho</kbd> 好 · <kbd>go</kbd> 高/告 · <kbd>do</kbd> 都/到 · <kbd>bo</kbd> 部/報 · <kbd>jo</kbd> 做/早 · <kbd>boh</kbd> 波 · <kbd>doh</kbd> 多 · <kbd>goh</kbd> 哥/個 · <kbd>gwoh</kbd> 過 · <kbd>loh</kbd> 羅 · <kbd>heuh</kbd> 靴 · <kbd>goo</kbd> 古 · <kbd>booi</kbd> 杯 · <kbd>gooi</kbd> 攰 · <kbd>boon</kbd> 本 · <kbd>goon</kbd> 觀 · <kbd>ooi</kbd> 會 · <kbd>oon</kbd> 碗 · <kbd>oot</kbd> 活 · <kbd>dui</kbd> 對 · <kbd>jui</kbd> 最 · <kbd>jun</kbd> 俊 · <kbd>chut</kbd> 出 · <kbd>jue</kbd>/<kbd>ju</kbd> 豬/主/住 · <kbd>juen</kbd> 轉 · <kbd>juet</kbd> 絕 · <kbd>yuen</kbd> 完/元 · <kbd>yuet</kbd> 月 |
| **3** | **香港傳統人名／地名與英式習慣（淨室考證）** | 融會去音符歐德理／波爾系（`aa/a` 合併作 `a`、`p/t/k/kw/ch/ts/s/sh`、`kwun` 觀）與 1888 標準羅馬字／1935 & 1947 Meyer–Wempe 系（長 `aa*`、`oeh`、舌根／喉音 `-om`/`-op`、零聲母 `i/iu/im/in/ip/it/ue/uen/uet/un` 與 `oo/ooi/oon/oot`），加上日常香港濁聲母單 `a`（`gwan`、`dai`、`dan`、`ban`、`bak`、`bau`）、`-ueng`/`-uek` 拼寫習慣、聲學 `[oŋ]/[ok]`（`-ong`/`-ok`）、路牌 `-uck`/`-ock` 及英式／港式口語韻母（`-un/-ut/-en/-eng`、`-oy`、`-um`、`-up`、`-ow`、`-oo`、`-or`、`-aw`、`-ay`、`-ew`/`-iew`、`-ick`、`-eah`/`-ea`、`-ur`/`-er`、`-eong`/`-oeng`、`-ee`） | <kbd>kwan</kbd>/<kbd>kwaan</kbd>/<kbd>gwan</kbd> 關 · <kbd>pak</kbd>/<kbd>paak</kbd>/<kbd>bak</kbd> 柏/百/白 · <kbd>dai</kbd>/<kbd>taai</kbd> 大 · <kbd>gai</kbd>/<kbd>kaai</kbd> 街 · <kbd>dan</kbd> 但/蛋 · <kbd>ban</kbd> 班/辦 · <kbd>bat</kbd> 八 · <kbd>bau</kbd> 包 · <kbd>shueng</kbd> 想 · <kbd>chueng</kbd>/<kbd>jueng</kbd> 張 · <kbd>lueng</kbd> 兩 · <kbd>yueng</kbd> 樣/楊 · <kbd>hueng</kbd> 香 · <kbd>dong</kbd> 東 · <kbd>gong</kbd> 工 · <kbd>long</kbd> 龍 · <kbd>hong</kbd> 紅 · <kbd>jong</kbd> 中 · <kbd>yong</kbd> 用 · <kbd>fok</kbd> 服/福 · <kbd>lok</kbd> 六 · <kbd>dok</kbd> 讀 · <kbd>ok</kbd> 屋 · <kbd>tuck</kbd> 德 · <kbd>lock</kbd> 樂 · <kbd>jer</kbd> 啫 · <kbd>chea</kbd>/<kbd>cheah</kbd> 謝 · <kbd>shaan</kbd> 山 · <kbd>chi</kbd> 志 · <kbd>ka</kbd> 家 · <kbd>pan</kbd>/<kbd>pun</kbd> 賓 · <kbd>kit</kbd> 傑 · <kbd>chun</kbd> 俊/陳/真 · <kbd>kwun</kbd> 觀/君 · <kbd>hom</kbd> 磡/含 · <kbd>hop</kbd> 合 · <kbd>kom</kbd> 甘/柑 · <kbd>iu</kbd> 姚 · <kbd>ip</kbd> 葉 · <kbd>un</kbd> 元/袁 · <kbd>hoeh</kbd> 靴 · <kbd>sun</kbd> 新 · <kbd>kut</kbd> 吉 · <kbd>heng</kbd> 恆/杏 · <kbd>yick</kbd> 益/易 · <kbd>tsz</kbd>/<kbd>tze</kbd> 慈/子 · <kbd>sze</kbd>/<kbd>sz</kbd> 施/司 · <kbd>choy</kbd>/<kbd>tsoy</kbd> 蔡 · <kbd>yum</kbd> 任/飲 · <kbd>lum</kbd> 林 · <kbd>shum</kbd> 岑 · <kbd>yow</kbd> 丘/邱 · <kbd>soo</kbd> 蘇 · <kbd>or</kbd> 柯/我 · <kbd>law</kbd> 羅 · <kbd>may</kbd> 美 · <kbd>yew</kbd> 姚 · <kbd>leong</kbd> 梁 · <kbd>young</kbd> 楊 · <kbd>yee</kbd> 怡/意 · <kbd>dee</kbd>/<kbd>d</kbd> 啲 |
| **4** | **教院拼音（`EduHK / ILE`，非 `j*`）** | `dz-`/`ts-` 聲母、`-oey`/`-oen`/`-oet` 及 `-y`/`-yn`/`-yt`（學術 `j- = /j/` 鍵歸入第 6 層） | <kbd>dzoeng</kbd> 張 · <kbd>tsoeng</kbd> 長 · <kbd>hoey</kbd> 去 · <kbd>soey</kbd> 水 · <kbd>dzoen</kbd> 俊 · <kbd>tsoet</kbd> 出 · <kbd>sy</kbd> 書 · <kbd>syn</kbd> 孫 · <kbd>syt</kbd> 雪 · <kbd>y</kbd> 魚 · <kbd>yn</kbd> 元 · <kbd>yt</kbd> 月 |
| **5** | **廣東／普通話拼音習慣粵拼** | 圓唇聲母 `gw/kw → gu/ku`（兼 `aa → a`、`-ong → -ong/-ang`）、`c/s → q/x`（配 `i*`/`yu*`）及 `-aau/-au → -ao` | <kbd>guan</kbd> 關 · <kbd>guang</kbd> 廣 · <kbd>gua</kbd> 瓜 · <kbd>kuai</kbd> 葵 · <kbd>qi</kbd> 次 · <kbd>qing</kbd> 青 · <kbd>xi</kbd> 思 · <kbd>xu</kbd> 書 · <kbd>bao</kbd> 包 · <kbd>mao</kbd> 貓 · <kbd>gao</kbd> 搞 · <kbd>chao</kbd> 炒 · <kbd>zao</kbd> 走 |
| **Layer A** | **單步香港口語 `懶音` 合併** | 單步聲母合併（`n ↔ l`、`ng ↔ ∅` 配 `a/o/e`、`m ↔ ng`、`gw/kw ↔ g/k` 配 `o`）及單步韻尾合併（`-ng ↔ -n`、`-k ↔ -t`），不連環遞歸 | <kbd>lei</kbd>/<kbd>li</kbd>/<kbd>lee</kbd> 你 · <kbd>laam</kbd>/<kbd>lam</kbd> 男/南 · <kbd>lui</kbd> 女 · <kbd>o</kbd>/<kbd>or</kbd> 我 · <kbd>au</kbd>/<kbd>ow</kbd> 牛 · <kbd>up</kbd> 噏 · <kbd>ngoi</kbd> 愛 · <kbd>ngon</kbd> 安 · <kbd>ng</kbd> 唔 · <kbd>gok</kbd>/<kbd>kok</kbd> 國 · <kbd>gong</kbd> 廣 · <kbd>go</kbd>/<kbd>gor</kbd>/<kbd>kor</kbd> 過 · <kbd>han</kbd> 恒 · <kbd>saan</kbd> 生 · <kbd>min</kbd> 明 · <kbd>sin</kbd> 成 · <kbd>sit</kbd> 識 · <kbd>dat</kbd> 得 |
| **6（殿後）** | **LSHK 粵拼（`Jyutping`）與學術 `j-`** | 精確無聲調粵拼及教院學術 `j*` 鍵，置於專屬最低優先層級（`tier 1` 常用字／`tier 3` 罕用字） | 無衝突鍵：<kbd>zi</kbd> 志 · <kbd>zeon</kbd> 俊 · <kbd>heoi</kbd> 去 · <kbd>keoi</kbd> 佢 · <kbd>ceot</kbd> 出 · <kbd>zoeng</kbd> 張 · <kbd>coeng</kbd> 長 · 碰撞 `j-` 鍵（置於耶魯／港式後）：<kbd>jau</kbd> 有 · <kbd>jan</kbd> 人 · <kbd>jat</kbd> 一 · <kbd>jyu</kbd> 魚 · <kbd>jyun</kbd> 完/元 · <kbd>jyut</kbd> 月 · <kbd>jy</kbd>/<kbd>jyue</kbd> 魚 |

---

## 底層架構：淨室音韻合成與四層排序

<p align="center">
  <img src="docs/assets/architecture-overview-zh.svg" alt="新耶魯淨室雙層音韻合成與四層零交錯排序架構" width="100%" />
</p>

`build_newyale_cin.py` 摒棄零碎特例表與無節制笛卡兒乘積，以清晰可重現的淨室管線將全表精準控制在 KeyKeyMac 與 KeyKeyWin `250,000` 項上限之內（實測 `179,651` 項）：

- **Layer A × Layer B 有界雙層合成：** 單步口語 `懶音`（聲母橫跨所有 Layer B 轉換器；韻尾 `-ng ↔ -n` 與 `-k ↔ -t` 僅作用於非粵拼主拼鍵）絕不連環擴展；多音節單字合文（`呎`、`吋`、`嗧`、`瓩`）只在單一方案內作純方案組合，避免跨系統混拼雜訊。
- **顯式四層零交錯排序：** 每個 `(key, char)` 候選項以 `(tier, score)` 決定先後，確保日常香港及耶魯常用字（`Tier 0`）在全部 **15 個碰撞 `j-` 鍵**上嚴格領先退居其後的 LSHK 粵拼（`Tier 1`），且罕用擴展平面字（`Tier 2`／`Tier 3`）永不倒插常用字前。
- **香港字頻與字形清洗：** 憑實證字頻剔除 `0%` 幽靈讀音，守護香港日常口語字（`撐`、`聲`、`請`、`驚`、`命`）與構詞語素（`麼`），主動提升香港標準字形（`床`、`群`、`撐`、並行 `恆`/`恒`）並清除所有 PUA 私用區字符。

<details>
<summary><strong>四層排序保證、15 個碰撞 <code>j-</code> 鍵與字頻清洗細節</strong></summary>

<br />

| 層級 (`tier`) | 涵蓋範圍 | 排序保證 |
| :---: | :--- | :--- |
| **`0`** | 非粵拼常用字（BMP）與常見 HKSCS（耶魯、劉錫祥、香港傳統、教院非 `j*`、廣東拼法、Layer A 懶音） | 永遠穩佔首頁及所有共用鍵上粵拼之前的常用字順位 |
| **`1`** | LSHK 粵拼、教院學術 `j- = /j/` 與純粵拼合文的 BMP 及常見 HKSCS 字 | 嚴格緊隨所有 `tier 0` 常用字之後且零交錯；無衝突純粵拼鍵（`zi`、`zeon`、`heoi`、`keoi`、`ceot`、`caang`、`ceng`、`cong`）保留自然首頁排序 |
| **`2`** | 非粵拼罕用擴展平面字（`COMMON_HK_HKSCS_CHARS` 以外之 CJK Ext A／Plane-2+） | 橫跨全表 `2,488` 個鍵嚴格置於常用字之後（`0` 宗倒置） |
| **`3`** | 粵拼／學術 `j-` 罕用擴展平面字 | 嚴格置於 `tier 2` 罕用字之後且零交錯 |

- **全部 15 個碰撞 `j-` 鍵（`ji`、`jau`、`jan`、`jat`、`jiu`、`je`、`jyu`、`jyun`、`jyut`、`joeng`、`joek`、`jing`、`jin`、`jung`、`juk`）：** 耶魯與日常港式常用字嚴格領先全部粵拼常用字。於 `14` 個 `tier 0` 常用字少於 `256` 個的碰撞鍵中，殿後粵拼常用字仍完整留在 KeyKeyMac／KeyKeyWin `256` 候選 `Space` 翻頁視窗內；`ji` 鍵則由 `274` 個正統非粵拼 `zi` 常用字先行、`依` 緊隨其後（`#275`），而 `依` 於 `yi` 及 `yee` 保持 `#1`。
- **Layer A 有界權重偏移：** 雙向聲母合併（`-0.60` 基礎偏移：`m ↔ ng` 排除 `hm`/`hng`、`n- ↔ l-`、`ng- ↔ ∅-` 配 `a/o/e`、`gw/kw ↔ g/k` 配 `o`）及雙向韻尾合併（`-0.85` 偏移：`-ng ↔ -n`、`-k ↔ -t` 僅作用於 `0.0` 偏移非粵拼主鍵）。
- **完全等效鍵組（`EQUIVALENT_KEY_GROUPS`）：** 彙整 `ngo`、`or`、`ngoh`、`ngor`、`oh` 各自最佳 `(tier, score)` 聯集，向組內每鍵輸出完全一致的 `156` 個排序候選字。
- **香港字頻清洗規則：** 排除 Rime `0%` 幽靈讀音（除非於 YuetYam 實證前段 `SingleRank < 15,000` 或核心粵語字表有載）；保護香港高頻口語讀音（`SingleRank < 15,000`、`>= 20` 詞組、CanCLID `>= 5%` 活躍口語層）免受次要讀音扣分，並將零 YuetYam 之純 Rime 常用字封頂於 `-7.40`；為出現在 `>= 25` 個詞組的常用語素（如 `麼`）設 `-6.58` 保底，使 `麼` 在 `moh` 穩居 `#5` 領先 `仫`/`耱`；提升香港常用字形（`床 > 牀`、`群 > 羣`、`撐 > 撑`、`恆`/`恒` 相差 `0.05` 並肩），並歸一化單字 YuetYam 古本字（`為`/`偽`/`眾`/`呃`/`掂`）。

</details>

<details>
<summary><strong><code>NewYale.cin</code> 完整規格與 SHA-256 校驗碼</strong></summary>

<br />

| 檔案規格 | 實測數值 |
| :--- | :--- |
| **輸入法名稱** | `NewYale`（`en`）· `新耶魯`（`zh-HK` / `zh-TW`）· `新耶鲁`（`zh-CN`） |
| **對應引擎** | **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)**（macOS）與 **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)**（Windows 11）（兩者均原生內建為 `新耶魯`，亦可於通用 `.cin` 碼表自行匯入） |
| **編碼與指令** | UTF-8（無 BOM）、LF（`\n`）、`%selkey 1234567890`、`%auto_compose true`、`%max_keystroke 12`、`%keyname` 嚴格限定 `a..z`（無數字鍵衝突或 `%endkey`） |
| **收字與鍵數** | `2,488` 個獨立拼鍵 · `27,050` 個不重複單字（含常見 HKSCS 第二平面漢字及多音節單字合文）· `179,651` 項鍵字對應 · 最長拼鍵 `9` 字母 |
| **檔案大小與 SHA-256** | `1,566,004` 位元組（`~1.49 MiB`）· `96490cf63fdc0b373b754fbd6c2f7742d8b5972221b3bed51484ffe2b99e2b1a` |
| **授權架構** | 建置程式、淨室轉換器與測試：**MIT** · 輸出 `NewYale.cin`：**MIT** 編纂架構 / **CC-BY-4.0** 改作素材 |

</details>

---

## 研究方法論與學術規範

**「新耶魯」（`NewYale`）** 並非憑直覺拼湊的臨時拼寫對照表，而是結合**歷史粵語音韻文獻考證**（1859–1977 年兩大傳教士拼法分支與二十世紀中葉英式正字規則；Chalmers, 1859/1870；Eitel, 1877；Dyer Ball, 1883/1888；Meyer & Wempe, 1935/1947；Huang & Kok, 1958；Sidney Lau, 1977；Kataoka & Lee, 2008；Kataoka, 2014；Cheng, 2014）、**當代香港粵語語音與社會音韻學**（`[ou] → -o`、`[oŋ]/[ok]` 聲學音值、港式口語合流與單步 `懶音` 有界擴展；Bauer & Benedict, 1997；Zee, 1999；To, C. K. S., McLeod, & Cheung, 2015；Wetters, 2021；Lau & de Sousa, 2022）、**人機互動無模式認知工學與貝葉斯動態詞頻適應**（Raskin, 2000；Logan, 1988；Salthouse, 1986；Tesler, 2012；Shannon, 1948）、**字形碰撞代數與四層零交錯全序排序**（15 個 `j-` 碰撞鍵零交錯證明）、**雙峰語料法證分析**（`15,000` 順位空帶截斷、`5%` 口語豁免與語素保底）以及**描述詞典學完整性**（Trench, 1857；Landau, 2001）之原創研究與淨室工程標準。

| 學術與技術文獻 | 定位與涵蓋範圍 |
| :--- | :--- |
| **[`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)** | 正式研究方法論專論：六大學科推導、數學不變量、15 個 `j-` 碰撞鍵實證表、雙峰語料法證、溯源矩陣與完整同行評審文獻 |
| **[`docs/SPECIFICATION.md`](docs/SPECIFICATION.md)** | 正式技術規範：內部音韻樞紐（19 聲母 + 零聲母、64 韻母）、雙層 `Layer A × Layer B` 轉換契約、四層排序、字頻清洗常數與 `.cin` 驗證契約 |
| **[`docs/COMPLETE_REFERENCE.md`](docs/COMPLETE_REFERENCE.md)** | 單檔完整參考專著：合輯總覽、研究方法論、技術規範、結語、學術引用與完整參考書目 |
| **[`docs/PORTING_GUIDE.md`](docs/PORTING_GUIDE.md)** | 跨引擎整合與移植指南：`KeyKeyMac`、`KeyKeyWin`、OpenVanilla、LIME HD、Fcitx5、IBus、gcin/hime 與自訂連續解碼引擎整合 |
| **[`CITATION.cff`](CITATION.cff)** | 標準 Citation File Format 1.2.0 詮釋資料（支援 GitHub 側欄「Cite this repository」一鍵匯出 APA／BibTeX） |

---

## 百年音韻傳承與寬鬆授權防火牆

將香港歷史傳教士粵語拼音兩大分支（**歐陸元音去音符系**：*歐德理 Eitel* 1877、*波爾 Dyer Ball* 1883/1888，省去尖音符後使 `á`/`a → a`、`ó`/`o → o`、`ú`/`u → u`；以及 **英語二合字母系**：*1888 標準羅馬字*／*湛約翰 Chalmers* 1859–1870、*Meyer–Wempe* 1935/1947，保留 `aa` 與 `a` 分立、`oh`/`o`、`oo/ooi/oon/oot`、`oeh`、舌根／喉音 `-om`/`-op` 及零聲母 `j-`/`w-`），結合二十世紀中葉香港人名／地名元音演變（`-un/-ut`、`-en`、`-eng`、`-ick`、`-eah`）及四層零交錯排序架構，屬 **李勁華（King Wah (Keith) Li）原創歷史音韻考證與淨室研發成果（`Copyright (c) 2026 Keith Li`）**。

`build_newyale_cin.py` 內所有音韻轉換器均為 **100% 淨室原創實作**，直接由不受版權限制的語音對應規則作用於下列兩份 SHA-256 鎖定純文字讀音語料，絕無複製任何外部拼寫對照表、人名地名表或第三方 `.cin` 檔案：

| 上游語料來源 | 鎖定檔案／範圍 | 鎖定 Commit / SHA-256 | 授權 | 於 `NewYale.cin` 的用途 |
| :--- | :--- | :--- | :---: | :--- |
| `yuetyam/jyutping` | `Modules/Preparing/Sources/Preparing/Resources/jyutping.txt` | `d9bcc17fa49ae3398b68cae81e2188d568f7c614` (`30d6722f0c4ba651e3d9cc0ac19bb9f60d7f1b6badc8cbbdfbe5b0449a32915a`) | `CC0-1.0` | 分讀音實證粵語字頻、口語詞組覆蓋驗證與語素頻次統計 |
| `rime/rime-cantonese`（CanCLID） | `jyut6ping3.chars.dict.yaml` | `259f0e48bba840c3a2e0d117539e96937f3d89bc` (`9b053a594c80eae76545bcdd83239884a49b1ba48b89ca0ab9e8daac79f33013`) | `CC-BY-4.0` | 粵語單字讀音、聲調、活躍口語標記與多音節單字合文（CanCLID 與 Rime 粵語貢獻者；不暗示任何背書） |
| `keithligh/KeyKeyWin` | `EngineRust/src/bin/cooker.rs` 字形清洗常數 | `Copyright (c) 2026 KeyKeyWin Contributors` | `MIT` | 沿用香港基礎字形清洗常數（`ESSENTIAL_CANTO_CHARS`、`COMMON_HK_HKSCS_CHARS`、`ARCHAIC_TO_STANDARD`、`YUETYAM_BENZI_NORMALIZATION`） |

完整上游鳴謝、SHA-256 校驗碼與授權防火牆排除清單請參閱 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) 及 `NewYale.cin` 檔頭 `#` 註釋。

<details>
<summary><strong>十九至二十世紀原典文獻與粵語音韻語言學研究參考</strong></summary>

<br />

- **歷史原典文獻（1859–1977）：**
  - John Chalmers／湛約翰（1859 / 1870），*An English and Cantonese Pocket-Dictionary*，與 **1888 年《標準羅馬字》（*Standard Romanization*）** 傳教士方案（收錄於 Roy T. Cowles, 1914, *A Pocket Dictionary of Cantonese*）。
  - Ernst Johann Eitel／歐德理（1877），*A Chinese Dictionary in the Cantonese Dialect*（香港：Lane, Crawford & Co.）。
  - James Dyer Ball／波爾（1883；1888 年二版），*Cantonese Made Easy*（香港：China Mail Office）。
  - Bernard F. Meyer & Theodore F. Wempe（1935；1947 年三版），*The Student's Cantonese-English Dictionary*（香港／紐約 Maryknoll）。
  - Parker Po-fei Huang／黃伯飛 & Gerard P. Kok（1958），*Speak Cantonese*（New Haven: Institute of Far Eastern Languages, Yale University）。
  - Sidney Lau／劉錫祥（1977），*A Practical Cantonese-English Dictionary*（香港）。
- **香港粵語音韻與歷史語言學研究：**
  - 片岡新（Shin Kataoka）＆ 李燕萍（Cream Lee）（2008），*"A System without a System: Cantonese Romanization Used in Hong Kong Place and Personal Names"*，*Hong Kong Journal of Applied Linguistics* 11(1): 79–98。
  - 片岡新（Shin Kataoka）（2014），〈「香港政府粵語拼音」：一個亂中有序的系統〉，《中國語文通訊》93(1): 9–25，香港中文大學中國文化研究所吳多泰中國語文研究中心；以及片岡新（2022）中大歷史傳教士粵語文獻專著（涵蓋歐德理 1877 與波爾 1883–1907）。
  - 鄭兆邦（Cheng Siu-pong）（2014），〈港澳兩地的政府粵語拼音〉，《中國語文通訊》93(1): 27–38，香港中文大學。
  - 香港教育大學（EduHK）語文教育中心，《三種粵語拼音方案對照表（耶魯、劉錫祥、Meyer–Wempe）》。
  - Robert S. Bauer & Paul K. Benedict（1997），*Modern Cantonese Phonology*（Berlin / New York: Mouton de Gruyter），考證粵語 `[ou]`、`[oŋ]`（`-ung`）與 `[ok]`（`-uk`）之實際聲學音值。
  - Eric Zee（1999），*"Chinese (Hong Kong Cantonese)"*，載於 *Handbook of the International Phonetic Association*（pp. 58–60，Cambridge University Press）。
  - Carol K. S. To（杜潔珊）、Sharynne McLeod ＆ Pamela S. P. Cheung（2015），*"Phonetic variations and sound changes in Hong Kong Cantonese: Diachronic review, synchronic study and implications for speech sound assessment"*，*Clinical Linguistics & Phonetics* 29(5): 333–353（`doi:10.3109/02699206.2014.1003329`）；暨 Yeung（1980）及 Bourgerie（1990）香港粵語社會語音學研究。
  - Ruth Wetters（2021），*"“Kong Girl Phonetics”: Loose Cantonese Romanization in the 2019 Hong Kong Protest Movement"*，*Sino-Platonic Papers* No. 317（Department of East Asian Languages and Civilizations, University of Pennsylvania；SOAS, University of London）。
  - 劉擇明（Chaak Ming Lau）＆ Hilário de Sousa（2022），*"The Influence of Orthographic Repertoire on Written Cantonese across Different Jurisdictions"*，第 35 屆巴黎東亞語言學會議（`JLAO35`）「東亞書寫系統接觸」工作坊論文，巴黎法國國立社會科學高等研究院東亞語言研究所（CRLAO, EHESS，2022 年 7 月 7–9 日）。
- **人機互動、訊息理論與描述詞典學基礎（完整書目見 [`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md) §10）：**
  - Claude E. Shannon（1948），*A Mathematical Theory of Communication*；Timothy A. Salthouse（1986）；Gordon D. Logan（1988），*Instance Theory of Automatization*；Jef Raskin（2000），*The Humane Interface*；Larry Tesler（2012）；Richard C. Trench（1857）；Sidney I. Landau（2001），*Dictionaries: The Art and Craft of Lexicography*。

</details>

<details>
<summary><strong>可重現建置、自動化驗證與檔案結構（Python 3.8+，零外部依賴）</strong></summary>

<br />

只需 **Python 3.8+** 標準函式庫（零 `pip` 套件；自動載入 `SSL_CERT_FILE`、`CURL_CA_BUNDLE` 或 `GIT_SSL_CAINFO` 並對下載語料強制核對 64 位元 SHA-256 雜湊值）：

```powershell
# 1. 下載（快取於 .cache/corpus/）、核對 SHA-256 並可重現建置 NewYale.cin
python build_newyale_cin.py

# 2. 逐位元組驗證磁碟上的 NewYale.cin 與即時記憶體重建完全一致
python build_newyale_cin.py --verify

# 3. 執行 10 項自動化測試（授權防火牆與作者署名、KeyKeyWin .cin 規格、
#    ngo/or/ngoh 等效性、七大基準字、六大拼法與懶音、字形清洗、
#    口語／語素／香港標準字排序、四層粵拼殿後、1888/1947 規則、
#    以及中英文 README 與視覺資產完整性）
python -m unittest discover -s tests -v
```

```text
NewYale/
├── NewYale.cin                 # 可重現建置之 UTF-8（無 BOM）、LF KeyKeyMac / KeyKeyWin 碼表
├── build_newyale_cin.py        # Python 3.8+ 純標準庫淨室生成器與 --verify 校驗工具
├── CITATION.cff                # GitHub 標準學術引用詮釋資料（CFF 1.2.0）
├── docs/
│   ├── RESEARCH_METHODOLOGY.md # 原創研究方法論、歷史音韻考證與數學不變量專論
│   ├── SPECIFICATION.md        # 正式技術規範與四層排序契約
│   ├── COMPLETE_REFERENCE.md   # 單檔完整學術與技術參考專著
│   ├── PORTING_GUIDE.md        # 跨平台與自訂輸入法引擎整合指南
│   └── assets/                 # 工業設計標誌、主視覺、雙框橫幅、架構圖卡與 24px 質感徽章
├── tests/
│   └── test_newyale_cin.py     # 防火牆、KeyKeyWin .cin 解析、排序與視覺／文件自動化測試
├── THIRD_PARTY_NOTICES.md      # 完整上游鳴謝、SHA-256 鎖定紀錄與排除範圍說明
├── LICENSE                     # MIT 授權條款
├── README.md                   # 繁體中文（香港）主說明文件（預設）
└── README.en.md                # English Documentation
```

</details>

---

## 支持新耶魯

<p align="center">
  <a href="https://github.com/keithligh/NewYale"><img src="docs/assets/badge-star-zh.svg" alt="GitHub: 按 Star 支持專案" height="24" /></a>&nbsp;
  <a href="https://github.com/keithligh/NewYale/releases"><img src="docs/assets/badge-watch-zh.svg" alt="版本更新: 追蹤 Releases" height="24" /></a>&nbsp;
  <a href="https://github.com/keithligh/KeyKeyWin"><img src="docs/assets/badge-sister-zh.svg" alt="專屬引擎: KeyKeyWin .cin" height="24" /></a>
</p>

如果 **「新耶魯」（`NewYale`）** 讓你毋須遷就單一標準、暢快寫出最自然的香港粵語，誠邀在 **[keithligh/NewYale](https://github.com/keithligh/NewYale)** 右上角點按 **Star**（同時支持姊妹輸入法引擎 macOS 版 **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)** 與 Windows 11 版 **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)**）。一顆 Star 是讓更多香港及海外粵語用家認識這套淨室碼表的最佳力量；你亦可以追蹤 **[Releases](https://github.com/keithligh/NewYale/releases)**（或 **Watch → Custom → Releases**）獲取音韻更新，或開啟 Issue 分享日常香港拼法與用例。

---

## 引用格式

如在學術論文、粵語音韻研究、語料評測或輸入法軟件文件中引用 **新耶魯（`NewYale`）** 技術規範、淨室音韻轉換規則或研究方法論專論（[`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)），請使用以下引用格式（或直接透過本儲存庫根目錄之 [`CITATION.cff`](CITATION.cff) 匯出）：

```text
李勁華（2026）。《新耶魯（NewYale）：開放式多習慣香港粵語音韻標準與四層零交錯確定性單字碼表》（1.0.0 版）［電腦軟件與技術規範］。https://github.com/keithligh/NewYale

Li, King Wah (Keith). (2026). NewYale (新耶魯): A Clean-Room Multi-Habit Hong Kong Cantonese Phonological Standard and Four-Tier Adaptive Lexicon (Version 1.0.0) [Computer software and specification]. https://github.com/keithligh/NewYale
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

## 作者

新耶魯（`NewYale`）created by **Keith Li**（**李勁華 · King Wah (Keith) Li** 原創研發），歡迎追蹤 [LinkedIn](https://www.linkedin.com/in/keithlihk/) 或瀏覽 [keithli.com](https://keithli.com)。

「新耶魯」與姊妹專案 macOS 版 **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)**、Windows 11 版 **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** 及繁體漢語拼音標準 **[KeyPinyin（啟拼）](https://github.com/keithligh/KeyPinyin)** 一併開源分享，希望讓香港及世界各地粵語用家都能以自己熟悉的拼法暢快書寫。非常歡迎研究、延伸或 Fork 本儲存庫；若再分發或衍生創作，懇請保留上述作者署名以及 [`LICENSE`](LICENSE) 與 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) 的授權聲明。

---

## 授權條款

- **建置程式、淨室音韻轉換器與測試：** 採用 **[MIT License](LICENSE)** 授權（香港基礎字形清洗常數改編自 `keithligh/KeyKeyWin`，MIT，`Copyright (c) 2026 KeyKeyWin Contributors`）。
- **產出碼表（`NewYale.cin`）：** 屬 **CC-BY-4.0 改作素材（Adapted Material）**，其原創編纂架構以 MIT 授權；再分發 `NewYale.cin` 時須遵守 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) 及 `NewYale.cin` 檔頭 `#` 註釋中的 **CC-BY-4.0** 姓名標示條款。
