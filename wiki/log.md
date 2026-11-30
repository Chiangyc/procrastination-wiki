---
title: 修改紀錄
type: meta
updated: 2026-12-01
---

# 修改紀錄

> 新的紀錄加在最上面。格式見 `docs/ingest.md` §6。

## 2026-12-01 edit | 全 wiki 說話者標記掃描後的修正（lint #18）

- 修改：`procrastination-prevalence`、`task-aversiveness`、`mood-regulation-perspective`、`procrastination-health-model`、`impulsiveness-and-distractibility`、`tmt-vs-mood-regulation`、`myth-anxious-personality`、`myth-perfectionism`、`rozental-carlbring-2014`、`sirois-pychyl-2013`、`other-strategies`、`psychological-treatments`、`why-we-procrastinate`
- 內容：
  - 作者引用統合分析數字時順帶標註 Steel (2007) 的 5 行：拿掉 ［原始研究：Steel 2007］，改寫成「（標註引自 Steel 2007）」
  - 轉述別人論點的行改成「作者轉述 X 的論點／說法」並加 ［轉述：…］：Hettema et al. 2006（3 處）、Sirois et al. 2003（2 處）、Tykocinski & Pittman 1998、Blatt & Quinn 1967、R. T. Brown 1991 等、審稿人（2 處）
  - 轉述研究發現的行改用「一項研究發現」並補 ［原始研究：…］（Stainton et al. 2000、Wohl et al. 2010、Sirois 2004a）
  - 拆行：盛行率數字（轉述研究發現）和「全部來自自評」（作者陳述）分開；非理性信念的相關（作者陳述）和臨床經驗（轉述 Flett et al. 2012）分開
  - 拿掉兩處「而不是上面 Steel 寫的衝動性」「這和 Steel 說的不同」的反駁寫法，改為單純並列
  - 原句沒有附研究引用的，維持作者主張（task-aversiveness 的自我調節瓦解句改寫成作者主張；myth-work 的「事後藉口」維持）
  - Rozental et al. (2018) 次要結果那行改成「本文整理納入研究的次要結果」，不再寫「有研究發現」
- 原因：topic-slides Run 3 的 G2 又發現說話者不一致；使用者決定全面掃描後一次修完，並加上 lint #18 警告規則

## 2026-11-30 edit | 修正 topic-slides Run 2 發現的兩處說話者標記衝突

- [[procrastination-performance-link|拖延和表現的關係]] 說法 B、[[procrastination-outcomes|拖延的影響：表現、健康與情緒]]：Rozental & Carlbring (2014) 對 Steel (2007) 平均相關的形容（「小而且不一致」）屬於作者自己的形容／詮釋，不是新的研究發現；拿掉 `［原始研究：Steel 2007］`，改寫為「作者形容同一個平均相關為『小而且不一致』（引用 Steel 在 2007 年發表的統合分析數字）」
- [[myth-work-better-under-pressure|迷思：我在壓力下表現比較好]]：「喚起觀點沒有根據」與「是保住面子的事後藉口」拆成兩行，分別標記轉述研究發現（`［原始研究：Simpson & Pychyl 2009; Steel 2010］`）與作者主張
- `docs/citation-and-tags.md` §1.2b：補充對已引用文獻數字給出自己的形容／詮釋不用 `［原始研究］`，以及同一句話兼含轉述與作者詮釋時應拆行
- 原因：topic-slides Run 2 的 G2 AI 審查指出 `deb2B` 說話者衝突（卡片規則強制為「轉述研究發現」，但內容是作者形容），同時預檢發現 `aff-arousal` 有同類問題；使用者同意修 wiki（之後打 tag `wiki-v1.3`）

## 2026-11-30 edit | 修正 topic-slides run 發現的兩處 wiki 違規

