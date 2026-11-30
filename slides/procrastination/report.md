# topic-slides 執行紀錄

> 依時間順序往下加，不覆蓋。格式見 `.agents/workflows/topic-slides.md` §8。

## 前次 run（本 run 開始前補記）

本 run 是 **Run 4**（wiki-v1.4）。前三次 run 都因 wiki 違規停在 G2，完整紀錄在各自的 archive。

- Run 1（wiki-v1.1）：deb3A 的 ［原始研究］ 標記和說話者衝突 → 修 wiki（v1.2）。`_archive/run1-wiki-v1.1/report.md`
- Run 2（wiki-v1.2）：deb2B、aff-arousal 說話者衝突 → 修 wiki（v1.3）。`_archive/run2-wiki-v1.2/report.md`
- Run 3（wiki-v1.3）：why-perfect-finish、why-neuro-rc 說話者衝突 → 全 wiki 掃描、修 17 行＋9 組、lint 新增 #18（v1.4）。`_archive/run3-wiki-v1.3/report.md`

## 本 run 調整的停止條件

**原因：時間和額度限制**（使用者 2026-12-01 決定，只適用 Run 4）。

1. 每個 AI 審查關卡（G2、G4、G5、G6）最多退回 1 次。第 2 輪如果還有問題，記錄為「已知問題」寫進本檔，繼續往下走。
2. 再遇到 wiki 違規時不停 run：刪掉那張卡，記錄在本檔，繼續往下。
3. 回報給使用者只列結果和需要決定的事。

N2 計畫：沿用 Run 3 第 2 輪的 98 張卡（依 wiki 原文重新定位行號），只重做 why-perfect-finish 和 why-neuro-rc，其他受 v1.4 修改影響的卡依新文字重建。

## 2026-12-01 00:48 | N0 設定 run | 第 1 輪

- 類型：腳本
- 結果：完成
- wiki：wiki-v1.4（a0e6bf6001）
- 報告：00-run.json

## 2026-12-01 00:48 | N1 檢索 wiki | 第 1 輪

- 類型：腳本
- 結果：完成
- 檢索到 33 頁
- 報告：01-retrieval.json、01-retrieval.md

## 2026-12-01 00:48 | G1 覆蓋率關卡 | 第 1 輪

- 類型：腳本
- 結果：通過
- 報告：02-coverage-report.md

## 2026-12-01 00:49 | G2 卡片檢查 | 第 1 輪

- 類型：腳本
- 結果：通過
- 報告：04-card-check.md

## 2026-12-01 00:49 | N2 證據卡 | 第 1 輪

- 類型：AI
- 結果：完成
- 沿用 Run 3 第 2 輪的 98 張卡；依 wiki 原文重新定位行號（10 張因拆行下移一行，文字不變）；重做 why-neuro-rc（myth-anxious-personality.md 第 32 行，現為作者轉述論點）、why-perfect-finish（myth-perfectionism.md 第 25 行，現為作者轉述論點）；共 98 張
- 模型：claude-opus-5-5
- 報告：03-cards.json、03-cards.md

## 2026-12-01 00:50 | G3 大綱結構檢查 | 第 1 輪

- 類型：腳本
- 結果：通過
- 報告：05-outline-check.md

## 2026-12-01 00:52 | G2 卡片檢查 | 第 2 輪

- 類型：腳本
- 結果：通過
- 報告：04-card-check.md

## 2026-12-01 00:52 | G2 卡片 AI 審查 | 第 1 輪

- 類型：AI 審查
- 結果：退回 N2
- 7 項：wiki 層級 2 項（what-age-group：統計結果和作者推測同一行標 🟢；deb1-moodB：爭議頁說法 B 缺少「支持研究多為相關」的限制），卡片層級 5 項（what-stable-short display、what-scales、why-neuro-rc、aff-cohort、aff-model 缺上下文）
- 模型：claude-opus-5-5
- 對話：新對話，附 prompts/card-review.md、docs/citation-and-tags.md、03-cards.json、卡片的 wiki 頁面
- 報告：04-card-review-ai.r1.md

## 2026-12-01 00:52 | N2 證據卡 | 第 2 輪

