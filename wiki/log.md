---
title: 修改紀錄
type: meta
updated: 2026-11-30
---

# 修改紀錄

> 新的紀錄加在最上面。格式見 `docs/ingest.md` §6。

## 2026-11-30 edit | 依 AI 審查修正 Sirois & Pychyl (2013) 相關頁面，並更新規則

- 依據：`lint-report.md` 的「🧑‍⚖️ AI 審查」Sirois & Pychyl (2013) 段落（15 個內容問題），由使用者決定處理方式
- 說話者：3 處「厭惡的任務引起焦慮和擔心…」改成「作者轉述 Tice & Bratslavsky (2000) 的論點」，加上 `［轉述：Tice & Bratslavsky 2000］`：[[mood-regulation-perspective|情緒調節觀點]]、[[myth-anxious-personality|迷思：容易焦慮的人才會拖延]]、[[tmt-vs-mood-regulation|時間動機說與情緒調節說的比較]]
- 比較頁：標題由「時間動機說 vs 情緒調節說」改成「時間動機說與情緒調節說的比較」（檔名不變，所有連結的顯示名稱已更新）；開頭寫明這是本 wiki 的比較，Sirois & Pychyl 全文沒有提到 TMT，兩篇作者沒有直接爭論；第 1 點改成「解釋的重點」；Steel p. 17 的翻譯補上「雖然可能有關聯」
- 焦慮迷思頁和比較頁：補上 p. 15「負面情緒可能不是唯一動機」，以及失去做事樂趣的發現（未發表，簡報不使用）
- 健康模型頁：寫明引用的追蹤研究都沒有正式發表（一篇 in revision、一篇是研討會論文），註明簡報不可宣稱有追蹤研究支持；[[procrastination-outcomes|拖延的影響：表現、健康與情緒]] 和來源頁也加上同樣的提醒
- 單一研究與過度推論：情緒調節觀點頁（「之後更難受」只依據一項研究、反事實思考研究用的是假想情境、「助長之後的拖延」改成作者推論、「原因是」改成「可以用…來解釋」）；[[other-strategies|其他改善策略]]（拆成兩行，第二行改成「作者引用一項研究…可能減少拖延」）；[[present-and-future-self|現在的自己與未來的自己]]（摘要寫明兩項研究）；來源頁的健康模型改成「模型主張」並附出處
- 主題頁：[[why-we-procrastinate|為什麼會拖延]]（補上負面情緒可能不是唯一動機）、[[what-is-procrastination|拖延是什麼]]（「研究者把它視為」、刪掉「什麼都不做」）、[[consequences-of-procrastination|拖延有什麼影響]]（補上主要來源）、[[improving-procrastination|可以怎麼改善]]（補上比較頁連結）
- 規則更新：
  - `docs/citation-and-tags.md` §1.2c：新增說話者規則，轉述別人的論點寫成「作者轉述 X 的論點」並加 `［轉述：作者 年份］`；「作者主張」只用在作者自己的論點
  - `docs/ingest.md`：ingest 報告的每一條說法都要標出說話者
  - `docs/page-templates.md`：爭議頁要寫明是直接爭論還是本 wiki 的比較
  - `docs/lint-spec.md` #15 和 `scripts/lint.py`：`［轉述：…］` 和 `［原始研究：…］` 一樣不算引用鍵；出處後面可以連續有多個全形方括號標註
- 原因：AI 審查發現把別人的論點寫成作者主張、把 wiki 自己的比較寫成作者之間的爭論，所以把說話者的判斷往前移到 ingest 階段

## 2026-11-30 ingest | Sirois & Pychyl (2013)

- 來源：`2013-sirois-pychyl-mood-regulation.pdf`
- 模式：互動（第 2 篇）
- 新增：
  - 來源：[[sirois-pychyl-2013|Sirois & Pychyl (2013)]]
  - 概念：[[mood-regulation-perspective|情緒調節觀點]]、[[present-and-future-self|現在的自己與未來的自己]]、[[procrastination-health-model|拖延—健康模型]]
  - 爭議：[[tmt-vs-mood-regulation|時間動機說與情緒調節說的比較]]