- [[procrastination-treatment-rcts|拖延治療有多少隨機對照試驗]] 說法 A、[[psychological-treatments|心理治療]] 的「2014 年時的證據」：「當時只有一個隨機對照試驗」是作者對當時文獻的陳述，說話者是「作者主張」；拿掉 `［原始研究：Rozental & Carlbring 2013］`，改用文字說明那個試驗是兩位作者自己在 2013 年發表的
- [[goal-setting-and-deadlines|設定目標與截止日]]：效果範圍那一行改成「有些研究的效果從 −0.40 到 1.42」，符合 🟡 的措辭規則
- `docs/citation-and-tags.md` §1.2b：`［原始研究］` 只用在轉述研究發現；作者陳述文獻現況時順帶提到的研究不算
- 原因：topic-slides 第一次 run 的 G2 卡片檢查發現，卡片規則（有 `［原始研究］` 就是「轉述研究發現」）和 AI 審查的判斷衝突，根源是 wiki 的標註；使用者決定修 wiki（之後打 tag wiki-v1.2）

## 2026-11-30 edit | 為教學簡報補 glossary、改寫爭議頁的「性質」

- [[glossary|術語對照表]]：新增相關、縱貫相關、實驗、效果量、相關係數，改寫統合分析的說明；都用初學者看得懂的話解釋
- [[tmt-vs-mood-regulation|時間動機說與情緒調節說的比較]]、[[procrastination-performance-link|拖延和表現的關係]]、[[procrastination-treatment-rcts|拖延治療有多少隨機對照試驗]]：「性質」那一行統一改成「這是比較兩篇文章整理出的差異，兩篇作者之間沒有直接爭論。」，其他說明移到下一段
- `docs/page-templates.md`：「性質」的寫法改成固定句子，不寫「本 wiki」這類內部用語
- 原因：topic-slides workflow 的測試發現，簡報的名詞解釋缺少這些術語，而爭議頁的「性質」行會直接出現在簡報上；使用者要求在正式 run 前修正（之後打 tag wiki-v1.1）

## 2026-11-30 edit | 依 AI 審查修正 Rozental & Carlbring (2014) 相關頁面、主題頁和爭議頁，並新增 lint #17

- 依據：`lint-report.md` 的「🧑‍⚖️ AI 審查」Rozental & Carlbring (2014) 段落（14 個內容問題），由使用者決定處理方式
- 說話者：
  - [[psychological-treatments|心理治療]]、[[improving-procrastination|可以怎麼改善]]：CBT 技巧逐項對應四個變項，改成「Rozental et al. (2018) 主張…，並引用 Rozental & Carlbring (2014)」，拿掉 `［轉述］`，引用鍵用 Rozental et al., 2018
  - [[temporal-motivation-theory|時間動機理論]]、[[rozental-carlbring-2014|Rozental & Carlbring (2014)]]：「時間動機理論可以整合地解釋拖延」改成轉述 Steel & König (2006)，附 p. 10 原句；個案概念化那行拆成作者主張和轉述兩行；每個人受各變項影響不同改成轉述 Steel (2012)
  - [[goal-setting-and-deadlines|設定目標與截止日]]：子目標改成轉述 Steel & König (2006)
  - [[myth-anxious-personality|迷思：容易焦慮的人才會拖延]]：Hettema 等人 (2006) 改成「引用來描述神經質」，不再寫成轉述另一項研究