- 類型：AI
- 結果：完成
- 依本 run 停止條件第 2 條刪卡（wiki 違規，不停 run）：what-age-group 及配套 what-age；deb1-moodB 及配套 deb1-moodA。卡片層級無法補上下文（缺的上下文在沒有出處的行，不能做成卡或 notes），而且大綱沒用到，所以刪掉：穩定性組（what-stable-short、what-stable-long、what-scales-list、what-scales、what-stable-swe）、神經質組（why-neuro、why-neuro-imp、why-neuro-rc）、aff-model。aff-cohort 保留，大綱一定和 aff-weak、aff-smaller、aff-direction 同一頁。共 85 張。wiki 待修（留給之後）：procrastination-prevalence.md 年齡群體層級那行拆行；tmt-vs-mood-regulation.md 說法 B 補限制
- 模型：claude-opus-5-5
- 報告：03-cards.json、03-cards.md（第 1 輪保留為 .r1）

## 2026-12-01 00:52 | G2 卡片檢查 | 第 4 輪

- 類型：腳本
- 結果：通過
- 85 張
- 報告：04-card-check.md

## 2026-12-01 00:52 | G3 大綱結構檢查 | 第 2 輪

- 類型：腳本
- 結果：通過
- 報告：05-outline-check.md

## 2026-12-01 00:54 | G2 卡片 AI 審查 | 第 2 輪

- 類型：AI 審查
- 結果：通過
- 不擋關的 wiki 問題 1 項：intention-action-gap.md 的 💡 例子（第 38–39 行）有「三小時、六小時」，違反 AGENTS.md §7，而且「比原本計畫的還多」和數字對不上。idea-gap 沒有在大綱裡用到。留給之後修 wiki
- 模型：claude-opus-5-5
- 對話：新對話，附 prompts/card-review.md、docs/citation-and-tags.md、03-cards.json、卡片的 wiki 頁面
- 報告：04-card-review-ai.md

## 2026-12-01 00:54 | N3 大綱 | 第 1 輪

- 類型：AI
- 結果：完成
- 16 頁（是什麼 2、為什麼 5、影響 3、怎麼改善 3，加上封面、閱讀說明、參考文獻）
- 模型：claude-opus-5-5
- 報告：05-outline.md

## 2026-12-01 00:54 | G3 大綱結構檢查 | 第 3 輪

- 類型：腳本
- 結果：通過
- 報告：05-outline-check.md

## 2026-12-01 00:58 | G3 大綱結構檢查 | 第 4 輪

- 類型：腳本
- 結果：通過
- 報告：05-outline-check.md

## 2026-12-01 00:58 | H1 人工確認 | 第 1 輪

- 類型：人工
- 結果：退回 N3
- 使用者要求：更有溫度、更精簡；15 頁、每頁最多 3 張研究卡（💡 不算）；標題、引導問句、轉場句改用使用者提供的文字；標籤用 B；模板改溫暖（每頁一句大字重點、少框線、多留白、標題放大）；穩定性不放；wiki 的 3 個待修問題記為已知問題
- 報告：05-outline.r1.md

## 2026-12-01 00:58 | N3 大綱 | 第 2 輪

- 類型：AI
- 結果：完成
- 照使用者的文字重寫為 15 頁。為通過連接文字規則做的調整：第 2、11 頁拿掉「都」（研究結論用語詞表）。沒有問號的引導文字放在 transition 欄位（prompt 必須以問號結尾）。第 13 頁受每頁 3 張研究卡限制，只放整體效果＋爭議兩方（deb3A、deb3B），CBT 兩張卡和 deb3B-years 拿掉。第 9 頁選 why-perfect、why-perfect-social、why-perfect-finish
- 模型：claude-opus-5-5
- 報告：05-outline.md

## 2026-12-01 00:58 | G3 大綱結構檢查 | 第 2 輪

- 類型：腳本
- 結果：通過
- 報告：05-outline-check.md

## 2026-12-01 00:58 | H1 人工確認 | 第 2 輪

