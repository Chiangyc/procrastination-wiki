# 頁面範本

每種頁面的 frontmatter 和段落結構。段落可以視內容增減，但 frontmatter 必填欄位不能少。
標 `（選填）` 的段落沒有內容時可以刪掉。

## 共通 frontmatter

```yaml
---
title: 中文標題
aliases: [中文名稱, 英文名稱或縮寫]
type: concept        # source / concept / topic / strategy / debate / myth / query / meta
tags: [標籤]
sources: [raw/ 的實際檔名.pdf]
updated: YYYY-MM-DD
---
```

建議的 tags：`是什麼`、`為什麼拖延`、`影響`、`怎麼改善`、`理論`、`測量`、`健康`、`學業`、`介入`。新增 tag 時先沿用現有的。

---

## source：來源摘要頁

檔名：`作者-年份.md`，例如 `steel-2007.md`、`rozental-et-al-2018.md`、`rozental-carlbring-2014.md`。

```markdown
---
title: Steel (2007)：拖延的本質
aliases: [Steel 2007, The Nature of Procrastination]
type: source
tags: [統合分析, 理論]
sources: [raw/ 的實際檔名.pdf]
cite: "Steel, 2007"
empirical: true
updated: YYYY-MM-DD
---

# Steel (2007)：拖延的本質

## 書目
APA 第 7 版完整書目。

## 研究類型
統合分析／追蹤研究／實驗／系統性回顧／理論文章／敘述性回顧／通俗文章。
另附一句說明這篇屬於 `empirical: true` 或 `false` 的理由。

## 方法與樣本
研究設計、樣本數、樣本特性（例如國家、是否為大學生）、測量工具。都附出處。

## 主要發現
- 每個發現一行，附證據標記、研究設計標記、出處和原句。

## 限制
- 作者自己承認的限制（附出處）
- 研究設計本身的限制，例如「只能證明相關」「樣本只有瑞典大學生」
- **作者對限制有回應或反駁時，要一併寫出**，放在該限制下一層，寫成「作者的回應：……」並附出處和原句。不能只寫限制、不寫作者的回應，以免讀者以為限制比作者評估的更嚴重。

## 相關頁面
- [[concept-slug|中文名]]
```

---

## concept：概念頁

```markdown
---
title: 時間動機理論
aliases: [時間動機理論, Temporal Motivation Theory, TMT]
type: concept
...
---

# 時間動機理論

> **白話摘要**：……

## 定義與主張
## 證據
## 限制或批評（選填）
## 教學例子（選填）
> 💡[教學用例子，非研究內容]
> ……
## 相關頁面
```

---

## topic：主題頁

全 wiki 只有 4 頁：

| 檔名 | 標題 |
|---|---|
| `what-is-procrastination.md` | 拖延是什麼 |
| `why-we-procrastinate.md` | 為什麼會拖延 |
| `consequences-of-procrastination.md` | 拖延有什麼影響 |
| `improving-procrastination.md` | 可以怎麼改善 |

```markdown
# 為什麼會拖延

> **白話摘要**：……

## 概覽
用幾句串連的文字說明這個主題包含哪些面向，每個面向連到概念頁。不重複寫概念頁的內容。

## 相關概念
- [[concept-slug|中文名]]：一句話說明它回答了什麼問題

## 相關爭議和迷思
## 主要來源
```

主題頁裡如果寫了說法，一樣要遵守出處和標記規則。盡量用連結取代說法。

---

## strategy：策略頁

```markdown
---
type: strategy
...
---

# 策略名稱

> **白話摘要**：……

## 做法
這個策略具體是什麼。

## 證據
- 證據強度：🟢／🟡／⚪／🔴，附出處
- 效果大小：照原文抄，附原句；白話說明照 `docs/citation-and-tags.md` §4
- 研究對象：例如大學生、成人、線上介入

## 限制
不寫成保證有效。寫出適用範圍、效果有多不確定。

## 相關頁面
```

資料太少的策略可以合併成一頁，例如 `other-strategies.md`，每個策略一個小節，各自標證據強度。

---

## debate：爭議比較頁

檔名：`a-vs-b.md`，例如 `tmt-vs-mood-regulation.md`。

```markdown
# 時間動機說 vs 情緒調節說

## 爭議是什麼
一兩句中立的描述。

**性質**：必須寫明是哪一種：
- **直接爭論**：其中一篇明確回應或批評另一篇（附出處）。
- **本 wiki 的比較**：兩篇沒有互相回應，差異是本 wiki 並列整理出來的。要寫明「兩篇作者之間沒有直接爭論」。

## 說法 A：……
- 主張，附出處和標記

## 說法 B：……
- 主張，附出處和標記

## 共同點和差異
只能整理兩邊都有出處的內容。**不選邊，不下結論。**

## 相關頁面
```

---

## myth：常見迷思頁

```markdown
# 迷思：拖延就是懶

## 迷思
> 迷思：完美主義是拖延的元兇。

被駁斥的說法一律放在 `> 迷思：` 區塊（見 `docs/citation-and-tags.md` §6）。如果出自 raw/，在區塊裡標 `🔴[通俗說法]` 並附出處。

## 研究怎麼說
附出處和標記。

## 小結
只能改寫上面已有的內容。

## 相關頁面
```

---

## query：問答存檔

檔名：`query-YYYYMMDD-簡短主題.md`。

```markdown
---
type: query
question: 使用者的原始問題
...
---

# 問題標題

> 本頁是衍生整理，不能當作出處引用。

## 回答
每個說法都附標記和出處，並連回來源頁或概念頁。
```

---

## meta：index.md、log.md、glossary.md

frontmatter 只需要：`title`、`type: meta`、`updated`。lint 對 meta 頁放寬檢查，見 `docs/lint-spec.md`。

`glossary.md` 用表格：

| 中文 | 英文 | 說明 | 首次出現頁面 |
|---|---|---|---|
