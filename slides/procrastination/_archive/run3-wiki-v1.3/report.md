# topic-slides 執行紀錄

> 依時間順序往下加，不覆蓋。格式見 `.agents/workflows/topic-slides.md` §8。

## 前次 run（本 run 開始前補記，依 archive 和 git log 整理）

本 run 是 **Run 3**（wiki-v1.3）。前兩次 run 都**因 wiki 違規停止**，完整紀錄保留在各自的 archive。

### Run 1：wiki-v1.1（d8b0842）→ ⛔ 停在 G2（第 2 輪 AI 審查之前）

- 經過：N0、N1、G1 通過 → N2 第 1 輪（81 張卡）→ G2 腳本通過 → G2 AI 審查退回 12 項 → N2 第 2 輪（89 張卡）→ G2 腳本通過 → 停止。
- 停止原因：`deb3A` 的 wiki 原文（`procrastination-treatment-rcts.md` 第 22 行、`psychological-treatments.md` 第 83 行）把作者對當時文獻的陳述（「當時只有一個隨機對照試驗」）標成 `［原始研究：Rozental & Carlbring 2013］`。卡片規則只能標「轉述研究發現」，AI 審查判斷應為「作者主張」，兩者衝突，卡片層級無法修正。另外 `goal-setting-and-deadlines.md` 第 33 行的 🟡 轉述缺少「一項／有研究」等措辭，不能做卡。
- 處理：使用者修 wiki（git `739f6ab`，tag wiki-v1.2），並在 `docs/citation-and-tags.md` 補充 `［原始研究］` 只用在轉述研究發現。
- 紀錄：`_archive/run1-wiki-v1.1/report.md`

### Run 2：wiki-v1.2（739f6ab）→ ⛔ 停在 G2（AI 審查第 1 輪退回之後、N2 第 2 輪之前）

- 經過：N0、N1、G1 通過 → N2（沿用 Run 1 第 2 輪的 89 張卡，重做 deb3A、新增 imp-goal-range，共 90 張）→ G2 腳本通過 → G2 AI 審查退回 5 項 → 停止。
- AI 審查退回的 5 項：缺上下文 4 項（what-stable-long、why-neuro-imp、why-perfect、why-planning）、說話者 1 項（deb2B）。
- 停止原因：`deb2B` 的 wiki 原文（`procrastination-performance-link.md` 第 28 行、`procrastination-outcomes.md` 第 19 行）把 Rozental & Carlbring (2014) 對 Steel (2007) 平均相關的形容（「小而且不一致」）標成 `［原始研究：Steel 2007］`。卡片規則只能標「轉述研究發現」，但內容是作者自己的形容，衝突。預檢也發現 `aff-arousal`（`myth-work-better-under-pressure.md` 第 43 行）把轉述和作者主張混在同一行。
- 處理：使用者修 wiki（git `722bb5c`，tag wiki-v1.3）：拿掉 deb2B 那兩行的 `［原始研究］`、aff-arousal 拆成兩行，並補充 citation-and-tags.md §1.2b。
- 紀錄：`_archive/run2-wiki-v1.2/report.md`

### Run 3 的 N2 計畫

沿用 Run 2 的 90 張卡；重做受 wiki-v1.3 影響的卡（deb2B、aff-arousal），並補上 Run 2 AI 審查第 1–4 項要求的伴隨卡。

## 2026-11-30 21:56 | N0 設定 run | 第 1 輪

- 類型：腳本
- 結果：完成
- wiki：wiki-v1.3（722bb5c617）
- 報告：00-run.json

## 2026-11-30 21:56 | N1 檢索 wiki | 第 1 輪

- 類型：腳本
- 結果：完成
- 檢索到 33 頁
- 報告：01-retrieval.json、01-retrieval.md

## 2026-11-30 21:56 | G1 覆蓋率關卡 | 第 1 輪

- 類型：腳本
- 結果：通過
- 報告：02-coverage-report.md

## 2026-12-01 00:34 | N2 證據卡 | 第 1 輪