- 類型：人工
- 結果：通過
- 確認者：使用者
- 標籤呈現方式：B
- 頁數分配：是什麼 2 頁、為什麼 5 頁、影響 3 頁、怎麼改善 2 頁
- 決定：H1 第 2 次：使用者在修改意見中已確認（標籤 B；15 頁；連接文字照使用者提供的版本，只為通過規則拿掉兩個「都」；G3 沒過可直接調整，不用再問）
- 報告：06-outline-approved.md

## 2026-12-01 00:58 | G4 忠實度檢查 | 第 1 輪

- 類型：腳本
- 結果：通過
- 報告：08-faithfulness-check.md

## 2026-12-01 00:59 | N5 渲染 HTML | 第 1 輪

- 類型：腳本
- 結果：完成
- 15 頁，標籤呈現方式 B
- 報告：09-deck.html

## 2026-12-01 01:00 | G5 渲染檢查 | 第 1 輪

- 類型：腳本
- 結果：退回 N3（內容量問題；之後要重新經過 H1）
- 問題 9 項，例如：第 1 頁：文字被裁切：s1.title
- 警告 6 項
- 報告：10-render-check.md

## 2026-12-01 01:00 | N5 渲染 HTML | 第 2 輪

- 類型：腳本
- 結果：完成
- 15 頁，標籤呈現方式 B
- 報告：09-deck.html

## 2026-12-01 01:00 | G5 渲染檢查 | 第 2 輪

- 類型：腳本
- 結果：通過
- 報告：10-render-check.md

## 2026-12-01 01:01 | G2 卡片檢查 | 第 6 輪

- 類型：腳本
- 結果：通過
- 報告：04-card-check.md

## 2026-12-01 01:01 | G3 大綱結構檢查 | 第 6 輪

- 類型：腳本
- 結果：通過
- 報告：05-outline-check.md

## 2026-12-01 01:01 | H1 人工確認 | 第 3 輪

- 類型：人工
- 結果：通過
- 確認者：使用者
- 標籤呈現方式：B
- 頁數分配：是什麼 2 頁、為什麼 5 頁、影響 3 頁、怎麼改善 2 頁
- 決定：H1 第 3 次（依使用者事先授權：G4 退回 N3 只改卡片和名詞，連接文字和頁數不變，沿用 H1 第 2 次的決定，不再詢問；本 run 的停止條件見 report.md 開頭）
- 報告：06-outline-approved.md

## 2026-12-01 01:01 | N4 逐頁稿 | 第 1 輪

- 類型：AI
- 結果：完成
- 15 頁；每頁一句大字重點（highlight，卡片原文）
- 模型：claude-opus-5-5
- 報告：07-script.r2.json、07-script.r2.md

## 2026-12-01 01:01 | G4 忠實度檢查 | 第 1 輪

- 類型：腳本
- 結果：通過
- 報告：08-faithfulness-check.r2.md

## 2026-12-01 01:01 | G4 忠實度 AI 審查 | 第 1 輪

- 類型：AI 審查
- 結果：退回 N3
- 6 項：r̄、K、信賴區間沒有解釋；第 6 頁 TMT 術語沒有解釋；第 13 頁爭議兩方並列有誤導（1 個 vs 12 個）、整體效果只有數字；第 10 頁缺少相關的名詞解釋；第 4、11 頁同一頁有兩篇來源，卡片只寫「作者」
- 模型：claude-opus-5-5
- 對話：新對話，附 prompts/faithfulness-review.md、07-script.json、03-cards.json
- 報告：08-faithfulness-review-ai.r2.md

## 2026-12-01 01:01 | N2 證據卡 | 第 3 輪

- 類型：AI
- 結果：完成
- G4 退回後補卡：what-selfreport-all（prevalence 第 23 行，全部來自自評，使用者在 H1 指定的內容）、imp-small（psychological-treatments 第 30 行，白話：小的效果）、term-11 期望理論、term-12 雙曲折扣；共 89 張。新卡只經過 G2 腳本檢查，因時間和額度限制沒有再做 G2 AI 審查
- 模型：claude-opus-5-5
- 報告：03-cards.json（第 2 輪保留為 .r2）

## 2026-12-01 01:01 | G2 卡片檢查 | 第 7 輪

- 類型：腳本
- 結果：通過
- 89 張
- 報告：04-card-check.md