- [[procrastination-as-trait|拖延是一種人格特質]]：刪掉和 Johansson PPS 的對比，只保留和 Steel 長期再測的衝突
- [[rozental-carlbring-2014|Rozental & Carlbring (2014)]]：「說法差異」並列成就需求和財務狀況兩邊的數字（本文轉述的 vs Steel 原文），frontmatter 補上 Steel (2007) 的檔名
- 爭議頁：[[procrastination-performance-link|拖延和表現的關係]] 補上 2014 本身摘要和正文兩種寫法；[[tmt-vs-mood-regulation|時間動機說與情緒調節說的比較]] 在「焦慮扮演什麼角色」補上說法 C（Rozental & Carlbring 對神經質的解釋），frontmatter 補上檔名。不建新爭議頁（使用者決定）
- 主題頁：4 個主題頁的「相關爭議和迷思」都列出頁內並列的衝突並附連結；[[what-is-procrastination|拖延是什麼]] 摘要改寫再測信度那句；[[why-we-procrastinate|為什麼會拖延]] 摘要改成「轉述的論點」；[[improving-procrastination|可以怎麼改善]] 摘要和表格把「從最小的努力開始」標成通俗說法
- [[other-strategies|其他改善策略]]：「從最小的努力開始」改標 🔴[通俗說法]；摘要補上 Rozental & Carlbring 的內容
- [[biases-and-heuristics|決策偏誤與捷思]]：摘要改成「轉述的論點」；和其他頁面的關係標明是「本 wiki 的整理」
- [[psychological-treatments|心理治療]]：「只有一個隨機對照試驗」拆成兩行，補 p. 10 原句，註明是兩位作者自己的研究
- 規則更新：
  - `docs/lint-spec.md` #17 和 `scripts/lint.py`：同一行同時有「作者主張」和 `［轉述：` 時報錯。以埋錯誤的方式測試：兩個該抓的都抓到，三個不該抓的（作者轉述＋［轉述］、作者主張但沒有［轉述］、作者主張＋［原始研究］）和 meta 頁都沒有誤報
  - `docs/ingest.md` §5：修改正文時，要列出哪些主題頁摘要引用了這段內容，一併檢查
- 偏離使用者指定文字的地方：what-is-procrastination 摘要用「長期再測研究」代替使用者指定的「十年再測研究」，因為「十年」會被 lint #4 的中文數字規則要求附出處
- lint #17 在現有頁面找到 1 行新問題（[[temporal-motivation-theory|時間動機理論]] 第 51 行），經使用者確認後照 #1 的決定修正：改成「Rozental et al. (2018) 主張…，並引用 Rozental & Carlbring (2014)」，拿掉 `［轉述］`
- 「十年」改用「長期」經使用者同意

## 2026-11-30 edit | 五篇 ingest 完成後更新主題頁摘要；爭議頁使用範圍

- 四個主題頁的白話摘要依五篇來源改寫，草稿經使用者確認：[[what-is-procrastination|拖延是什麼]]、[[why-we-procrastinate|為什麼會拖延]]、[[consequences-of-procrastination|拖延有什麼影響]]、[[improving-procrastination|可以怎麼改善]]
- 「五篇來源都使用或轉述這個定義」逐篇查證；[[procrastination-definition|拖延的定義]] 補上 Rozental et al. (2018) 轉述定義的一行
- [[improving-procrastination|可以怎麼改善]] 表格加一列「逐步接觸逃避的事、從最小的努力開始」；[[what-is-procrastination|拖延是什麼]]、[[consequences-of-procrastination|拖延有什麼影響]] 的主要來源補上 Rozental et al. (2018)；consequences 重複的 Sirois & Pychyl 刪掉一行
- [[procrastination-prevalence|拖延有多普遍]]：年代趨勢分成 Steel (2007) 統合分析和 Rozental & Carlbring (2014) 轉述兩個小節並列
- `docs/page-templates.md`：爭議頁只用在四大問題的核心衝突；細節衝突頁內並列，並列進來源頁的「和其他來源的說法差異」一節
- 原因：使用者要求

## 2026-11-30 ingest | Rozental & Carlbring (2014)

- 來源：`2014-rozental-carlbring-understanding-treating.pdf`
- 模式：自動（第 5 篇）
- 新增：
  - 來源：[[rozental-carlbring-2014|Rozental & Carlbring (2014)]]（`empirical: false`，全部標 ⚪）
  - 概念：[[biases-and-heuristics|決策偏誤與捷思]]
  - 爭議：[[procrastination-performance-link|拖延和表現的關係：一致還是不一致]]、[[procrastination-treatment-rcts|拖延治療有多少隨機對照試驗]]（性質都是「本 wiki 的比較」）