- 修改：
  - [[procrastination-definition|拖延的定義]]：加入 Sirois & Pychyl 沿用 Steel 定義（支持）
  - [[task-aversiveness|任務厭惡]]：加入情緒調節觀點的解釋、任務厭惡隨目標階段變化（補充）
  - [[intention-action-gap|意圖—行動落差]]：加入 Dewitte & Schouwenburg 的研究（支持）
  - [[procrastination-outcomes|拖延的影響：表現、健康與情緒]]：加入健康行為、心理健康、情緒調節觀點的說法；情緒一節分成兩篇來源並列（補充、衝突）
  - [[myth-anxious-personality|迷思：容易焦慮的人才會拖延]]：加入「任務引起的焦慮」另一種觀點，連到爭議頁（衝突）
  - [[myth-work-better-under-pressure|迷思：我在壓力下表現比較好]]：加入「喚起觀點沒有根據」（支持）
  - [[other-strategies|其他改善策略]]：新增「減少對過去拖延的負面情緒」（⚪）、「結構化拖延」（🔴）兩節
  - [[temporal-motivation-theory|時間動機理論]]：相關頁面連到爭議頁
  - 四個主題頁：白話摘要、概覽和主要來源
  - `index.md`（加入 5 頁）、`glossary.md`（加入 18 個術語）
- 衝突：Steel (2007) 和 Sirois & Pychyl (2013) 在「用什麼解釋拖延」「焦慮的角色」「情緒證據有多明確」三點說法不同，兩邊並列於 [[tmt-vs-mood-regulation|時間動機說與情緒調節說的比較]]，不選邊。
- 原因：第 2 篇互動式 ingest。重點報告和白話摘要草稿經使用者兩輪修正後寫入。來源是理論文章（`empirical: false`），所有說法標 ⚪ 或 🔴；未發表研究的數字標「簡報不使用」。

## 2026-11-30 edit | 依 AI 審查修正 Steel (2007) 相關頁面，並更新規則

- 依據：`lint-report.md` 的「🧑‍⚖️ AI 審查」（25 個內容問題），由使用者決定處理方式
- 改名：`myth-anxiety-causes-procrastination` → [[myth-anxious-personality|迷思：容易焦慮的人才會拖延]]。重寫迷思，把焦慮性格（神經質，弱相關）和任務讓人焦慮（任務厭惡，r̄ = .40）分開說明，並補上害怕失敗（Table 3，r̄ = .18）。所有連結已更新，包括本檔較早紀錄裡的連結
- 修改：
  - 迷思：[[myth-perfectionism|迷思：完美主義是拖延的元兇]]（「延後完成而非開始」改成 Steel 轉述審稿人的看法；拿掉粗體並註明 −.03）、[[myth-work-better-under-pressure|迷思：我在壓力下表現比較好]]；兩個焦慮與完美主義迷思頁都補上 p. 19「弱相關的特質不該馬上被排除」
  - 白話摘要：[[temporal-motivation-theory|時間動機理論]]、[[intention-action-gap|意圖—行動落差]]、[[procrastination-outcomes|拖延的影響：表現、健康與情緒]]、[[procrastination-as-trait|拖延是一種人格特質]]、[[impulsiveness-and-distractibility|衝動性與分心]]、[[task-aversiveness|任務厭惡]]、[[conscientiousness-and-self-control|盡責性與自我控制]]、[[procrastination-definition|拖延的定義]]、[[procrastination-prevalence|拖延有多普遍]]
  - 策略：[[stimulus-control|刺激控制]]（刪除「與其靠意志力，不如改變環境」）、[[goal-setting-and-deadlines|設定目標與截止日]]
  - 其他：雙胞胎研究補上「只有男性」、年齡改寫成跨人比較、補上兩處缺少的出處、來源頁補上任務延遲（task delay）
  - 所有 🟡 行改成「一項研究發現……」的寫法（新規則）
  - 主題頁 [[why-we-procrastinate|為什麼會拖延]]：摘要區分焦慮性格和任務焦慮；TMT 的「常常」改成理論說法
  - `glossary.md`：新增評價焦慮、任務延遲；更新首次出現頁面
- 判斷後維持現狀的決定：
  - [[procrastination-as-trait|拖延是一種人格特質]] 的 9 個短期再測研究（平均 .73）**維持 🟢[統合分析]**，加註「作者找到 9 個研究後取平均，沒有列在統合分析表格裡」。理由：作者確實彙整了多個研究的結果，只是沒有走正式的統合分析程序
  - 神經質在 PDF p. 11 和 p. 17 的不一致**維持在來源頁並列，不建爭議頁**。理由：兩種說法出自同一篇，等之後有其他來源再考慮
