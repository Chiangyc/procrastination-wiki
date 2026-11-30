# AGENTS.md：拖延研究 LLM Wiki

本檔是維護這個 wiki 的**核心規則**。細節規格在 `docs/`，執行對應操作前必須先讀相關文件。
本檔與 `docs/` 衝突時，以本檔為準；任何規則修改都由使用者決定。

## 1. 目的

- 本 wiki 是「拖延（procrastination）」研究的知識庫，依 Karpathy 的 LLM Wiki 構想維護：agent 讀 `raw/` 的原始資料，整理成互相連結的 Markdown 頁面。
- 最終用途：製作**教學型 HTML 簡報**，對象是**不熟心理學的大學生**，回答四大問題：拖延是什麼、為什麼會拖延、有什麼影響、可以怎麼改善。
- wiki 只負責「知識」。簡報要選哪些重點、怎麼排，**不屬於 wiki**，不要在頁面裡寫簡報建議。
- 優先順序：**可追溯 > 正確 > 易懂**。寧可少寫，也不寫無法追溯到 `raw/` 的說法。

## 2. 絕對規則

1. **`raw/` 唯讀。** 永遠不能修改、改名、移動或刪除 `raw/` 裡的任何檔案，檔名由使用者自己改。
2. **每個重點說法都必須能追溯到 `raw/` 的某個檔案的某一頁。** 不可以用自己的背景知識補充內容。
3. **不可以自己換算或計算數字。** 效果量、百分比、樣本數一律照原文抄。
4. **相關不是因果。** 相關研究和縱貫研究都不能寫成「導致、造成、使得、引起」。
   - ✗ 拖延導致生病
   - ✓ 拖延和之後較差的健康有關
5. **`query` 頁不能當作出處。** 出處一律追溯到來源頁和 `raw/`。
6. **一次只 ingest 一篇。** 做完就停下來，等使用者 git commit。
7. **lint 只列報告，不直接修。**

## 3. 資料夾結構

```
AGENTS.md            本檔（核心規則）
docs/                細節規格
raw/                 原始資料（唯讀）
wiki/
  index.md           總目錄（type: meta）
  log.md             ingest 和修改紀錄（type: meta）
  glossary.md        術語對照表（type: meta）
  sources/           來源摘要頁（type: source）
  concepts/          概念頁（type: concept）
  topics/            主題頁（type: topic）
  strategies/        策略頁（type: strategy）
  debates/           爭議比較頁（type: debate）
  myths/             常見迷思頁（type: myth）
  queries/           存檔的問答（type: query）
scripts/lint.py      腳本檢查（第 1 篇 ingest 完、格式定下來後才寫）
lint-report.md       lint 報告（lint 時產生）
```

## 4. 語言

- 內容用**繁體中文**。專有名詞**第一次出現**時附英文原文，例如：時間動機理論（Temporal Motivation Theory）。
- 譯名以 `wiki/glossary.md` 為準，全 wiki 統一。遇到新術語，先加進術語對照表再使用。
- 英文原句摘錄一律保留英文原文。需要時可以另外附中文意譯，但要標明「意譯」，而且意譯不能放在引號裡冒充原句。

## 5. 出處格式（詳見 `docs/citation-and-tags.md`）

- 一般重點：`(Steel, 2007, PDF p. 8)`，並在該頁 `sources:` 列出 raw/ 檔名。
- **頁碼一律用 raw/ 檔案本身的 PDF 頁碼**：從 PDF 第 1 頁開始算，封面和存放頁也算在內。**不使用、也不推算期刊頁碼。**
- 以下說法除了頁碼，還要附**一句**英文原句，用引號括起來：**數字和統計結果、核心結論、因果或相關的說法**。
  - 範例：`(Steel, 2007, PDF p. 8) "原句"`
  - 原句必須是**連續的原文**，不能用「...」或「…」省略中間的部分，也不能整段照抄。
- 沒有頁碼的來源（網頁）：用段落標題或小節名稱定位，例如 `(Urban, 2013, §"The Instant Gratification Monkey")`。
- 引用鍵（作者, 年份）必須和來源頁 frontmatter 的 `cite` 完全一致。

## 6. 標記系統（格式固定，必須同時有 emoji 和文字）

**證據強度**：

| 標記 | 意思 |
|---|---|
| `🟢[統合分析]` | 統合分析（meta-analysis）的結果 |
| `🟡[單一研究]` | 單一實證研究的結果 |
| `⚪[理論推論]` | 理論主張、作者推論或敘述性回顧，沒有直接的實證結果 |
| `🔴[通俗說法]` | 通俗文章、比喻、一般說法 |

**研究設計**：`(相關)`、`(縱貫相關)`、`(實驗)`

**什麼時候一定要標**（lint 用程式檢查）：

- 凡是有 `(作者, 年份` 引用的**那一行**，都必須有一個證據強度標記。
- 證據強度看**這一句話本身**，不看論文類型。例如 Steel (2007) 的時間動機理論主張標 `⚪[理論推論]`，統合分析結果標 `🟢[統合分析] (相關)`。
- 標 🟢 或 🟡 的行**必須有**研究設計標記；標 ⚪ 或 🔴 的行**不可以有**研究設計標記。
- 只有 `empirical: true` 的來源可以被標 🟢 或 🟡。
- 縱貫研究標 `(縱貫相關)`，仍然不能寫成因果。