- 待辦處理（Rozental et al. 2018 引用 2014 的地方）：四處都保留 2018 的轉述，改寫成「Rozental et al. (2018) 的作者主張，並引用 Rozental & Carlbring (2014)」，並註明本 wiki 在 2014 原文中未找到逐項對應四個變項的寫法；另加 2014 原文的直接引用
  - [[psychological-treatments|心理治療]]、[[temporal-motivation-theory|時間動機理論]]、[[rozental-et-al-2018|Rozental et al. (2018)]] 的「主要發現」和限制、[[improving-procrastination|可以怎麼改善]] 的證據強度提醒
- 修改：
  - 衝突（兩邊並列，理由只用原文）：[[procrastination-outcomes|拖延的影響]]、[[myth-work-better-under-pressure|迷思：我在壓力下表現比較好]]（表現「一致／不一致」，連到爭議頁）；[[psychological-treatments|心理治療]]、[[improving-procrastination|可以怎麼改善]]（隨機對照試驗數量，連到爭議頁）；[[myth-anxious-personality|迷思：容易焦慮的人才會拖延]]（神經質相關的解釋：衝動性 vs 焦慮傾向，頁內並列）；[[procrastination-as-trait|拖延是一種人格特質]]（量表有沒有再測信度資料，頁內並列）；[[task-aversiveness|任務厭惡]]（同一個相關，形容詞不同）
  - 支持或補充：[[procrastination-definition|拖延的定義]]、[[procrastination-prevalence|拖延有多普遍]]、[[myth-perfectionism|迷思：完美主義是拖延的元兇]]、[[intention-action-gap|意圖—行動落差]]、[[conscientiousness-and-self-control|盡責性與自我控制]]、[[procrastination-health-model|拖延—健康模型]]、[[stimulus-control|刺激控制]]、[[goal-setting-and-deadlines|設定目標與截止日]]、[[other-strategies|其他改善策略]]（新增「逐步接觸逃避的事、從最小的努力開始」一節）
  - 主題頁：[[why-we-procrastinate|為什麼會拖延]]、[[consequences-of-procrastination|拖延有什麼影響]]、[[what-is-procrastination|拖延是什麼]]、[[improving-procrastination|可以怎麼改善]]
  - `index.md`（加入 4 頁）、`glossary.md`（加入 16 個術語）
- 原因：第 5 篇自動 ingest。本篇和 Rozental et al. (2018) 第一作者相同，兩篇說法分開引用，不合併。

## 2026-11-30 edit | 依 AI 審查修正 Rozental et al. (2018) 相關頁面，並更新規則

- 依據：`lint-report.md` 的「🧑‍⚖️ AI 審查」Rozental et al. (2018) 段落（12 個內容問題），由使用者決定處理方式
- 說話者和標註：
  - CBT 技巧對應 TMT 四個變項：[[psychological-treatments|心理治療]]、[[temporal-motivation-theory|時間動機理論]]、來源頁改成「Rozental et al. (2018) 引用 Rozental & Carlbring (2014) 的論點」；來源頁也改正為「對應的是技巧，不是效果」
  - Steel (2010)：[[procrastination-definition|拖延的定義]]、[[myth-work-better-under-pressure|迷思：我在壓力下表現比較好]] 改標 `［原始研究：Steel 2010］`，寫成「一項研究發現」，拿掉 wiki 自己加的括號說明
- [[goal-setting-and-deadlines|設定目標與截止日]]：−0.40 到 1.42 的範圍改寫成自我控制、自我監控和目標設定三種試驗合起來的結果；刪掉自己數的「5 項」；「沒有統合分析支持」改成「沒有單獨的統合結果，部分研究被納入整體統合分析」；文獻背景那行由 🟢 改標 ⚪
- [[improving-procrastination|可以怎麼改善]]：同樣改寫「沒有統合分析支持」；CBT 對應四個變項改成引用的論點
- [[psychological-treatments|心理治療]]：
  - 次要結果改標 🟡，寫明沒有合併計算；逐項列出原文報告的全部次要結果，註明憂鬱、焦慮、生活品質只來自一項研究（第一作者團隊的 Rozental et al., 2015a），多數比較不顯著
  - 偏向對照組的結果列出完美主義和自尊兩項，並寫出作者的回應
  - 發表偏誤列出漏斗圖不對稱、Egger 檢定、安全失效數、只有一個研究事先註冊，以及作者的整體判斷
  - 「做法」補上出處；單一研究例子註明是第一作者團隊的研究
