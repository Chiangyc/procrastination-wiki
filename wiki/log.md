---
title: 修改紀錄
type: meta
updated: 2026-11-30
---

# 修改紀錄

> 新的紀錄加在最上面。格式見 `docs/ingest.md` §6。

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
  - 迷思：[[myth-perfectionism|迷思：完美主義是拖延的元兇]]、[[myth-anxiety-causes-procrastination|迷思：拖延是焦慮造成的]]、[[myth-work-better-under-pressure|迷思：我在壓力下表現比較好]]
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