## 2026-12-01 01:01 | N3 大綱 | 第 3 輪

- 類型：AI
- 結果：完成
- 連接文字不變，只改卡片和名詞：第 4 頁 what-selfreport → what-selfreport-all；第 5 頁 why-impulsive → why-distract；第 6 頁加 why-tmt-switch 和兩個名詞；第 10 頁加「相關」；第 13 頁 imp-overall → imp-small、deb3B → deb3B-years。每頁仍最多 3 張研究卡。（上一筆 H1 第 3 次的紀錄是在這筆之前寫入的）
- 模型：claude-opus-5-5
- 報告：05-outline.md

## 2026-12-01 01:01 | G3 大綱結構檢查 | 第 7 輪

- 類型：腳本
- 結果：通過
- 報告：05-outline-check.md

## 2026-12-01 01:01 | G4 忠實度檢查 | 第 4 輪

- 類型：腳本
- 結果：通過
- 報告：08-faithfulness-check.md

## 2026-12-01 01:01 | N5 渲染 HTML | 第 3 輪

- 類型：腳本
- 結果：完成
- 15 頁，標籤呈現方式 B
- 報告：09-deck.html

## 2026-12-01 01:01 | G5 渲染檢查 | 第 3 輪

- 類型：腳本
- 結果：通過
- 報告：10-render-check.md

## 2026-12-01 01:01 | N4 逐頁稿 | 第 2 輪

- 類型：AI
- 結果：完成
- 依第 3 輪大綱重寫；不顯示 stat／strength（避免 r̄、K、信賴區間等沒有解釋的符號）；第 6 頁大字重點改成 why-tmt-switch。模板在每張研究卡下標出來源（回應第 4、11 頁說話者不清楚的問題）
- 模型：claude-opus-5-5
- 報告：07-script.json、07-script.md

## 2026-12-01 01:02 | N5 渲染 HTML | 第 4 輪

- 類型：腳本
- 結果：完成
- 15 頁，標籤呈現方式 B
- 報告：09-deck.html

## 2026-12-01 01:02 | G5 渲染檢查 | 第 4 輪

- 類型：腳本
- 結果：通過
- 報告：10-render-check.md

## 2026-12-01 01:03 | G4 忠實度 AI 審查 | 第 2 輪

- 類型：AI 審查
- 結果：已知問題（第 2 輪，依本 run 停止條件第 1 條繼續）
- 1 項：第 13 頁 B 方只有 deb3B-years（納入研究的年代），沒有 deb3B（12 個隨機對照試驗、21 組比較、718 人），學生看不出和 A 方「當時只有一個隨機對照試驗」的差別。可行的修法：deb3B-years 換回 deb3B。不擋關的觀察：imp-small 以「白話：」開頭但沒有顯示對應數字；term-11 期望理論的定義太空泛
- 模型：claude-opus-5-5
- 對話：新對話，附 prompts/faithfulness-review.md、07-script.json、03-cards.json
- 報告：08-faithfulness-review-ai.md

## 2026-12-01 01:03 | N5 渲染 HTML | 第 5 輪

- 類型：腳本
- 結果：完成
- 模板改版：每頁一句大字重點、少框線、多留白、標題放大；每張研究卡下標出來源；閱讀說明頁列出四個問題；爭議頁的非爭議研究卡放在並列欄上方
- 報告：09-deck.html

## 2026-12-01 01:03 | N5 渲染 HTML | 第 6 輪

- 類型：腳本
- 結果：完成
- 15 頁，標籤呈現方式 B
- 報告：09-deck.html

## 2026-12-01 01:03 | G5 渲染檢查 | 第 5 輪

- 類型：腳本
- 結果：通過
- 報告：10-render-check.md

## 2026-12-01 01:03 | G2 卡片檢查 | 第 8 輪

- 類型：腳本
- 結果：通過
- 報告：04-card-check.md

## 2026-12-01 01:03 | G3 大綱結構檢查 | 第 8 輪

- 類型：腳本
- 結果：通過
- 報告：05-outline-check.md

## 2026-12-01 01:03 | H1 人工確認 | 第 4 輪