- [[rozental-et-al-2018|Rozental et al. (2018)]]：補上三項漏列的限制和作者的回應；量表差異補上出處；註明原文還引用另一篇同作者同年份的試驗，提到時標 `［原始研究：Rozental et al. 2018 團體與網路 CBT 比較試驗］`
- `glossary.md`：新增漏斗圖、安全失效數、灰色文獻
- 規則更新（`docs/citation-and-tags.md`）：
  - 🟢 只能用在原文明確報告為合併結果的數字；統合分析文章裡的個別研究結果和沒有合併的次要結果，一律標 🟡
  - 列出某類結果時，要列出原文的全部項目和原文的整體判斷
  - 不可以自己計數；原文沒寫的數量不能寫
- 判斷後的決定：統合分析描述自身納入樣本、研究程序和整體分析（例如偏誤風險評估、發表偏誤檢驗）的 17 行維持 🟢 (描述)；規則 1 補上這條說明和 ✓/✗ 範例。goal-setting-and-deadlines.md 的文獻背景那行（從動機或意志角度的隨機對照試驗很少）由 🟢 改標 ⚪，經使用者同意
- **待辦**：ingest Rozental & Carlbring (2014) 時，把目前透過 Rozental et al. (2018) 引用它的地方改成直接引用 raw/ 原文：[[psychological-treatments|心理治療]]、[[temporal-motivation-theory|時間動機理論]]、[[rozental-et-al-2018|Rozental et al. (2018)]] 的「主要發現」，以及 [[improving-procrastination|可以怎麼改善]] 的證據強度提醒
- 原因：AI 審查發現沒有合併的結果被標 🟢、只列出部分結果、wiki 自己計數，所以把這些判斷寫進規則

## 2026-11-30 edit | Rozental et al. (2018) ingest 後的修正

- [[procrastination-outcomes|拖延的影響]]：Rozental 的「中等範圍」和 Johansson 的結果並列，差異的理由只引用 Johansson 原文的兩句說明；log 中 wiki 自己的「不算衝突」判斷改為中性描述
- [[procrastination-definition|拖延的定義]]、[[myth-work-better-under-pressure|迷思：我在壓力下表現比較好]]：來自 Steel (2010) 的說法改成「Rozental et al. (2018) 轉述 Steel (2010)」，標 `［轉述：Steel 2010］`；兩頁和 [[rozental-et-al-2018|Rozental et al. (2018)]] 來源頁註明 Steel (2010) 不在 raw/，和 Steel (2007) 是不同篇
- [[procrastination-prevalence|拖延有多普遍]]：「最多約 20%」改為註明引用 Ferrari 等人 (2007)；刪掉「相近的數字」，改註明兩個比例的原始研究都有 Ferrari 參與
- [[goal-setting-and-deadlines|設定目標與截止日]]：改寫成「5 項研究的效果從 −0.40 到 1.42」
- [[psychological-treatments|心理治療]]、[[improving-procrastination|可以怎麼改善]]、[[rozental-et-al-2018|Rozental et al. (2018)]]：CBT 結果依「整體小效果 → 四個 CBT 研究合併不顯著 → 排除一個研究後中等效果（暫定）」呈現，白話摘要同步改寫
- 原因：使用者在 commit 前要求修正

## 2026-11-30 ingest | Rozental et al. (2018)

- 來源：`2018-rozental-et-al-treatment-meta-analysis.pdf`
- 模式：自動（第 4 篇）
- 新增：
  - 來源：[[rozental-et-al-2018|Rozental et al. (2018)]]
  - 策略：[[psychological-treatments|心理治療（含認知行為治療）]]（🟢 統合分析）