**效果量**：

- 照原文抄，連同頁碼和原句。
- 白話解釋（例如「小幅效果」）**優先使用原文作者的說法**。原文沒寫，才依 Cohen 慣例判斷，並標註「依慣例判斷」。

## 7. 白話摘要和教學例子

- **白話摘要**：概念頁和主題頁開頭放 2–3 句，用大學生聽得懂的話寫。只能**改寫該頁已有的內容**，不能加新說法。寫到數字就必須附出處。
- **💡 教學例子**：agent 自己編寫的例子，放在獨立區塊，第一行寫 `💡[教學用例子，非研究內容]`。
  - 只能是情境描述，**不能出現數字、研究結論或引用**。
- **出自 raw/ 的比喻**（例如 Wait But Why 的即時滿足猴子）不算 💡，要照一般規則標 `🔴[通俗說法]` 並附出處。
- 🔴 通俗說法只能用來幫助理解，**不能當作證據**支持任何結論。

## 8. 頁面類型（範本見 `docs/page-templates.md`）

| type | 內容與規則 |
|---|---|
| `source` | 每篇 raw/ 一頁：書目、研究類型、方法、樣本、主要發現、**限制**（例如「只能證明相關」） |
| `concept` | 概念或理論，例如拖延的定義、時間動機理論、情緒調節觀點 |
| `topic` | 四大問題各一頁。**只負責整合**：串連概念頁、策略頁和來源頁，不重複寫一樣的內容 |
| `strategy` | 每個改善方法一頁，標出證據強度和效果大小，不寫成保證有效。資料太少的方法可以合併成一頁 |
| `debate` | 兩派說法並列、各自標出處，**不選邊** |
| `myth` | 迷思、研究怎麼說、出處 |
| `query` | 使用者決定存下的問答，屬於衍生整理 |
| `meta` | `index.md`、`log.md`、`glossary.md`，lint 對它們放寬檢查 |

不建人物頁。

## 9. 命名、連結與 frontmatter

- 檔名用**英文 kebab-case**，例如 `temporal-motivation-theory.md`。
- 檔名在**整個 wiki 裡不能重複**，即使在不同資料夾也一樣。
- H1 和 frontmatter 的 `title` 用中文，`aliases` 放中文名稱（也可以加英文縮寫）。
- 連結用 Obsidian 格式，並加上中文顯示名稱：`[[temporal-motivation-theory|時間動機理論]]`。
- 每頁 frontmatter 至少要有以下欄位：

```yaml
title: 時間動機理論
aliases: [時間動機理論, TMT]
type: concept        # source / concept / topic / strategy / debate / myth / query / meta
tags: [理論, 為什麼拖延]
sources: [2007-steel-nature-of-procrastination.pdf]
updated: 2026-11-30
```

- 來源頁另外必填兩個欄位：
  - `cite`：引用鍵，例如 `"Steel, 2007"`、`"Rozental et al., 2018"`
  - `empirical`：`true` 或 `false`。統合分析、追蹤研究、實驗算 `true`；理論文章、敘述性回顧、通俗文章算 `false`
- `sources:` 一律寫 raw/ **當下的實際檔名**。
- 建議命名格式是 `年份-作者-簡短標題.pdf`，由使用者自己改名。

## 10. 操作入口

| 操作 | 觸發 | 規格 |
|---|---|---|
| **Ingest** | 使用者指定要讀哪一篇 raw/ 資料 | `docs/ingest.md` |
| **Query** | 使用者提問 | `docs/query.md` |
| **Lint** | 使用者喊 lint | `docs/lint-spec.md` |

Ingest 重點：

- 第 1、2 篇**互動進行**：先報告重點，使用者確認後才寫進 wiki。
- 第 3 篇起**自動進行**：寫完給使用者摘要和改動清單。
- 每篇做完都要更新 `index.md`、`glossary.md` 和 `log.md`，然後停下來等使用者 commit。
- 新資料和舊說法衝突時：不刪除舊說法，兩邊並列，並更新爭議比較頁。
- 新資料補充或支持舊說法時：直接加進對應頁面，附上新出處。

## 11. 規劃中的 ingest 順序

| # | 來源 | 研究類型 |
|---|---|---|
| 1 | Steel (2007), *Psychological Bulletin* | 統合分析加理論回顧 |
| 2 | Sirois & Pychyl (2013), *Social and Personality Psychology Compass* | 理論文章，已接受版本 |
| 3 | Johansson et al. (2023), *JAMA Network Open* | 追蹤研究 |
| 4 | Rozental et al. (2018), *Frontiers in Psychology* | 系統性回顧加統合分析 |
| 5 | Rozental & Carlbring (2014), *Psychology* | 敘述性回顧 |
| 6 | Wait But Why（尚未放進 raw/） | 通俗文章 |

開始 ingest 前，使用者會先把 raw/ 的檔案改名並 commit，然後通知 agent。