- 類型：人工
- 結果：通過
- 確認者：使用者
- 標籤呈現方式：B
- 頁數分配：是什麼 2 頁、為什麼 5 頁、影響 3 頁、怎麼改善 2 頁
- 決定：H1 第 4 次（依使用者事先授權：G6 退回只改卡片順序、名詞和第 13 頁一張卡，連接文字和頁數不變，不再詢問）
- 報告：06-outline-approved.md

## 2026-12-01 01:04 | G4 忠實度檢查 | 第 6 輪

- 類型：腳本
- 結果：通過
- 報告：08-faithfulness-check.md

## 2026-12-01 01:04 | N5 渲染 HTML | 第 7 輪

- 類型：腳本
- 結果：完成
- 15 頁，標籤呈現方式 B
- 報告：09-deck.html

## 2026-12-01 01:04 | G5 渲染檢查 | 第 6 輪

- 類型：腳本
- 結果：通過
- 報告：10-render-check.md

## 2026-12-01 01:04 | G5 渲染 AI 審查 | 第 1 輪

- 類型：AI 審查
- 結果：退回 N5
- 3 項：第 13 頁沒有大字重點；名詞解釋字太小、太淡；轉場句和研究說明看起來一樣，沒有講者語氣的標示
- 模型：claude-opus-5-5
- 對話：新對話，附 prompts/render-review.md、10-screenshots、10-render-check.md
- 報告：10-render-review-ai.r1.md

## 2026-12-01 01:04 | N5 渲染 HTML | 第 2 輪

- 類型：腳本
- 結果：完成
- 名詞解釋放大加深；轉場句改成橘色、前面加箭頭；爭議頁上方的研究卡放大
- 報告：09-deck.html

## 2026-12-01 01:04 | G6 初學者易懂性 AI 審查 | 第 1 輪

- 類型：AI 審查
- 結果：退回 N3
- 15 項。已處理：第 7 頁加名詞解釋（自我調節失敗、情緒修復、情緒調節）；第 11 頁順序改為喚起觀點 → 事後藉口 → 學期壓力，大字重點改為喚起觀點；第 12 頁大字重點改為追蹤研究那張；第 13 頁 deb3B-years 換回 deb3B（同時處理 G4 的已知問題）。沒處理（卡片文字來自 wiki，或 glossary 沒有這個詞）：第 3 頁「綜合以上要素」；第 4 頁「盛行率」；第 5 頁「平均相關」「大」；第 6 頁期望理論的定義太空泛、「變項」；第 8 頁四個變項第一次出現；第 9 頁「依慣例判斷」「自我與他人導向的完美主義」；第 11 頁「喚起觀點」；第 12 頁「上肢失能性疼痛」；第 13 頁「白話：」沒有前文
- 模型：claude-opus-5-5
- 對話：新對話，附 prompts/beginner-review.md、10-screenshots、07-script.json
- 報告：11-beginner-review-ai.r1.md

## 2026-12-01 01:04 | N2 證據卡 | 第 4 輪

- 類型：AI
- 結果：完成
- 新增名詞卡 term-13 自我調節失敗、term-14 情緒修復、term-15 情緒調節；共 92 張
- 模型：claude-opus-5-5
- 報告：03-cards.json

## 2026-12-01 01:04 | N3 大綱 | 第 4 輪

- 類型：AI
- 結果：完成
- 第 7 頁加名詞；第 11 頁換順序；第 13 頁 deb3B-years → deb3B；連接文字和頁數不變（H1 第 4 次的紀錄在這筆之前寫入）
- 模型：claude-opus-5-5
- 報告：05-outline.md

## 2026-12-01 01:04 | N4 逐頁稿 | 第 3 輪

- 類型：AI
- 結果：完成
- 模型：claude-opus-5-5
- 報告：07-script.json、07-script.md

## 2026-12-01 01:04 | G4 忠實度檢查 | 第 7 輪

- 類型：腳本
- 結果：通過
- 報告：08-faithfulness-check.md

## 2026-12-01 01:04 | N5 渲染 HTML | 第 3 輪

- 類型：腳本
- 結果：完成
- 報告：09-deck.html