- 修改：
  - [[improving-procrastination|可以怎麼改善]]：白話摘要、表格、證據強度提醒、相關策略加入心理治療（補充）
  - [[goal-setting-and-deadlines|設定目標與截止日]]：新增「隨機對照試驗的結果」一節（目標設定等 RCT 的效果差異很大）、實施意圖的說明；白話摘要和限制同步更新（補充）
  - [[stimulus-control|刺激控制]]：限制加一行，連到心理治療（補充）
  - [[temporal-motivation-theory|時間動機理論]]：新增「和治療的對應」一節（補充）
  - [[procrastination-prevalence|拖延有多普遍]]：加入「最多約 20% 的成人」（支持）
  - [[procrastination-definition|拖延的定義]]：新增「只有一種拖延？」一節（補充）
  - [[procrastination-outcomes|拖延的影響：表現、健康與情緒]]：新增「Rozental et al. (2018) 的整理」一節（補充）
  - [[myth-work-better-under-pressure|迷思：我在壓力下表現比較好]]：加入「不一定和較差的表現有關，但很少有幫助」、拖延只有一個共同因素（補充）
  - `index.md`（加入 2 頁）、`glossary.md`（加入 13 個術語）
- 修改（非 wiki）：`scripts/lint.py`：行尾的連字號或破折號接回下一行時不留空白。原本「0.50–」換行接「0.80」會被正規化成「0.50 0.80」，和原句比對失敗；這是規格 §1.2 原有的「斷字接回」，屬於實作錯誤的修正，既有引用重跑全部通過。
- 並列：Rozental 轉述先前研究的相關「在中等範圍」，Johansson et al. (2023) 形容自己的結果「很弱」，並自己指出結果比多數先前研究小。兩邊各附出處並列在 [[procrastination-outcomes|拖延的影響]]，差異的理由只引用 Johansson 原文寫出的說明。沒有新增爭議頁。
- 原因：第 4 篇自動 ingest。

## 2026-11-30 lint-fix | 修正新 #4 規則找到的 9 行，並加上中文數字檢查

- 依據：新的 #4 規則（含數字的行都要有出處）找到 9 行，使用者逐行確認處理方式
- 白話摘要拿掉數字：[[procrastination-as-trait|拖延是一種人格特質]]（「十年」「3 個月和 9 個月」改成不含數字的說法，「結果也相當接近」改成「也顯示拖延相當穩定」）、[[procrastination-health-model|拖延—健康模型]]、[[procrastination-outcomes|拖延的影響：表現、健康與情緒]]、[[consequences-of-procrastination|拖延有什麼影響]]（「9 個月後」改成「之後」）
- 補上出處：[[procrastination-outcomes|拖延的影響：表現、健康與情緒]]（效果量的單位）、[[johansson-et-al-2023|Johansson et al. (2023)]]（9 個月後再測、效果量的單位）、[[steel-2007|Steel (2007)]]（無聊傾向只有 3 個研究）
- 拿掉重複的數字：[[task-aversiveness|任務厭惡]]（「K = 3」改成「見上方」）
- 規則更新：`docs/lint-spec.md` #4 和 `scripts/lint.py` 加上中文數字檢查，只抓「中文數字＋單位」（年、個月、週、天、倍、成、分之、％）。以埋錯誤的方式測試：「十年」「三成」「三分之一」「兩個月」和引用行裡的「十年」都抓到；「一項研究」「一致」、原句和［…］裡的中文數字、「幾週」「幾個月」都沒有誤報
- 中文數字規則在現有頁面找到 1 行新問題（[[mood-regulation-perspective|情緒調節觀點]] 的作者示意例子只寫了「（PDF p. 5）」），經使用者確認後改成完整出處 `⚪[理論推論] (Sirois & Pychyl, 2013, PDF p. 5)` 並附原句
- [[procrastination-as-trait|拖延是一種人格特質]] 的摘要再改寫一次，合併兩個「也顯示拖延相當穩定」，避免重複

## 2026-11-30 edit | 依 AI 審查修正 Johansson et al. (2023) 相關頁面，並更新規則

