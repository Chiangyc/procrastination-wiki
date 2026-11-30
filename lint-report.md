# Lint 報告：2026-11-30 17:12

## 摘要
- 🧮 腳本檢查：4 個問題（格式類 0、內容類 4）

## 問題列表
| # | 檢查項目 | 類別 | 位置 | 問題 | 建議修法 |
|---|---|---|---|---|---|
| 1 | #10 raw 缺來源頁 | 內容 | raw/2013-sirois-pychyl-mood-regulation.pdf | 沒有對應的 source 頁 | ingest 這篇資料，建立 source 頁 |
| 2 | #10 raw 缺來源頁 | 內容 | raw/2014-rozental-carlbring-understanding-treating.pdf | 沒有對應的 source 頁 | ingest 這篇資料，建立 source 頁 |
| 3 | #10 raw 缺來源頁 | 內容 | raw/2018-rozental-et-al-treatment-meta-analysis.pdf | 沒有對應的 source 頁 | ingest 這篇資料，建立 source 頁 |
| 4 | #10 raw 缺來源頁 | 內容 | raw/2023-johansson-et-al-procrastination-health.pdf | 沒有對應的 source 頁 | ingest 這篇資料，建立 source 頁 |

## 🧑‍⚖️ AI 審查

審查日期：2026-11-30
範圍：`wiki/` 中所有以 `(Steel, 2007` 引用的頁面（17 頁），對照 `raw/2007-steel-nature-of-procrastination.pdf`（`pdftotext` 逐頁抽取）。主題頁（`topics/`）沒有直接引用 Steel (2007)，不在本次範圍內。
結果：25 個問題，全部屬於「內容」類，**怎麼修由使用者決定**。依嚴重程度排序：A 講反或歸屬錯誤 → B 過度推論 → C 白話摘要不忠於該頁 → D 策略頁語氣 → E 證據標記 → F 可追溯性與小問題。

