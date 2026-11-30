# topic-slides 執行紀錄

> 依時間順序往下加，不覆蓋。格式見 `.agents/workflows/topic-slides.md` §8。

## 2026-11-30 20:48 | N0 設定 run | 第 1 輪

- 類型：腳本
- 結果：完成
- wiki：wiki-v1.1（d8b08426a8）
- 報告：00-run.json

## 2026-11-30 20:48 | N1 檢索 wiki | 第 1 輪

- 類型：腳本
- 結果：完成
- 檢索到 33 頁
- 報告：01-retrieval.json、01-retrieval.md

## 2026-11-30 20:48 | G1 覆蓋率關卡 | 第 1 輪

- 類型：腳本
- 結果：通過
- 報告：02-coverage-report.md

## 2026-11-30 20:49 | G2 卡片檢查 | 第 1 輪

- 類型：腳本
- 結果：通過
- 報告：04-card-check.md

## 2026-11-30 20:49 | N2 證據卡 | 第 1 輪

- 類型：AI
- 結果：完成
- 81 張卡：claim 63（是什麼 15、為什麼 16、影響 16、怎麼改善 16，含 3 個爭議各兩方）、debate-frame 3、idea 5、term 10
- 文字、行號、附註、標記由程式從 wiki 逐字複製；挑選、display、stat、strength、爭議 A/B 由 AI 決定
- 模型：claude-opus-5-5
- 報告：03-cards.json、03-cards.md

## 2026-11-30 20:52 | G2 卡片檢查 | 第 1 輪

- 類型：AI 審查
- 結果：退回 N2
- 問題 12 項（13 張卡）：缺同頁上下文 9 項（what-age、what-scales、why-neuro、why-perfect、aff-mood-unsettled、imp-goals、imp-deadline、imp-success、deb3B）、說話者 2 項（aff-model、deb3A）、stat/strength 2 項（what-gender、aff-perf）
- 模型：claude-opus-5-5
- 對話：新對話，附 prompts/card-review.md、03-cards.json、卡片引用的 wiki 頁
- 報告：04-card-review-ai.md

## 2026-11-30 20:52 | G2 卡片檢查 | 第 3 輪

- 類型：腳本
- 結果：通過
- 報告：04-card-check.md

## 2026-11-30 20:53 | N2 證據卡 | 第 2 輪

- 類型：AI
- 結果：完成
- 依 G2 AI 第 1 輪修改，89 張卡：新增上下文卡 what-age-group、what-gender-code、why-neuro-imp、why-perfect-social、imp-goal-rct、imp-goal-pooled、imp-success-pre、deb3B-years；情緒證據改用爭議頁的兩方（deb1-moodA、deb1-moodB）取代 aff-mood-unsettled；aff-model 改用 Johansson 轉述模型的那一行（作者轉述論點）；刪掉 what-scales（另一方在 wiki 是沒有出處的行，不能做卡）；aff-perf 拿掉 strength
- 未處理：deb3A 的說話者（卡片規則和 AI 審查衝突，待使用者決定）
- 模型：claude-opus-5-5
- 報告：03-cards.json、03-cards.md

## 2026-11-30 20:55 | ⛔ run 停止 | 第 1 輪

- 類型：人工
- 結果：⛔ 停止：因 wiki 違規停止
- G2 第 2 輪前停止。deb3A 的 wiki 原文（procrastination-treatment-rcts.md 第 22 行）把作者對文獻現況的陳述標成 ［原始研究］，卡片規則只能標「轉述研究發現」，和 AI 審查的判斷（作者主張）衝突；另外 goal-setting-and-deadlines.md 第 33 行的 🟡 轉述沒有「一項／有研究」等措辭，不能做卡
- 使用者決定修 wiki（wiki-v1.2），用新 tag 重開 run；N2 沿用本 run 第 2 輪的卡片，只重做受影響的卡
- 本 run 的所有檔案保留在 slides/procrastination/_archive/run1-wiki-v1.1/