- 依據：`lint-report.md` 的「🧑‍⚖️ AI 審查」Johansson et al. (2023) 段落（7 個內容問題），由使用者決定處理方式
- [[procrastination-outcomes|拖延的影響：表現、健康與情緒]]：
  - 「拖延可能和健康的許多面向都有關」換成對應的原句；介入效果的推測另寫一行，註明本研究沒有檢驗介入
  - 「只有 0.13 SD」拆成兩條：數字標 🟡[單一研究] (縱貫相關)（Table 2），作者的「只有」標 ⚪（比照 Steel 的 −.19 和「從不有益」）；刪掉「效果最大」，不比較 β 和 RR
  - 16 項自評健康結果補上出處；限制段補上作者對干擾因子的回應
- [[johansson-et-al-2023|Johansson et al. (2023)]]：16 項結果補上出處；限制段補上作者的回應（已控制大量干擾因子、控制先前拖延後結果相似、流失和拖延幾乎無關），並補上兩項漏列的限制（未回覆者先前健康較差、測量誤差可能低估關聯）
- [[procrastination-health-model|拖延—健康模型]]：「沒有檢驗中介角色」改成「本 wiki 在原文中未找到中介分析」，並附上作者讓共變項不當中介的原句
- 規則更新：
  - `docs/lint-spec.md` #4 和 `scripts/lint.py`：內容頁裡任何含數字的行都必須有出處，不再只檢查有引用鍵的行；排除頁碼、年份、出處、連結、網址、Table/Figure 編號、清單和標題編號、全形方括號標註，來源頁的「書目」段落不檢查。以埋錯誤的方式測試：7 個該抓的全部抓到，12 個不該抓的都沒有誤報
  - `docs/citation-and-tags.md` §1.2d：不能宣稱原文「沒有做」某件事，除非原文明確寫出；wiki 自己的觀察寫成「本 wiki 在原文中未找到……」
  - `docs/page-templates.md`：來源頁的「限制」如果作者有回應或反駁，要一併寫出
- 新的 #4 規則找出 9 行既有的問題（白話摘要和說明文字裡的數字沒有出處），列在 `lint-report.md`，尚未修正
- 原因：AI 審查發現翻譯和原句不符、限制只寫一面、把「沒找到」寫成「沒有做」，所以把檢查往前移

## 2026-11-30 ingest | Johansson et al. (2023)

- 來源：`2023-johansson-et-al-procrastination-health.pdf`
- 模式：自動（第 3 篇）
- 新增：
  - 來源：[[johansson-et-al-2023|Johansson et al. (2023)]]
- 修改：
  - [[procrastination-outcomes|拖延的影響：表現、健康與情緒]]：新增「追蹤研究：Johansson et al. (2023)」一節，含 8 項有關聯的結果（Table 2）、沒有明確關聯的結果、作者對效果大小的形容；白話摘要和限制同步更新（補充）
  - [[procrastination-health-model|拖延—健康模型]]：加入 Johansson 轉述的模型、作者對因果方向的看法、已發表追蹤研究一節；原有「簡報不可宣稱有追蹤研究支持」保留，下面補註這針對的是 Sirois & Pychyl 引用的研究（證據強度改變：新增一行，不刪舊說法）
  - [[procrastination-as-trait|拖延是一種人格特質]]：加入 3 個月和 9 個月的再測相關（支持）
  - [[procrastination-definition|拖延的定義]]：加入 Johansson 轉述 Steel 的定義（支持）
  - [[consequences-of-procrastination|拖延有什麼影響]]、[[what-is-procrastination|拖延是什麼]]：白話摘要或主要來源
  - `index.md`（加入 1 頁）、`glossary.md`（加入 10 個術語）
- 修改（非 wiki）：`scripts/lint.py` 和 `docs/lint-spec.md`：數字之間的連字號（信賴區間，例如 0.09-0.17）視為範圍，不當作負號。否則 Table 2 的信賴區間會被誤報為正負號不符。
- 衝突：無。Johansson 發現的關聯比多數先前研究小，但方向相同，wiki 以補充方式並列。
- 原因：第 3 篇自動 ingest。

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