| # | 檢查項目 | 類別 | 位置 | 問題 | 原文依據 | 建議修法 |
|---|---|---|---|---|---|---|
| 1 | A 講反/歸屬錯誤 | 內容 | wiki/myths/myth-perfectionism.md:25 | 「完美主義者可能延後完成而不是開始」寫成「作者的補充」，但原文這句出自註腳 8，是作者轉述**一位審稿人**的意見 | PDF p. 17（註腳 8）"As one reviewer noted, there is still an additional issue to be resolved." | 改成「作者在註腳中轉述一位審稿人的意見」，並把出處改為註腳原句 |
| 2 | A 講反/歸屬錯誤 | 內容 | wiki/myths/myth-perfectionism.md:31 | 小結寫「作者另外推測」，歸屬錯誤同 #1 | 同 #1 | 改成「一位審稿人提出（作者在註腳中轉述）」 |
| 3 | B 過度推論 | 內容 | wiki/myths/myth-anxiety-causes-procrastination.md:14、41 | 迷思寫成「因為任務讓他們有壓力，所以他們逃避」，但本頁只檢驗**特質**層級的神經質。任務層級的焦慮（覺得任務令人焦慮）其實和拖延有強而一致的相關，所以小結會讓讀者以為「任務帶來的壓力和拖延無關」，和任務厭惡頁的結果衝突 | PDF p. 11 "Consistently and strongly, the more people dislike a task, the more they consider it effortful or anxiety producing, the more they procrastinate (r̄ = .40, K = 8)." | 把迷思限縮成「天生容易焦慮的人（神經質）比較會拖延」；在「研究怎麼說」加一行說明任務層級的焦慮和拖延有相關，連到 [[task-aversiveness\|任務厭惡]] |
| 4 | B 過度推論 | 內容 | wiki/myths/myth-anxiety-causes-procrastination.md:41；wiki/myths/myth-perfectionism.md:27–31 | 兩頁的小結把這些特質寫成幾乎可以排除，但作者在「未來研究」段落明確提醒：相關低的特質不應該馬上排除，可能是比較間接的因素，或只對部分人、部分情境重要 | PDF p. 19 "Future research, then, should not immediately dismiss these traits but rather should determine whether they are more distally related." | 在兩頁的小結各加一行 ⚪[理論推論]，附這句原文 |
| 5 | B 過度推論 | 內容 | wiki/concepts/procrastination-as-trait.md:41 | 「不代表不能改變；年齡越大越少拖延」：年齡結果是**不同年齡的人互相比較**的相關（而且群體層級不顯著），不能用來說同一個人會隨年齡改變。此句也沒有出處 | PDF p. 16 "The results, however, were not significant, ΔR2 = .01, F(1, 88) = .54, p = .47." | 刪掉「年齡越大越少拖延」這個推論，或改寫成「不同年齡的人比較時，年長者拖延較少（相關，不代表個人會隨年齡改變）」並附出處 |
| 6 | B 過度推論 | 內容 | wiki/concepts/procrastination-as-trait.md:16、40 | 雙胞胎研究的樣本**只有男性**同卵和異卵雙胞胎，頁面沒有寫，限制段只提到單一題目 | PDF p. 3 "asked 118 identical and 93 fraternal male twins reared in the same family to indicate the degree to which they were procrastinators." | 在第 16 行或限制段補上「樣本只有男性雙胞胎」 |
| 7 | B 過度推論 | 內容 | wiki/myths/myth-perfectionism.md:24 | 作者的詮釋（拖延者「比較不」可能是完美主義者）比統合分析數字更強：同頁第 19 行寫自我與他人導向完美主義 r̄ = −.03（幾乎無關）。並列沒有問題，但第 24 行用粗體強調「不」，讀者容易當成研究結論 | PDF p. 17 "For perfectionism, the results are informative," 接下頁碼後 "indicating that procrastinators are actually less likely, not more, to be perfectionists." | 拿掉粗體，並在同一行註明「這是作者的詮釋；統合分析的平均相關是 −.03」 |
| 8 | B 過度推論 | 內容 | wiki/strategies/goal-setting-and-deadlines.md:28 | 「截止日有效，但由別人設定的截止日更有效」寫成普遍事實，但它只是單一研究的發現 | PDF p. 19 "Ariely and Wertenbroch (2002) investigated goal setting (specifically, creating deadlines to prevent procrastination), finding that they were effective, but more effective when set by other people." | 改成「Ariely 和 Wertenbroch 的研究發現，截止日有效，由別人設定時效果更好」 |
| 9 | B 過度推論 | 內容 | wiki/myths/myth-work-better-under-pressure.md:43 | 小結「拖延的學生整體壓力反而比較大」寫成普遍結論，但它只來自單一研究（Tice & Baumeister, 1997；第 34 行標 🟡） | PDF p. 15 "tend to experience less stress early on, but more stress later on and more stress overall (Tice & Baumeister, 1997)." | 改成「一項追蹤整個學期的研究發現，拖延的學生整體壓力比較大」 |
| 10 | B 過度推論 | 內容 | wiki/myths/myth-anxiety-causes-procrastination.md:27–31 | 「害怕失敗」只寫作者的詮釋，漏掉統合分析數字：害怕失敗這一列（包含評價焦慮）r̄ = .18、K = 57。這和焦慮迷思直接相關，而且比特質焦慮的說法更貼近迷思 | PDF p. 12, Table 3，列：Fear of failure；註腳 "Includes fear of failure, evaluation anxiety, social perfectionism, and self-consciousness." | 補一行 🟢[統合分析] (相關)，用表格出處格式寫出 r̄ = .18, K = 57，並註明這一列包含評價焦慮 |
| 11 | C 白話摘要 | 內容 | wiki/concepts/temporal-motivation-theory.md:12 | 「遙遠的報告常常輸給眼前的娛樂，直到截止日逼近才反轉」來自 Thomas Delay 的例子，但第 52 行自己寫「只是理論示意，不能用來支持任何說法」。摘要用「常常」把它寫成普遍現象 | PDF p. 7 "In this example, the switch in motivational rank occurs on December 3rd, leaving just 12 days for concentrated effort." | 改成「依這個理論，遙遠的報告會輸給眼前的娛樂，直到截止日逼近才可能反轉」，去掉「常常」 |
| 12 | C 白話摘要 | 內容 | wiki/concepts/intention-action-gap.md:12 | 「計畫訂得越遠，落差越大；到了截止日前，拖延者反而會做得比原本打算的還多」寫成普遍規律，但頁內兩條都是 🟡 單一研究（第 25–26 行） | PDF p. 15 "It increases the further ahead that procrastinators plan their actions (i.e., 1 week versus 2; Steel, 2002a)." | 前面加「有研究發現」 |
| 13 | C 白話摘要 | 內容 | wiki/concepts/procrastination-outcomes.md:12 | 「拖延也和比較差的自評健康、財務狀況有關」和學業表現（統合分析）寫成同一個層級，但健康只來自 2 個研究，財務只來自 1 個研究（第 22、24 行標 🟡）。「可能讓人暫時好過一點」也只來自單一研究 | PDF p. 16 "Elliot found an even stronger negative relationship (−.42) between procrastination and financial well being." | 改成「少數單一研究發現，拖延也和比較差的自評健康、財務狀況有關」 |
| 14 | C 白話摘要 | 內容 | wiki/concepts/procrastination-as-trait.md:12 | 「隔了幾週甚至十年再測，結果都相當接近」：十年再測只來自單一研究（Elliot, 2002，第 19 行標 🟡） | PDF p. 3 "In addition, Elliot (2002) managed to obtain long-term test–retest data for 281 participants who took the Adult Inventory of Procrastination." | 改成「隔幾週再測結果相當接近，一項研究隔十年再測也是如此」 |
| 15 | C 白話摘要 | 內容 | wiki/concepts/impulsiveness-and-distractibility.md:12、16 | 摘要把「衝動的人比較受眼前誘惑吸引」寫成事實，但原文是理論推測，帶有 may 和 likely 這兩個保留語氣，第 16 行的中文也沒有保留 | PDF p. 6 "Impulsive people may be more likely to procrastinate, as they are likely beset with desires of the moment and focus their attention upon them (Blatt & Quinn, 1967)." | 摘要改成「理論上認為，這類人比較受眼前的誘惑吸引…」；第 16 行加上「可能」 |
| 16 | C 白話摘要 | 內容 | wiki/concepts/task-aversiveness.md:12 | 「單純討厭只會讓人想逃避，要再加上好處在很遠的未來，才會變成拖延」是理論主張（第 17 行標 ⚪），摘要寫成事實 | PDF p. 4 "By itself, it primarily predicts only task avoidance, not task delay." | 改成「理論上認為，單純討厭只會讓人想逃避…」 |
| 17 | C 白話摘要 | 內容 | wiki/concepts/conscientiousness-and-self-control.md:12 | 「在所有人格特質裡，和拖延關係最密切的是盡責性」：本頁沒有和其他特質比較的內容，這是摘要新加的說法 | 本頁只有盡責性 −.62、校正後約 −.75（PDF p. 14、p. 17），沒有和其他特質比較 | 刪掉「在所有人格特質裡」，或在本頁正文加一條附出處的比較 |
| 18 | C 白話摘要 | 內容 | wiki/concepts/procrastination-definition.md:12 | 「拖延不是什麼都不做」本頁沒有對應內容（小問題） | — | 刪掉，或改成「拖延的核心是把事情往後延」（對應第 16 行） |
| 19 | D 策略頁語氣 | 內容 | wiki/strategies/stimulus-control.md:12 | 「與其靠意志力抵抗誘惑，不如改變環境」：本頁沒有任何和意志力比較的證據，這種「不如」的說法接近推薦和保證 | PDF p. 18 "To prevent procrastination, people surround themselves with cues that confirm their goals and banish any sign that reminds them of temptation." | 改成「Steel 建議可以從環境下手：…」 |
| 20 | E 證據標記 | 內容 | wiki/concepts/procrastination-as-trait.md:17 | 「平均間隔 42 天的再測相關 .73」標 🟢[統合分析]，但原文只是找到 9 個研究後取平均，沒有列在統合分析的表格裡，頁面自己也寫「非正式統合分析」。標 🟢 是否恰當，請使用者決定 | PDF p. 3 "Nine short-term studies (N = 928) were located that had test–retest reliability data." | 二選一：保留 🟢 並維持「非正式」的註記；或在 AGENTS.md 定義「作者簡單平均多篇研究」該怎麼標 |
| 21 | F 可追溯性 | 內容 | wiki/concepts/intention-action-gap.md:18 | 「這個落差是雙曲折扣的必然結果」是重點說法，但沒有出處 | PDF p. 9 "In addition, a necessary outcome of hyperbolic time discounting is an intention–action gap (e.g., Loewenstein & Elster, 1992; Read, 2001)." | 附上 ⚪[理論推論] 和這句原文 |
| 22 | F 可追溯性 | 內容 | wiki/concepts/impulsiveness-and-distractibility.md:33 | 「衝動性相當穩定、很難直接改變」沒有出處；原文只寫 fairly stable，「很難直接改變」稍微推得太遠 | PDF p. 18 "It would be ideal to influence these characteristics directly, although as personality traits they are fairly stable." | 附上出處，並改成「作者認為這類特質相當穩定，因此建議改從環境下手」 |
| 23 | F 小問題 | 內容 | wiki/sources/steel-2007.md:40 | 中文列舉漏掉原句中的 task delay（任務延遲／獎懲的時間點） | PDF p. 1 "Strong and consistent predictors of procrastination were task aversiveness, task delay, selfefficacy, and impulsiveness, as well as conscientiousness and its facets of self-control, distractibility, organization, and achievement motivation." | 補上「任務延遲（task delay）」，並把新譯名加進術語對照表 |
| 24 | F 小問題 | 內容 | wiki/concepts/procrastination-outcomes.md:40 | 「形成循環」是 wiki 加上的說法，原文只說這些結果可能是比較間接的拖延原因 | PDF p. 15 "It is important to note that these outcomes may still represent more distal causes of procrastination, possibly increasing depression or decreasing selfefficacy, for example." | 刪掉「形成循環」 |
| 25 | 審查項目 4 爭議頁 | 內容 | wiki/sources/steel-2007.md:52–55；wiki/debates/（空） | 神經質在 p. 11 和 p. 17 的說法不一致，已在來源頁並列（沒有選邊，這點正確），但沒有建爭議比較頁。因為兩種說法出自同一篇，是否需要建爭議頁請使用者決定 | PDF p. 11 "Despite generating a weak positive correlation (r̄ = .24, K = 59), it is at best very weakly associated with procrastination." 對照 PDF p. 17 "were not significantly related, thus demonstrating discriminant validity." | 二選一：維持只在來源頁並列；或建 `debates/neuroticism-and-procrastination.md`，等之後的來源一起比較 |

**沒有發現問題的項目**

- 相關寫成因果：所有 🟢/🟡 行都沒有使用因果用詞；各頁的限制段也都寫了「不能說…導致…」。
- 🔴 通俗說法當證據：目前沒有 🔴 內容。
- 策略頁保證有效：三頁都寫了「不能保證有效」，也標明沒有統合分析和效果量。唯一的語氣問題是 #19。
- 抽查的英文原句、頁碼、數字，和 PDF 文字都一致；Table 1 的變項對應（temporal-motivation-theory.md:28–33）也正確。