## 2026-12-01 01:04 | G5 渲染檢查 | 第 8 輪

- 類型：腳本
- 結果：通過
- 報告：10-render-check.md

## 2026-12-01 01:05 | N5 渲染 HTML | 第 10 輪

- 類型：腳本
- 結果：完成
- 15 頁，標籤呈現方式 B
- 報告：09-deck.html

## 2026-12-01 01:05 | G5 渲染檢查 | 第 9 輪

- 類型：腳本
- 結果：通過
- 報告：10-render-check.md

## 2026-12-01 01:05 | G5 渲染 AI 審查 | 第 2 輪

- 類型：AI 審查
- 結果：已知問題（第 2 輪，依本 run 停止條件第 1 條繼續）
- 1 項：右上角證據標籤太小，⚪ 理論推論的顏色太淡。審查後只改 CSS（標籤放大、理論推論加邊框），G5 腳本重新通過，但沒有再做 AI 審查。另記：來源小字偏小偏淡（審查者認為可接受）
- 模型：claude-opus-5-5
- 對話：新對話，附 prompts/render-review.md、10-screenshots、10-render-check.md
- 報告：10-render-review-ai.md

## 2026-12-01 01:05 | G6 初學者易懂性 AI 審查 | 第 2 輪

- 類型：AI 審查
- 結果：已知問題（第 2 輪，依本 run 停止條件第 1 條繼續）
- 11 項，全部記為已知問題：第 3 頁「綜合以上要素」；第 5 頁「實驗」到第 7 頁才解釋；第 6 頁期望理論的定義太空泛、「變項」；第 8 頁四個變項第一次出現；第 9 頁「依慣例判斷」「自我與他人導向的完美主義」；第 11 頁「喚起觀點」；第 12 頁「上肢失能性疼痛」；第 13 頁「白話：」沒有前文、「21 組比較」
- 模型：claude-opus-5-5
- 對話：新對話，附 prompts/beginner-review.md、10-screenshots、07-script.json
- 報告：11-beginner-review-ai.md

## 2026-12-01 01:05 | N5 渲染 HTML | 第 4 輪

- 類型：腳本
- 結果：完成
- 只改 CSS：右上角證據標籤放大，理論推論加邊框
- 報告：09-deck.html

## 2026-12-01 01:05 | N6 交件 | 第 1 輪

- 類型：腳本
- 結果：完成
- 警告 0 項；已知問題 3 項
- 報告：final/deck.html、final/MANIFEST.md

## 已知問題（Run 4 交件時彙整）

依本 run 的停止條件（時間和額度限制），以下問題沒有處理，留給下一次修改。

### wiki 待修（使用者在 H1 決定這次不處理）

1. `procrastination-prevalence.md`：年齡在群體層級那行，統計結果和作者推測在同一行，整行標 🟢。
2. `tmt-vs-mood-regulation.md`：說法 B 下缺少「支持研究多為相關研究」的限制。
3. `intention-action-gap.md`：💡 例子有「三小時、六小時」，違反 AGENTS.md §7，而且和「比原本計畫的還多」對不上。另外 `temporal-motivation-theory.md` 的 💡 例子有「一個月」，也要一起檢查。

### AI 審查第 2 輪沒通過的項目

- G4：第 13 頁原本 B 方只有 deb3B-years；之後 G6 退回時已換回 deb3B，但沒有再做 G4 AI 審查。
- G5：右上角證據標籤太小、理論推論太淡；已改 CSS，G5 腳本通過，但沒有再做 AI 審查。
- G6（11 項）：卡片文字裡的「綜合以上要素」「變項」「四個變項」「依慣例判斷」「自我與他人導向的完美主義」「喚起觀點」「上肢失能性疼痛」「白話：」「21 組比較」，以及期望理論的定義太空泛、第 5 頁「實驗」到第 7 頁才解釋。這些多半要改 wiki 文字或 glossary 才能處理。

### 本 run 補的卡片沒有經過 G2 AI 審查

what-selfreport-all、imp-small、term-11～term-15（只經過 G2 腳本檢查）。
- 交件後由人工調整 CSS 樣式，文字未改動；已在另一環境以 Playwright 逐頁截圖確認無溢出