- 類型：AI
- 結果：完成
- 沿用 Run 2 的 90 張卡；依 wiki-v1.3 重做 deb2B（說話者：轉述研究發現 → 作者主張）、aff-arousal（wiki 拆行後只保留「喚起觀點沒有根據」，仍是轉述研究發現）
- 補上 Run 2 AI 審查第 1–4 項要求的伴隨卡：what-scales-list、what-scales（量表沒有再測信度資料，和 what-stable-long 並列）、why-neuro-rc（Rozental & Carlbring 用焦慮傾向解釋神經質的相關；用第 32 行，因為第 31 行是對 Steel 數字的形容，仍標［原始研究］）、why-perfect-finish、why-perfect-distal、why-planning-link；另新增 aff-arousal-excuse（wiki 拆出的作者主張）
- 共 97 張卡（claim 79、debate-frame 3、idea 5、term 10）
- 模型：claude-opus-5-5
- 報告：03-cards.json、03-cards.md

## 2026-12-01 00:33 | G2 卡片檢查 | 第 1 輪

- 類型：腳本
- 結果：通過
- 報告：04-card-check.md

## 2026-12-01 00:36 | G2 卡片檢查 | 第 1 輪

- 類型：AI 審查
- 結果：退回 N2
- 問題 3 項：wiki 層級 2 項（why-perfect-finish：wiki 第 25 行是轉述審稿人看法，卻沒有［轉述］，說話者被規則標成作者主張；why-neuro-rc：wiki 第 32 行寫「而不是上面 Steel (2007) 寫的衝動性」，讀起來像作者反駁 Steel，但原文沒提到 Steel）；卡片層級 1 項（why-tmt、deb1A、why-tmt-switch 缺 TMT 的主要限制：各變項還沒在同一研究一起檢驗，temporal-motivation-theory.md 第 68 行）
- 模型：claude-opus-5-5
- 對話：新對話，附 prompts/card-review.md、03-cards.json、卡片引用的 wiki 頁
- 報告：04-card-review-ai.md

## 2026-12-01 00:36 | N2 證據卡 | 第 2 輪

- 類型：AI
- 結果：完成
- 處理 G2 AI 第 1 輪的卡片層級問題：新增 why-tmt-limit（temporal-motivation-theory.md 第 68 行，TMT 各變項還沒在同一研究一起檢驗；附註第 69 行），大綱會和 why-tmt、deb1A 放同一頁；共 98 張卡
- 未處理（wiki 層級，待使用者決定）：why-perfect-finish、why-neuro-rc
- 模型：claude-opus-5-5
- 報告：03-cards.json、03-cards.md（第 1 輪保留為 .r1 檔）

## 2026-12-01 00:36 | G2 卡片檢查 | 第 3 輪

- 類型：腳本
- 結果：通過
- 報告：04-card-check.md

## 2026-12-01 00:36 | H0 暫停 | 第 1 輪

- 類型：人工
- 結果：暫停：等待使用者決定（wiki 層級問題）
- G2 AI 第 1 輪的 2 項 wiki 層級問題（why-perfect-finish、why-neuro-rc）無法在卡片層級修正；依 §5 不能改寫 wiki 文字繞過。選項：修 wiki 後重開 run，或刪掉這兩張卡後再做 G2 AI 第 2 輪

## 2026-12-01 00:42 | H0 暫停 | 第 2 輪

- 類型：AI 審查＋腳本
- 結果：清單待使用者確認
- 全面掃描（新對話，32 個內容頁）：17 行不一致（A 6、B 4、C 1、D 6），待確認 9 組；報告 wiki-speaker-scan.md
- lint 新增 #18 說話者警告（詞表，不影響結果）：現有 wiki 10 個警告；埋錯誤測試 4 種都抓到、3 個對照組沒有誤報
- 模型：claude-opus-5-5
- 對話：新對話，附 prompts/card-review.md、docs/citation-and-tags.md、wiki 內容頁
- 報告：wiki-speaker-scan.md

## 2026-12-01 | Run 3 結束

- 類型：人工
- 結果：停止：使用者選擇修 wiki 後重開 run（wiki-v1.4，Run 4）
- 修正內容：掃描清單 17 行＋待確認 9 組；lint 0 個問題、#18 警告 0 個