- 規則更新：
  - `docs/ingest.md`：互動式 ingest 的報告要附上概念頁和主題頁的白話摘要草稿，使用者確認後才寫入
  - `docs/citation-and-tags.md`：🟡 要寫成「一項研究發現……」，不能寫成通則；跨人比較不能寫成個人變化
  - `docs/lint-spec.md`：AI 審查範圍包括連到被審頁面的主題頁
- 原因：AI 審查發現白話摘要和小結常把單一研究或理論寫成通則，所以把檢查往前移到 ingest 階段

## 2026-11-30 setup | 新增 scripts/lint.py

- 新增：`scripts/lint.py`（依 `docs/lint-spec.md` §1 實作所有腳本檢查）
- 修改：`docs/lint-spec.md`（執行方式、PDF 抽取模式、#4 的判斷方式、數字檢查擴大到所有數字並要求完整比對、保留 AI 審查段落）
- 第一次執行結果：4 個問題，都是尚未 ingest 的 raw/ 檔案（#10）
- 原因：第 1 篇 ingest 完成、格式確定後，把臨時檢查腳本整理成正式工具

## 2026-11-30 ingest | Steel (2007)

- 來源：`2007-steel-nature-of-procrastination.pdf`
- 模式：互動（第 1 篇）
- 新增：
  - 來源：[[steel-2007|Steel (2007)]]
  - 概念：[[procrastination-definition|拖延的定義]]、[[procrastination-prevalence|拖延有多普遍]]、[[procrastination-as-trait|拖延是一種人格特質]]、[[temporal-motivation-theory|時間動機理論]]、[[task-aversiveness|任務厭惡]]、[[impulsiveness-and-distractibility|衝動性與分心]]、[[conscientiousness-and-self-control|盡責性與自我控制]]、[[intention-action-gap|意圖—行動落差]]、[[procrastination-outcomes|拖延的影響：表現、健康與情緒]]
  - 策略：[[goal-setting-and-deadlines|設定目標與截止日]]、[[stimulus-control|刺激控制]]、[[other-strategies|其他改善策略]]
  - 迷思：[[myth-perfectionism|迷思：完美主義是拖延的元兇]]、[[myth-anxious-personality|迷思：容易焦慮的人才會拖延]]、[[myth-work-better-under-pressure|迷思：我在壓力下表現比較好]]
  - 主題：[[what-is-procrastination|拖延是什麼]]、[[why-we-procrastinate|為什麼會拖延]]、[[consequences-of-procrastination|拖延有什麼影響]]、[[improving-procrastination|可以怎麼改善]]
- 修改：`index.md`（加入 19 頁）、`glossary.md`（加入 45 個術語）
- 衝突：無（第一篇資料）
- 原因：第 1 篇互動式 ingest。重點報告經使用者兩輪修正後寫入。

## 2026-11-30 edit | 依第 1 篇 ingest 的討論修改規則

- 修改：`AGENTS.md`、`docs/citation-and-tags.md`、`docs/lint-spec.md`、`docs/page-templates.md`
- 內容：
  - 新增研究設計標記 `(描述)`、`(設計未載明)`
  - 新增表格出處格式、轉引格式 `［原始研究：...］`、迷思陳述區塊 `> 迷思：`
  - 作者自己的例子只能當理論示意
  - lint 新增 PDF 符號字元對照表、忽略連字號、正負號檢查、表格檢查，raw/ 檢查忽略隱藏檔，辨識引用鍵時排除英文原句
  - lint 新增 Unicode NFC 正規化；因果字眼改以詞比對（導致、造成、引起、使得、害得）；註明頁碼、頁首、表格打斷句子時改取單頁連續片段
- 原因：使用者在第 1 篇 ingest 的報告階段決定

## 2026-11-30 setup | 建立 wiki 架構

- 新增：`AGENTS.md`、`docs/`（ingest、citation-and-tags、page-templates、query、lint-spec）、`wiki/` 各資料夾、`index.md`、`log.md`、`glossary.md`
- 原因：依需求訪談的結果建立初始架構；尚未 ingest 任何資料
