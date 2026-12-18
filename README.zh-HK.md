# <img src="docs/assets/logo.png" alt="新耶魯粵語輸入法" width="56" height="56" align="absmiddle" /> 新耶魯粵語碼表 (`NewYale.cin`)

[![按 Star 支持專案](docs/assets/badge-star-zh.svg)](https://github.com/keithligh/NewYale)
[![對應引擎: KeyKeyWin .cin](docs/assets/badge-sister-zh.svg)](https://github.com/keithligh/KeyKeyWin)
[![拼鍵規模: 2,380 鍵 · 170,973 項](docs/assets/badge-habits-zh.svg)](#支援拼法層級與首頁基準實測)
[![收字規模: 27,050 漢字 + HKSCS](docs/assets/badge-coverage-zh.svg)](#支援拼法層級與首頁基準實測)
[![音韻考證: 淨室考證 1888–1947](docs/assets/badge-cleanroom-zh.svg)](#歷史音韻考證淨室研發與授權防火牆)
[![建置工具: Python 3.8+ 零依賴](docs/assets/badge-python-zh.svg)](#可重現建置驗證與檔案結構)
[![License: MIT / CC-BY-4.0](docs/assets/badge-license.svg)](LICENSE)
[![English Docs](docs/assets/badge-lang-en.svg)](README.md)

**多習慣香港粵語拼音 `.cin` 單字碼表** — 一套 100% 淨室研發、可重現建置、嚴守寬鬆開源防火牆的香港粵語碼表，融會六大日常拼法習慣及單步口語 `懶音`，免輸入聲調數字，專為姊妹引擎 **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** 的離線動態詞頻學習而設。

新耶魯（`NewYale`）created by **Keith Li**（由 **Keith Li** 原創研發）— [LinkedIn](https://www.linkedin.com/in/keithlihk/) · [keithli.com](https://keithli.com) · 姊妹引擎：**[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** &nbsp;|&nbsp; [English](README.md) / **繁體中文**

覺得「新耶魯」實用？歡迎在 **[keithligh/NewYale](https://github.com/keithligh/NewYale)** 右上角點按 **★ Star**（同時探索姊妹引擎 **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)**），讓更多香港及海外粵語用家認識這套開源碼表。

**快速目錄：** [快速體驗](#快速體驗沿用你最熟悉的香港拼法) · [設計初衷](#設計初衷兼容每位香港人的拼字習慣) · [拼法與基準實測](#支援拼法層級與首頁基準實測) · [KeyKeyWin 啟用](#在-keykeywin-中啟用與輸入) · [雙層合成與四層排序](#雙層音韻合成與四層零交錯排序) · [歷史考證與防火牆](#歷史音韻考證淨室研發與授權防火牆) · [建置與驗證](#可重現建置驗證與檔案結構) · [Star 支持](#star-支持與版本追蹤)

---

## 快速體驗：沿用你最熟悉的香港拼法

以下日常例子全數僅需純 `a..z` 字母、毋須聲調數字，並於 KeyKeyWin 開始動態學習前即直接落在 **第 1 頁（`#1–#10`）**：

| 目標漢字 | 全部可即時打出該字的常見拼法（初始順位） | 對應拼法傳統 |
| :---: | :--- | :--- |
| **關** | `gwaan` (`#1`) · `kwan` (`#2`) · `kwaan` (`#1`) · `guan` (`#1`) | 耶魯 · 歐德理／香港證件 · 1888 標準／Meyer–Wempe · 廣東拼法 |
| **我** | `ngo` · `or` · `ngoh` · `ngor` · `oh`（`#1`，完全一致的 `156` 個候選字序） | 完全等效同義鍵組（`EQUIVALENT_KEY_GROUPS`） |
| **俊** | `jeun` (`#1`) · `chun` (`#2`) · `jun` (`#2`) · `dzoen` (`#1`) · `zeon` (`#1`) | 耶魯 · 港式證件 · 劉錫祥 · 教院 · 純粵拼 |
| **磡 / 姚 / 新 / 蔡** | `hom` (`#9`) · `iu` (`#6`) · `sun` (`#1`) · `choy` (`#10`) | 1888 標準／Meyer–Wempe `-om`、省寫 `i-`、港式 `[ɐ]`、姓氏 `-oy` |
| **你 / 識 / 生** | `lei`/`li`/`lee` (`#1`) · `sit` (`#2`) · `saan` (`#4`) | 單步香港口語 `懶音`（`n ↔ l`、`-k ↔ -t`、`-ng ↔ -n`） |

---

## 設計初衷：兼容每位香港人的拼字習慣

香港人從小並沒有統一背誦同一套粵語拼音方案：有人習慣打 `gwaan`（耶魯），有人直接用身份證、護照與路牌的 `kwan`，有人打 `guan`，更多人會在同一句裡自然混用不同拼法，而且日常打字幾乎從不輸入聲調數字。

**「新耶魯 `NewYale`」專為守護自然的「我手寫我口」而設，讓你沿用自己最直覺的拼法打字，毋須硬背新方案：**

- **兼容並蓄，絕不強行簡化：** 我們不把碼表削減至單一「正統」方案，也不靠零碎人手補丁修補字詞，而是以系統化的淨室音韻規則兼容香港最普及的拼法習慣，同時將總容量控制在輕巧的 `170,973` 項以內。
- **配合 KeyKeyWin 動態詞頻發揮最大威力：** 多習慣音碼表必然會將不同流派的拼法匯聚於共用按鍵。系統內建的靜態 `.cin` 載入器無法記憶個人選字習慣；將 `NewYale.cin` 配合姊妹引擎 **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** 的離線本機 SQLite WAL 動態詞頻學習（`use_dynamic_frequency = true`），即可確保每位用家立即可找到想要的字，並讓個人常用字自動升上第 1 位。
- **實用香港習慣優先，LSHK 粵拼置於最低優先層：** 現實中絕大部分香港人日常打字較少嚴格使用學術粵拼（`Jyutping`），加上粵拼 `j- = /j/` 的規則（`jau` 有、`jan` 人、`ji` 依）會與耶魯及英式習慣的 `j-`（`jau` 就/走、`jan` 真、`ji` 知/志）正面衝突，因此 `NewYale` 將 LSHK 粵拼與教院學術 `j-` 歸入專屬**最低優先層**。無衝突的純粵拼按鍵（`zi`、`zeon`、`heoi`、`keoi`、`ceot`）仍維持完整自然第 1 頁排序；凡有衝突的 `j-` 鍵則一律把第 1 頁留予耶魯與日常香港拼法。

| 碼表規格 | 實測數值 |
| :--- | :--- |
| **多語顯示名稱** | `NewYale`（`en`）· `新耶魯`（`zh-HK` / `zh-TW`）· `新耶鲁`（`zh-CN`） |
| **對應輸入法引擎** | **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)**（已內建為 `新耶魯`，亦可透過通用 `.cin` 碼表匯入更新） |
| **編碼與格式指令** | UTF-8（無 BOM）、LF（`\n`）、`%selkey 1234567890`、`%auto_compose true`、`%max_keystroke 12`、`%keyname` 嚴格限 `a..z`（無數字鍵衝突及 `%endkey`） |
| **收字與鍵數規模** | `2,380` 個獨立拼鍵 · `27,050` 個單字（涵蓋常用 HKSCS 第二平面字及單字多音節合體字）· `170,973` 組 `(鍵, 字)` 配對 · 最長鍵長 `9` |
| **檔案大小與 SHA-256** | `1,487,210` 位元組（約 `1.42 MiB`）· `3e5a66617c50d1a6db0d93a8628a4c3ff7699a4586f89abaa05b48295c1bce41` |
| **開源授權** | 生成程式、淨室音韻轉寫器與測試套件：**MIT** · 生成之 `NewYale.cin`：**MIT** 編纂 / **CC-BY-4.0** 改作素材 |

---

## 支援拼法層級與首頁基準實測

### 六大粵語拼法習慣 + 單步口語`懶音`（優先排序）

| 優先層 | 拼法習慣 / 層級 | 涵蓋範圍 | 日常輸入例子 |
| :---: | :--- | :--- | :--- |
| **1** | **粵語耶魯拼音 (`Yale`)** | 無聲調標準耶魯、明確長 `aa` 別名（`gaa`、`baa`、`maa`、`saa`、`waa`），以及第 4–6 聲低調 `-h` 寫法 | `gwaan` 關 · `paak` 柏 · `ji` 志 · `ga`/`gaa` 家 · `ban` 賓 · `git`/`giht` 傑 · `jeun` 俊 · `ngoh` 我 · `haih` 係 · `yuhn` 元 · `yuht` 月 · `mh` 唔 · `ngh` 吳 |
| **2** | **劉錫祥拼音 (`Sidney Lau`)** | 廣播界常用 `-oh`、`-euh`/`-eu`、`-oo`/`-ooi`/`-oon`/`-oot`（含省寫 `w-` 之 `oo`/`ooi`/`oon`/`oot`）、`-ui`/`-un`/`-ut`、`-ue`/`-uen`/`-uet` 及習慣 `-u` | `boh` 波 · `doh` 多 · `goh` 哥/個 · `gwoh` 過 · `loh` 羅 · `heuh` 靴 · `goo` 古 · `booi` 杯 · `gooi` 攰 · `boon` 本 · `goon` 觀 · `ooi` 會 · `oon` 碗 · `oot` 活 · `dui` 對 · `jui` 最 · `jun` 俊 · `chut` 出 · `jue`/`ju` 豬/主/住 · `juen` 轉 · `juet` 絕 · `yuen` 完/元 · `yuet` 月 |
| **3** | **香港傳統人名／地名與英式習慣（淨室考證）** | 整合歐德理／波乃耶去重音支系（`a` 兼代長短音、`p/t/k/kw/ch/ts/s/sh`、`kwun` 觀）、1888《標準羅馬字》及 1935/1947 Meyer–Wempe 支系（長 `aa*`、`oeh`、舌根／喉音 `-om`/`-op`、省寫 `[j]` `i/iu/im/in/ip/it/ue/uen/uet/un` 與 `[w]` `oo/ooi/oon/oot`），以及日常香港證件與英式韻母（`-un/-ut/-en/-eng`、`-oy`、`-um`、`-up`、`-ow`、`-oo`、`-or`、`-aw`、`-ay`、`-ew`/`-iew`、`-ick`、`-eah`、`-ur`、`-eong`/`-oeng`、`-ee`） | `kwan`/`kwaan` 關 · `pak`/`paak` 柏/百/白 · `kaai` 街 · `taai` 大 · `shaan` 山 · `chi` 志 · `ka` 家 · `pan`/`pun` 賓 · `kit` 傑 · `chun` 俊/陳/真 · `kwun` 觀/君 · `hom` 磡/含 · `hop` 合 · `kom` 甘/柑 · `iu` 姚 · `ip` 葉 · `un` 元/袁 · `hoeh` 靴 · `sun` 新 · `kut` 吉 · `heng` 恆/杏 · `yick` 益/易 · `cheah` 謝 · `tsz`/`tze` 慈/子 · `sze`/`sz` 施/司 · `choy`/`tsoy` 蔡 · `yum` 任/飲 · `lum` 林 · `shum` 岑 · `yow` 丘/邱 · `soo` 蘇 · `or` 柯/我 · `law` 羅 · `may` 美 · `yew` 姚 · `leong` 梁 · `young` 楊 · `yee` 怡/意 · `dee`/`d` 啲 |
| **4** | **香港教育大學／教院拼音（非 `j*`）** | `dz-`/`ts-` 聲母、`-oey`/`-oen`/`-oet` 及 `-y`/`-yn`/`-yt`（學術 `j- = /j/` 歸入第 6 層） | `dzoeng` 張 · `tsoeng` 長 · `hoey` 去 · `soey` 水 · `dzoen` 俊 · `tsoet` 出 · `sy` 書 · `syn` 孫 · `syt` 雪 · `y` 魚 · `yn` 元 · `yt` 月 |
| **5** | **廣東／普通話拼音影響拼法** | 圓唇聲母 `gw/kw → gu/ku`（配 `aa → a` 與 `-ong → -ong/-ang`）、`i*`/`yu*` 前 `c/s → q/x`，以及 `-aau/-au → -ao` | `guan` 關 · `guang` 廣 · `gua` 瓜 · `kuai` 葵 · `qi` 次 · `qing` 青 · `xi` 思 · `xu` 書 · `bao` 包 · `mao` 貓 · `gao` 搞 · `chao` 炒 · `zao` 走 |
| **Layer A** | **單步香港口語`懶音`合併** | 單步不連鎖聲母合併（`n ↔ l`、`a/o/e` 前 `ng ↔ ∅`、`m ↔ ng`、`o` 前 `gw/kw ↔ g/k`）及韻尾合併（`-ng ↔ -n`、`-k ↔ -t`） | `lei`/`li`/`lee` 你 · `laam`/`lam` 男/南 · `lui` 女 · `o`/`or` 我 · `au`/`ow` 牛 · `up` 噏 · `ngoi` 愛 · `ngon` 安 · `ng` 唔 · `gok`/`kok` 國 · `gong` 廣 · `go`/`gor`/`kor` 過 · `han` 恒 · `saan` 生 · `min` 明 · `sin` 成 · `sit` 識 · `dat` 得 |
| **6（置底）** | **LSHK 粵拼 (`Jyutping`) 與教院學術 `j-`** | 無聲調粵拼及教院 `j*` 拼法置於專屬最低優先層（BMP 屬 `tier 1`／罕見平面屬 `tier 3`） | 無衝突鍵：`zi` 志 · `zeon` 俊 · `heoi` 去 · `keoi` 佢 · `ceot` 出 · `zoeng` 張 · `coeng` 長 · 衝突 `j-` 鍵（排於耶魯／香港習慣之後）：`jau` 有 · `jan` 人 · `jat` 一 · `jyu` 魚 · `jyun` 完/元 · `jyut` 月 · `jy`/`jyue` 魚 |

### 七大經典香港人名基準字跨拼法實測（動態詞頻學習前之初始順位）

七個最具代表性的香港證件式基準字，在傳統香港拼法、耶魯、劉錫祥、廣東習慣及無衝突粵拼鍵上**全數直接落在第 1 頁（`#1–#10`）**，同時完整保留耶魯原有送氣對應字（`kwan` 的 `昆`/`坤`、`pak` 的 `拍`/`魄`、`chi` 的 `癡`/`次`/`慈`、`ka` 的 `卡`、`pan` 的 `貧`/`噴`、`kit` 的 `揭`/`潔`、`chun` 的 `春`）：

| 漢字 | 傳統香港拼法 | 耶魯 (`Yale`) | 劉錫祥 (`Sidney Lau`) | 粵拼（最低優先層） |
| :---: | :--- | :--- | :--- | :--- |
| **關** | `kwan` (`#2 / 211`) | `gwaan` (`#1 / 27`) | `gwaan` (`#1 / 27`) | `gwaan` (`#1 / 27`) |
| **柏** | `pak` (`#10 / 172`) | `paak` (`#5 / 62`) | `paak` (`#5 / 62`) | `paak` (`#5 / 62`) |
| **志** | `chi` (`#7 / 627`) | `ji` (`#5 / 740`) | `ji` (`#5 / 740`) | `zi` (`#5 / 383`) |
| **家** | `ka` (`#1 / 106`) | `ga` (`#1 / 88`) | `ga` (`#1 / 88`) | `gaa` (`#1 / 88`) |
| **賓** | `pan` (`#10 / 257`) | `ban` (`#3 / 113`) | `ban` (`#3 / 113`) | `ban` (`#3 / 113`) |
| **傑** | `kit` (`#3 / 148`) | `git` (`#2 / 94`) | `git` (`#2 / 94`) | `git` (`#2 / 94`) |
| **俊** | `chun` (`#2 / 323`) | `jeun` (`#1 / 131`) | `jun` (`#2 / 207`) | `zeon` (`#1 / 131`) |

- **額外驗證指標：** `關` 在廣東拼法 `guan` 排 `#1 / 109`、在 1888 標準／Meyer–Wempe 拼法 `kwaan` 排 `#1 / 29`；無衝突純粵拼鍵（`zi`、`zeon`）穩居第 1 頁，而與耶魯衝突的 `j-` 鍵則全面優先展示耶魯及香港日常字。
- **完全等效同義鍵組（`EQUIVALENT_KEY_GROUPS`）：** `ngo`、`or`、`ngoh`、`ngor` 與 `oh` 五組拼法回傳完全一致的 `156` 個候選字及完全相同的排序（`我哦餓阿鵝屙娥柯臥蛾傲俄熬獒嗷...`）。
- **香港增補字符集（HKSCS）與合體字支援：** 原生收錄 `𨋢`（`lip`）、`邨`（`tsuen`/`chyun`/`cyun`）、`埗`（`po`/`bou`）等常用香港字，以及 `呎`（`yingchek`/`chek`）、`嗧`（`galeun`/`kalun`）等單字多音節合體字，並徹底剔除私用區（PUA）亂碼方格。

---

## 在 KeyKeyWin 中啟用與輸入

### 方式一：直接使用 KeyKeyWin 內建版本（開箱即用）
**[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** 已原生內建**新耶魯（`NewYale`）**。於 Windows 11 安裝 KeyKeyWin 後，按 `Win + Space` 切換至 **KeyKey**，再按 `Ctrl + \` 或透過浮動工具列選擇 **`新耶魯`** 即可打字。

### 方式二：從本儲存庫直接匯入或更新最新 `NewYale.cin`
如欲於 KeyKeyWin 載入本儲存庫最新版 `NewYale.cin`：

1. **推薦（一鍵匯入）：** 於檔案總管雙按 `NewYale.cin`，或開啟 **KeyKeyWin 偏好設定 → 通用 `.cin` 碼表** 匯入 `NewYale.cin`。KeyKeyWin 會自動建立含 `ComposeWhileTyping = true` 的設定檔、保留 NTFS AppContainer（`ALL APPLICATION PACKAGES`）讀取權限繼承，並即時熱重載。
2. **手動安裝：** 請使用**複製（Copy）**（切勿直接移動 Move，以免遺失 NTFS AppContainer 權限繼承）將 `NewYale.cin` 貼上至 `%APPDATA%\KeyKey\DataTables\Generic\NewYale.cin`，再重載或重新啟動 KeyKeyWin。
3. 於 KeyKeyWin 輸入法選單切換至 **`新耶魯`**（`NewYale`）即可開始輸入。

### 日常打字按鍵一覽

| 按鍵 | 於 `NewYale.cin` 之操作行為 |
| :--- | :--- |
| `a..z` | 直接以純英文字母輸入粵語音節，毋須打聲調數字（`%auto_compose true` 即時更新候選字） |
| `1–9, 0` | 組字時即時選取對應候選字；空閒狀態則直接輸出原裝數字（無 `%endkey` 或數字鍵衝突） |
| `Space` | 輸出首位／已高亮候選字或翻往下一頁（可於 KeyKeyWin 偏好設定自訂） |
| `?` / `*` | 組字期間可使用 KeyKeyWin 萬用字元查詢不確定的字母 |
| `Ctrl + \` | 於 `新耶魯` 與其他已啟用的 KeyKeyWin 輸入法之間快速切換 |

### 為何必須配合 KeyKeyWin（而非系統內建靜態碼表載入器）？

- **多習慣碼表必須搭配動態詞頻學習：** 由於 `NewYale.cin` 刻意把重疊的香港拼法習慣匯聚於同一組純英文字母鍵（如 `kwan`、`pak`、`chi`、`chun`），系統內建的靜態 `.cin` 載入器（例如 macOS 內建匯入或 Windows Table Text Service）無法記住個人選字偏好。配合 **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** 的本機離線 SQLite WAL 動態詞頻學習（`use_dynamic_frequency = true`），你常用的候選字會自動升上第 1 位。
- **零數字鍵衝突與即時組字：** KeyKeyWin 原生完整支援 `%auto_compose true`、`%selkey 1234567890` 與純 `a..z` `%keyname`，毋須聲調數字或 `%endkey` 變通設定。

---

## 雙層音韻合成與四層零交錯排序

```mermaid
flowchart LR
  S["SHA-256 鎖定寬鬆語料 (yuetyam CC0 + CanCLID CC-BY-4.0)"]:::step --> H["香港字頻衛生與口語讀音保護"]:::step
  H --> LA["Layer A：單步口語懶音 (聲母與韻尾)"]:::step
  LA --> LB["Layer B：六大獨立轉寫器 (耶魯 · 劉錫祥 · 1888–1947 港式 · 教院 · 廣東 · 粵拼)"]:::step
  LB --> T["四層零交錯排序 (Tier 0 港式/耶魯 -> Tier 1 粵拼 -> Tier 2/3 罕見字)"]:::step
  T --> OUT["NewYale.cin (2,380 鍵 · 27,050 字 · 170,973 組配對)"]:::out

  classDef step fill:#FFFFFF,stroke:#2563EB,stroke-width:1.5px,color:#111827;
  classDef out fill:#F0FDF4,stroke:#15803D,stroke-width:2px,color:#111827;
```

`build_newyale_cin.py` 摒棄零散硬編碼字詞補丁或無節制笛卡兒乘積，透過確定性音韻合成管線將總配對數穩健控制在 KeyKeyWin `250,000` 上限之內（現為 `170,973` 組）。

### 1. Layer A 與 Layer B 分離架構（受控擴展）
- **Layer A — 單步口語讀音變化（`懶音`，絕不連鎖）：**
  - *雙向聲母合併*（基礎扣分 `-0.60`）單步展開至**全部** Layer B 轉寫器：`m ↔ ng`（排除 `hm`/`hng`）、`n- ↔ l-`、`a`/`o`/`e` 前 `ng- ↔ ∅-`，以及 `o` 前 `gw- ↔ g-`／`kw- ↔ k-`。
  - *雙向韻尾合併*（扣分 `-0.85`）僅單步展開至**非粵拼主鍵（`0.0` 偏移）**（`-ng ↔ -n` 與 `-k ↔ -t`），流暢支援香港口語習慣（`saan` 生、`han` 恒、`min` 明、`sin` 成、`sit` 識、`dat` 得）而不致膨脹組合。
- **Layer B — 六大獨立音韻轉寫器與純流派合體字：**
  - 每個讀音各自獨立渲染為耶魯、劉錫祥、香港傳統／英式習慣、教院（非 `j*`）、廣東／普通話影響拼法，以及置於專屬低優先層的 LSHK 粵拼與教院學術 `j*`。
  - 單字多音節合體字（`呎`、`吋`、`嗧`、`瓩`）僅在同流派內作有限組合，不會跨流派混拼；純粵拼合體字亦歸入低優先粵拼層。

### 2. 明確四層 `(tier, score)` 排序（零交錯保證）
每組 `(key, char)` 候選均以顯式 `(tier, score)` 元組排序（`tier` 愈小愈前；同層內依未壓縮實證詞頻 `score`、YuetYam 排名及 Unicode 碼位決勝）：

| 層級 | 涵蓋對象 | 排序保證 |
| :---: | :--- | :--- |
| **`0`** | 非粵拼 BMP 常用字與香港 HKSCS（耶魯、劉錫祥、傳統香港拼法、教院非 `j*`、廣東習慣、Layer A `懶音`） | 在所有共用拼鍵上永遠佔據第 1 頁及所有優先 BMP 位置 |
| **`1`** | LSHK 粵拼、教院學術 `j- = /j/` 及純粵拼合體字（BMP 與 HKSCS） | 嚴格排在所有 `tier 0` BMP 字之後且零交錯；在無衝突純粵拼鍵（`zi`、`zeon`、`heoi`、`caang`、`ceng`、`cong`）完整保留自然第 1 頁次序 |
| **`2`** | 非粵拼之非 HKSCS 罕見平面字（CJK 擴展 A 及第二平面以上非常用字） | 全表 `2,380` 個拼鍵均嚴格置於 BMP／HKSCS 之後（`0` 宗倒掛） |
| **`3`** | 粵拼／學術 `j-` 之非 HKSCS 罕見平面字 | 嚴格置於 `tier 2` 罕見字之後，零交錯 |

全數 **15 個衝突 `j-` 鍵**（`ji`、`jau`、`jan`、`jat`、`jiu`、`je`、`jyu`、`jyun`、`jyut`、`joeng`、`joek`、`jing`、`jin`、`jung`、`juk`）皆保證耶魯與香港日常 BMP 字全數領先粵拼 BMP 字。其中 `14` 個 `tier 0` 不足 `256` 字的衝突鍵上，置底粵拼常用字仍處於 KeyKeyWin 256 字 `Space` 翻頁視窗內；至於 `ji` 鍵，全部 `274` 個合法非粵拼 `zi` BMP 字排於 `依`（`#275`）之前，而 `依` 在 `yi` 與 `yee` 則穩居 `#1`。

### 3. 完全等效鍵與香港字頻衛生機制
- **等效鍵組統一（`EQUIVALENT_KEY_GROUPS`）：** 對 `ngo`、`or`、`ngoh`、`ngor`、`oh` 取最佳 `(tier, score)` 聯集，確保五鍵回傳完全相同的 `156` 個候選字及順位。
- **剔除 `0%` 幽靈讀音：** 排除 Rime 標註 `0%` 權重的極罕見讀音，除非同時獲 YuetYam 高頻字頭（`SingleRank < 15,000`）或基本粵語字集證實。
- **口語常用讀音保護：** 具實證高頻口語支持（`SingleRank < 15,000`、見於 `>= 20` 條 YuetYam 詞條且屬 CanCLID `>= 5%` 活躍口語層，如 `撐 caang`、`聲`/`醒 seng`、`請 ceng`、`驚 geng`、`命 meng`）保留完整實證詞頻排名；純 Rime 而零 YuetYam 紀錄之 BMP 字則封頂於 `-7.40`。
- **構詞語素保底：** 於 `>= 25` 條 YuetYam 詞條出現的構詞字（如 `什麼`/`甚麼`/`這麼` 中的 `麼`）設 `-6.58` 保底，使 `麼` 在 `moh` 穩居 `#5` 並領先冷僻字 `仫`/`耱`。
- **香港標準字形提升與本字規範：** 香港日常通行字形（`床`、`群`、`撐`）先繼承異體字（`牀`、`羣`、`撑`）的語料權重再將異體字壓低 `-1.25`；同為通行寫法的 `恆`/`恒` 差距控制在 `0.05` 內並列 `hang` 第 1 頁；單碼位本字正規化將古體字乾淨歸併（`為`/`偽`/`眾`/`呃`/`掂`），並拒絕所有私用區碼位。

---

## 歷史音韻考證、淨室研發與授權防火牆

### 兩大歷史支系整合與學術文獻引用

系統性整合香港兩大歷史傳教士粵語羅馬化支系——**歐陸元音去重音支系**（*Eitel* 1877；*Dyer Ball* 1883/1888，去除尖音符後形成 `á`/`a → a`、`ó`/`o → o`、`ú`/`u → u`）與**英語雙字母支系**（*1888《標準羅馬字》* / *Chalmers* 1859–1870；*Meyer–Wempe* 1935/1947，保留長短 `aa`/`a`、`oh`/`o`、`oo/ooi/oon/oot`、`oeh`、舌根／喉音 `-om`/`-op` 及省寫 `j-`/`w-`）——連同二十世紀中期香港人名地名元音規則（`-un/-ut`、`-en`、`-eng`、`-ick`、`-eah`）與四層零交錯排序架構，均屬 **Keith Li 之原創歷史音韻考證與淨室工程成果（`Copyright (c) 2026 Keith Li`）**。

`build_newyale_cin.py` 內全部音韻轉寫器皆 **100% 淨室編寫**，僅將不受版權限制的語音對應規律套用於下方兩份經 SHA-256 驗證之寬鬆授權讀音語料，絕無抄錄或匯入任何外部羅馬字對照表、人名清單或第三方 `.cin` 檔案。音韻方法論參考下列歷史原著與香港學術研究：

- **十九至二十世紀中葉歷史原著：**
  - John Chalmers（湛約翰，1859 / 1870），*An English and Cantonese Pocket-Dictionary*，以及 **1888 *Standard Romanization*（標準羅馬字）**傳教士方案（收錄於 Roy T. Cowles，1914，*A Pocket Dictionary of Cantonese*）。
  - Ernst Johann Eitel（歐德理，1877），*A Chinese Dictionary in the Cantonese Dialect*（香港：Lane, Crawford & Co.）。
  - James Dyer Ball（波乃耶，1883；1888 年第二版），*Cantonese Made Easy*（香港：China Mail Office）。
  - Bernard F. Meyer & Theodore F. Wempe（1935；1947 年第三版），*The Student's Cantonese-English Dictionary*（香港 / 紐約 Maryknoll）。
  - Sidney Lau（劉錫祥，1977），*A Practical Cantonese-English Dictionary*（香港）。
- **香港中文大學與香港教育大學同行評審歷史語言學研究：**
  - Shin Kataoka（片岡新）& Cream Lee（李燕萍）（2008），*"A System without a System: Cantonese Romanization Used in Hong Kong Place and Personal Names"*，*Hong Kong Journal of Applied Linguistics* 11(1): 79–98。
  - Shin Kataoka（片岡新）（2014），*〈「香港政府粵語拼音」：一個亂中有序的系統〉*，《中國語文通訊》93(1): 9–25，香港中文大學中國文化研究所吳多泰中國語文研究中心；以及片岡新（2022）有關歐德理（1877）與波乃耶（1883–1907）之中大歷史傳教士粵語專書。
  - Cheng Siu-pong（鄭兆邦）（2014），*〈港澳兩地的政府粵語拼音〉*，《中國語文通訊》93(1): 27–38，香港中文大學。
  - 香港教育大學（EduHK）語文教育中心（Centre for Language in Education），*Comparative Chart of Three Romanization Systems (Yale, Sidney Lau, Meyer–Wempe)*。

### 經審查之寬鬆開源語料（SHA-256 鎖定）
`build_newyale_cin.py` 實施嚴格的寬鬆授權防火牆，僅下載 **2 份鎖定精確 40 位元 Git Commit SHA 及 64 位元 SHA-256 摘要的純文字語料**：

| 上游來源 | 檔案 / 範圍 | 鎖定 Commit / SHA-256 | 授權 | 於 `NewYale.cin` 之用途 |
| :--- | :--- | :--- | :---: | :--- |
| `yuetyam/jyutping` | `Modules/Preparing/Sources/Preparing/Resources/jyutping.txt` | `d9bcc17fa49ae3398b68cae81e2188d568f7c614` (`30d6722f0c4ba651e3d9cc0ac19bb9f60d7f1b6badc8cbbdfbe5b0449a32915a`) | `CC0-1.0` | 分讀音粵語字頻排序、口語詞條實證與構詞語素統計 |
| `rime/rime-cantonese` (CanCLID) | `jyut6ping3.chars.dict.yaml` | `259f0e48bba840c3a2e0d117539e96937f3d89bc` (`9b053a594c80eae76545bcdd83239884a49b1ba48b89ca0ab9e8daac79f33013`) | `CC-BY-4.0` | 單字粵語讀音、聲調、活躍口語權重與單字多音節合體字（CanCLID 與 Rime Cantonese 貢獻者；不代表任何背書） |
| `keithligh/KeyKeyWin` | `EngineRust/src/bin/cooker.rs` 字形衛生常數 | `Copyright (c) 2026 KeyKeyWin Contributors` | `MIT` | 改編自 KeyKeyWin 之香港基礎字集與本字衛生常數（`ESSENTIAL_CANTO_CHARS`、`COMMON_HK_HKSCS_CHARS`、`ARCHAIC_TO_STANDARD`、`YUETYAM_BENZI_NORMALIZATION`） |

完整歸屬聲明、SHA-256 校驗值及防火牆排除清單請參閱 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) 與嵌入於 `NewYale.cin` 檔頭的 `#` 註解。

---

## 可重現建置、驗證與檔案結構

### 執行環境需求
- **Python 3.8+**，純標準函式庫運行（**零 `pip` 套件**、零第三方相依）。
- `build_newyale_cin.py` 會自動載入環境中的 `SSL_CERT_FILE`、`CURL_CA_BUNDLE` 或 `GIT_SSL_CAINFO` 至 `ssl.create_default_context()`，並對每份下載檔案執行嚴格 64 位元 SHA-256 校驗。

### 建置、位元組校驗與自動化測試

```powershell
# 1. 下載語料（快取於 .cache/corpus/）、SHA-256 驗證並確定性生成 NewYale.cin
python build_newyale_cin.py

# 2. 逐位元組驗證磁碟上之 NewYale.cin 與全新記憶體重建結果完全一致
python build_newyale_cin.py --verify

# 3. 執行 10 項自動化單元測試（授權防火牆與作者署名、KeyKeyWin .cin 規格、
#    ngo/or/ngoh 等效鍵、七大基準字、六大習慣與懶音、字形衛生、口語與香港變體排名、
#    四層粵拼置底、1888/1947 歷史規則，以及雙語 README／標準徽章、圖示、Mermaid 與 CTA 完整性）
python -m unittest discover -s tests -v
```

### 檔案結構

```text
NewYale/
├── NewYale.cin                 # 確定性生成之 KeyKeyWin 專用 UTF-8（無 BOM）LF 碼表
├── build_newyale_cin.py        # 淨室 Python 3.8+ 零依賴建置與 --verify 校驗工具
├── docs/
│   └── assets/                 # 簡約標題圖示 (logo.png) 與 20px 標準扁平 GitHub 徽章
├── tests/
│   └── test_newyale_cin.py     # 授權防火牆、KeyKeyWin .cin 規格、排序與 README／素材測試
├── THIRD_PARTY_NOTICES.md      # 完整第三方授權聲明、SHA-256 鎖定值與防火牆範圍
├── LICENSE                     # MIT 開源授權條款
├── README.md                   # English documentation
└── README.zh-HK.md             # 繁體中文（香港）說明文件
```

---

## Star 支持與版本追蹤

[![按 Star 支持專案](docs/assets/badge-star-zh.svg)](https://github.com/keithligh/NewYale)
[![追蹤新版本發佈](docs/assets/badge-watch-zh.svg)](https://github.com/keithligh/NewYale/releases)
[![對應引擎: KeyKeyWin .cin](docs/assets/badge-sister-zh.svg)](https://github.com/keithligh/KeyKeyWin)

如果 **「新耶魯 `NewYale`」** 讓你終於可以用自己最順手的香港拼法流暢打粵語，而毋須硬背全新學術方案：

- **請在 [keithligh/NewYale](https://github.com/keithligh/NewYale) 右上角點按 Star** —— 每一顆星都能幫助更多香港及海外粵語用家發現這套淨室開源碼表。
- **同時歡迎點按 Star 支持姊妹引擎 [KeyKeyWin](https://github.com/keithligh/KeyKeyWin)**，推動 Windows 11 上兼備離線動態詞頻學習的粵語與繁體中文輸入體驗。
- **追蹤 [Releases](https://github.com/keithligh/NewYale/releases)**（或點按 **Watch → Custom → Releases**），即時收到音韻規則擴充或 `NewYale.cin` 新版本發佈通知。
- **歡迎提交 Issue 補充日常香港拼法：** 附上目標漢字、你最直覺輸入的拼法以及日常用例，讓碼表持續完善。

---

## 作者

新耶魯（`NewYale`）created by **Keith Li**（由 **Keith Li** 創立及研發），歡迎追蹤 [LinkedIn](https://www.linkedin.com/in/keithlihk/) 或瀏覽 [keithli.com](https://keithli.com)。

`NewYale` 與姊妹專案 **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** 同樣開源分享，期望讓香港及世界各地的粵語用家自在書寫屬於自己的語言。歡迎研究、衍生或 Fork 本專案；亦請保留上述作者署名以及 [LICENSE](LICENSE) 與 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) 內的授權聲明。

---

## 開源授權

- **生成程式、淨室音韻轉寫規則與測試套件：** **[MIT License](LICENSE)**（基礎香港字形衛生常數改編自 `keithligh/KeyKeyWin`，MIT，`Copyright (c) 2026 KeyKeyWin Contributors`）。
- **生成之碼表（`NewYale.cin`）：** 屬 **CC-BY-4.0 改作素材（Adapted Material）**，其原創編纂採用 MIT 授權；下游再散佈 `NewYale.cin` 時須遵守 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) 及 `NewYale.cin` 檔頭 `#` 註解內載明之 **CC-BY-4.0** 姓名標示條款。
