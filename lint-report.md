# Lint 報告：2026-12-01 00:48

## 摘要
- 🧮 腳本檢查：0 個問題（格式類 0、內容類 0）；另有 0 個警告（不影響結果）

## 問題列表
（沒有問題）

## 🧑‍⚖️ AI 審查

### Rozental & Carlbring (2014)，加上 4 個主題頁和 3 個爭議頁

審查日期：2026-11-30
**範圍的判斷**：指令開頭寫「對照 Rozental et al. (2018) 的 PDF」，但後面寫「除了引用 Rozental & Carlbring (2014) 的頁面」，而且最新一次 ingest（commit e3dab39）是 Rozental & Carlbring (2014)，Rozental et al. (2018) 上一輪已經審查並修正過。所以本次以 `raw/2014-rozental-carlbring-understanding-treating.pdf` 為主，審查所有以 `(Rozental & Carlbring, 2014` 引用的頁面（19 頁，共 49 行引用）；這次 ingest 改到、和 Rozental et al. (2018) 有關的行也一併檢查。另外完整審查 4 個主題頁和 3 個爭議頁，對照各自的 raw/ 原文。
結果：14 個問題，全部屬於「內容」類，**怎麼修由使用者決定**。依嚴重程度排序：A 說話者 → B 過度推論或遺漏衝突 → C 白話摘要 → F 小問題。

| # | 檢查項目 | 類別 | 位置 | 問題 | 原文依據 | 建議修法 |
|---|---|---|---|---|---|---|
| 1 | A 說話者（上一輪修正被改回） | 內容 | wiki/strategies/psychological-treatments.md:46；wiki/topics/improving-procrastination.md:32 | 上一輪已改成「Rozental et al. (2018) 引用 Rozental & Carlbring (2014) 的論點」，這次 ingest 又改成「Rozental et al. (2018) 的作者主張，並引用 Rozental & Carlbring (2014)」，同時標 `［轉述：…］`，再次違反 §1.2c（「作者主張」只能用在作者自己的論點） | Rozental et al., 2018, PDF p. 11 "…as well as stimulus control and implementation intentions (sensitivity to delay; Rozental and Carlbring, 2014)." | 改回「Rozental et al. (2018) 引用 Rozental & Carlbring (2014) 的論點：…」 |
| 2 | A 說話者 | 內容 | wiki/concepts/temporal-motivation-theory.md:53；wiki/sources/rozental-carlbring-2014.md:35 | 「作者主張，時間動機理論可以整合地解釋拖延」：原文正文寫明這是 Steel & König (2006) 提出的，摘要用的是被動語態 | PDF p. 10 "TMT is proposed by Steel and König (2006) as an integrated account of motivation" | 改成「作者轉述 Steel & König (2006) 的論點：…」，加 `［轉述：Steel & König 2006］` |
| 3 | A 說話者 | 內容 | wiki/concepts/temporal-motivation-theory.md:54、57；wiki/strategies/goal-setting-and-deadlines.md:36 | 三行都寫「作者主張」，卻同時標 `［轉述：…］`。第 57 行（每個人受各變項影響的程度不同）和 goal-setting 第 36 行（長期目標要拆成子目標）的原句，都以引用 Steel (2012)、Steel & König (2006) 作結，是轉述 | PDF p. 5 "individuals are likely to determine the utility or benefit of a commitment differently depending on the influence of each variable (Steel, 2012)." ；PDF p. 8 "Furthermore, goal setting should always be accompanied by dividing long-term goals into subgoals since this helps the individual with issues related to time management (Steel & König, 2006)" | 第 57 行和 goal-setting 第 36 行改成「作者轉述 X 的論點」。第 54 行「應先做個案概念化」是作者自己的結論，但「拖延可能由不同變項造成」引用 Steel (2007) 和 van Eerde (2003)，建議拆成兩行：作者主張一行、轉述一行 |
| 4 | A 說話者（不確定） | 內容 | wiki/myths/myth-anxious-personality.md:32 | 寫成「這兩位作者轉述另一項研究，用焦慮…來解釋這個相關」，並標 `［轉述：Hettema et al. 2006］`。但 Hettema et al. (2006) 從原文看是用來描述神經質的內容，「could explain」比較像作者自己的推測；原文沒有說 Hettema 研究了拖延 | PDF p. 3 "Neuroticism involves the tendency to experience feelings of anxiety and depression, as well as to be more self-conscious and worrisome, which could explain the relation with procrastination (Hettema, Neale, Myers, Prescott, & Kendler 2006)." | 改成「作者寫道（引用 Hettema 等人 2006 描述神經質），神經質包含焦慮、憂鬱、擔心的傾向，這可能可以解釋它和拖延的相關」，不要寫成「轉述另一項研究」 |
| 5 | B 過度推論 | 內容 | wiki/concepts/procrastination-as-trait.md:26 | 用 Johansson et al. (2023) 的純粹拖延量表（PPS）再測結果，和 Rozental & Carlbring (2014) 的「這些量表都沒有評估過再測信度」並列，好像兩者矛盾。但原文的「這些量表」**不包括 PPS**：PPS 是在那句之後才另外介紹的新量表。真正互相矛盾的只有 Steel (2007) 轉述的成人拖延量表 10 年再測 | PDF p. 10 "Hence, Steel (2010) reviewed the psychometric properties of all of the available self-report measures of procrastination using factor analysis, suggesting a new outcome measure" | 刪掉 Johansson 那半句，或改成「Johansson et al. (2023) 報告的是另一個量表（PPS）的再測相關，PPS 不在 Rozental & Carlbring 列出的量表裡」 |
| 6 | B 遺漏差異 | 內容 | wiki/sources/rozental-carlbring-2014.md:41–48 | 「和其他來源的說法差異」只列了用詞差異，漏了兩個**數字的轉述錯誤**：(a) 本文把 r = −.35 說成「特別是成就需求」，但 Steel (2007) 的 −.35 是成就需求加內在動機合併，單看成就需求是 −.44；(b) 本文把財務狀況 r = −.42 寫成 Steel (2007) 的結果，但 Steel (2007) 寫明這是 Elliot 的單一研究 | PDF p. 4 "the need for achievement in particular—is, for instance, moderately correlated with procrastination (r = −.35)" ；PDF p. 7 "In terms of financial well-being, the relation with procrastination is moderate (r = −.42) (Steel, 2007)" ；對照 Steel, 2007, PDF p. 15 "Results dealing specifically with need for achievement suggest an even higher correlation of −.44 (K = 17)." 和 PDF p. 16 "Elliot found an even stronger negative relationship (−.42) between procrastination and financial well being." | 在差異清單補這兩項，並註明 wiki 不使用本文轉述的這兩個數字 |
| 7 | B 只列一面 | 內容 | wiki/debates/procrastination-performance-link.md:24–27、39–42 | 說法 B 只列了「小而且不一致」，漏了 Rozental & Carlbring (2014) 自己文中兩種不同的寫法：摘要寫拖延對表現有負面影響，正文寫拖延不一定和較差的表現有關。依新規則，列出某類說法時要列全部 | PDF p. 1 "Procrastination has a negative impact on performance and is associated with poorer mental health." ；PDF p. 7 "but procrastination might not necessarily be related to lower performance." | 在說法 B 補這兩行 ⚪，並在「差異」寫明本文摘要和正文的寫法不同 |
| 8 | B 遺漏衝突 | 內容 | wiki/debates/tmt-vs-mood-regulation.md:35–52 | 第 2 點「焦慮扮演什麼角色」只有 Steel 和 Sirois & Pychyl 兩方；這次 ingest 進來的 Rozental & Carlbring (2014) 對神經質提出不同的解釋（焦慮、擔心的傾向，而不是 Steel 說的衝動性），只並列在迷思頁，沒有加進爭議頁 | PDF p. 3（同 #4 的原句） | 在第 2 點補「說法 C：Rozental & Carlbring (2014)」，並在「兩邊關注的層面」說明；或另建爭議頁（見 #9） |
| 9 | B 遺漏爭議頁 | 內容 | wiki/myths/myth-anxious-personality.md:31–33；wiki/concepts/procrastination-as-trait.md:22–26；wiki/topics/what-is-procrastination.md:33 | 兩個衝突只在概念頁、迷思頁並列，沒有爭議頁（AGENTS.md §10：衝突要更新爭議頁）：(a) 神經質和拖延的相關怎麼解釋（Steel：衝動性；Rozental & Carlbring：焦慮傾向）；(b) 成人拖延量表有沒有再測資料（Steel 轉述 10 年再測；Rozental & Carlbring：沒有評估過）。主題頁 what-is-procrastination 的「相關爭議」也還寫「目前尚無」 | PDF p. 10 "However, although examined in terms of their internal consistency, none of these self-report measures have been evaluated with regard to their test-retest reliability." ；對照 Steel, 2007, PDF p. 3 "In addition, Elliot (2002) managed to obtain long-term test–retest data for 281 participants who took the Adult Inventory of Procrastination." | 由使用者決定：為 (a)(b) 各建爭議頁（性質都是「本 wiki 的比較」），或併入 #8；what-is 主題頁補上連結 |
| 10 | C 白話摘要 | 內容 | wiki/topics/what-is-procrastination.md:12 | 「一篇回顧指出常用量表的再測信度還沒有被**充分**評估」比原文弱（原文是「都沒有評估過」），而且沒有提到這和 Steel (2007) 轉述的 10 年再測互相矛盾；讀者會以為 Steel 的穩定性結論被推翻了 | PDF p. 10（同 #9 的原句） | 改成「一篇回顧寫道常用量表都沒有評估過再測信度，但 Steel 轉述了其中一個量表的長期再測資料，兩者並列於…」 |
| 11 | C 說話者（摘要） | 內容 | wiki/topics/why-we-procrastinate.md:12；wiki/concepts/biases-and-heuristics.md:12 | 主題頁寫「一篇回顧也認為，…決策偏誤可能和拖延有關」，概念頁摘要寫「作者特別點出計畫謬誤和未來折扣」。但正文（biases-and-heuristics.md:22）寫明這是作者轉述 Steel & König (2006) 的論點，摘要沒有寫 | PDF p. 6 "In particular, planning fallacy and future discounting are assumed to be related to procrastination" | 改成「一篇回顧轉述的論點認為…」 |
| 12 | C 摘要過度推論 | 內容 | wiki/topics/improving-procrastination.md:12 | 「從最小的努力開始…主要是理論推論，有一些研究支持」：「從最小的努力開始」在原文只轉述一本自助書（Burka & Yuen, 2008）的建議，沒有引用任何研究 | PDF p. 8 "Prescribing the minimal amount of effort the individual is willing to exert could be implemented as a means of overcoming the feelings that cause procrastination (Burka & Yuen, 2008)" | 把「從最小的努力開始」移出「有一些研究支持」那句，改成「一篇回顧轉述的建議，沒有研究證據」 |
| 13 | C 摘要不完整 | 內容 | wiki/strategies/other-strategies.md:12 | 這次 ingest 加了 Rozental & Carlbring (2014) 的內容（例行程序、融合、逐步接觸、從最小的努力開始），但摘要還是只寫 Steel 和 Sirois & Pychyl 的方向 | — | 摘要補一句「一篇敘述性回顧也轉述了逐步接觸逃避的事、從最小的努力開始等建議（理論推論，沒有效果量）」 |
| 14 | F 小問題 | 內容 | wiki/strategies/psychological-treatments.md:83；wiki/concepts/biases-and-heuristics.md:26 | (a) 「當時只有一個隨機對照試驗，因此沒有足夠證據」附的 p. 11 原句只支持後半句，前半句在 p. 10；而且那一個試驗是兩位作者自己的研究（爭議頁有標，策略頁沒有）。(b) 「看輕未來的獎勵和時間動機理論、現在與未來的自己相近」是 wiki 自己的整理，沒有標明 | PDF p. 10 "In fact, there currently exists only one randomized controlled trial investigating treatment interventions for procrastination (Rozental & Carlbring, 2013)" | (a) 拆成兩行，前半句附 p. 10 原句並標 `［原始研究：Rozental & Carlbring 2013］`；(b) 改成「本 wiki 的整理：…」 |

**主題頁和爭議頁的整體檢查**

- **摘要和正文一致**：大致一致；不一致的地方見 #10–#13。
- **沒有偏向某一篇**：主題頁對各來源的描述大致平衡，都寫了「大多是相關研究」。爭議頁都寫明性質是「本 wiki 的比較」，標記差異的說明也正確。偏向的風險在 #7（只列 Rozental & Carlbring 的一種寫法）和 #10（只寫回顧的質疑，沒寫對立的資料）。
- **已並列的衝突是否都有爭議頁**：沒有，見 #8、#9。
- **未發表研究或單一研究說成定論**：沒有發現。主題頁提到的未發表研究（失去做事的樂趣）有標「未發表」，追蹤研究寫「一項」，心理治療寫明「頂多是暫定的」。
- **策略頁寫成保證有效**：沒有發現。三個策略頁都寫了「不能保證有效」，Rozental & Carlbring 的建議都標 ⚪ 並寫「應該」「可能」。

**沒有發現問題的項目**

- 證據標記：Rozental & Carlbring (2014) 的 49 行引用全部標 ⚪，沒有研究設計標記，符合 `empirical: false`。
- 轉述的研究：Steel (2010)、Steel (2012) 都寫明不在 raw/ 裡；Rozental & Carlbring 用因果語氣寫的健康結果（contributing to、leading to），wiki 都改寫成「有關」。
- 兩篇 Rozental 的文章分開引用，沒有合併；作者重疊也寫在來源頁。
- 抽查的原句和頁碼都和 PDF 一致。

### Rozental et al. (2018)

已依本段報告修正，見 `wiki/log.md` 和 commit 731cc77。

審查日期：2026-11-30
範圍：`wiki/` 中所有以 `(Rozental et al., 2018` 引用的頁面（8 頁，共 49 行引用），加上連到這些頁面的 4 個主題頁。對照 `raw/2018-rozental-et-al-treatment-meta-analysis.pdf`（`pdftotext` 逐頁抽取）。另外特別檢查兩件事：轉述的研究有沒有被當成 raw/ 裡的來源，以及策略頁有沒有誇大效果。
結果：12 個問題，全部屬於「內容」類，**怎麼修由使用者決定**。依嚴重程度排序：A 說話者或標註錯誤 → B 過度推論或誇大 → F 可追溯性與小問題。

| # | 檢查項目 | 類別 | 位置 | 問題 | 原文依據 | 建議修法 |
|---|---|---|---|---|---|---|
| 1 | A 說話者 | 內容 | wiki/strategies/psychological-treatments.md:38；wiki/concepts/temporal-motivation-theory.md:51 | 寫「作者主張」，卻又標 `［轉述：Rozental & Carlbring 2014］`，兩者互相矛盾（§1.2c：「作者主張」只能用在作者自己的論點）。CBT 技巧和四個變項的對應，原文是引用 Rozental & Carlbring (2014)。另外，Rozental & Carlbring (2014) **就在 raw/ 裡**（尚未 ingest），不是只能轉述的外部研究 | PDF p. 11 "Targeting these aspects could therefore be perceived as important, and CBT usually provides corresponding interventions, e.g., value-directed behavior and goal-setting (value), modeling and behavioral experiments (expectancy), sub-goals and behavioral activation (timing), as well as stimulus control and implementation intentions (sensitivity to delay; Rozental and Carlbring, 2014)." | 改成「作者轉述 Rozental & Carlbring (2014) 的論點：…」，保留標註；ingest 第 5 篇時改成直接引用那篇 |
| 2 | A 標註類型 | 內容 | wiki/concepts/procrastination-definition.md:25；wiki/myths/myth-work-better-under-pressure.md:32 | Steel (2010) 是**研究發現**（empirical evidence has concluded），卻標成論點用的 `［轉述：Steel 2010］`。中文也寫成「實證研究的結論是」，把一項研究寫成通則。迷思頁「喚起型（為了刺激而拖延）」的括號說明是 wiki 自己加的，原文沒有解釋。（好的一面：兩頁都寫明 Steel (2010) 不在 raw/ 裡，沒有被當成 raw/ 的來源） | PDF p. 2 "Although having been conceptualized as involving different types of delay, i.e., arousal, avoidant, and decisional procrastination, empirical evidence has concluded that it consists of only one single underlying factor defined as dysfunctional delay (Steel, 2010)." | 改成 `［原始研究：Steel 2010］`，中文改成「Rozental et al. (2018) 轉述一項研究（Steel 2010）發現…」。注意中文**不要寫成 `(Steel, 2010`**（有逗號），否則 lint #15 會把它當成引用鍵；拿掉括號說明，或另附出處 |
| 3 | B 過度推論 | 內容 | wiki/strategies/goal-setting-and-deadlines.md:12、33、40 | 效果量 −0.40 到 1.42 的範圍，涵蓋的是**自我控制、自我監控和目標設定**三種隨機對照試驗，wiki 卻寫成目標設定本身的結果（摘要和限制都寫「直接針對拖延做目標設定的隨機對照試驗…結果差異很大」）。另外「5 項研究」是 wiki 自己數引用得到的，原文沒有寫這個數字（違反 AGENTS.md §2 第 3 條） | PDF p. 2 "The only randomized controlled trials that have implemented a motivational or volitional standpoint more directly include self-control (Lopez and Wambach, 1982; Davis, 1984), self-monitoring (Pfister, 2002), and goal-setting (Mühlberger and Traut-Mattausch, 2015; Muñoz-Olano and Hurtado-Parrado, 2017)." | 改成「從動機或意志角度直接針對拖延的隨機對照試驗（自我控制、自我監控、目標設定），效果從 −0.40 到 1.42…」，刪掉「5 項」；摘要和限制也一併改 |
| 4 | B 誇大＋E 標記 | 內容 | wiki/strategies/psychological-treatments.md:47 | 「治療對情緒調節、考試焦慮、憂鬱、焦慮和生活品質有小到中等的效果」標 🟢[統合分析] (描述)，但作者明確說次要結果**沒有合併計算**，所以不是統合分析的結果；(描述) 也不是效果的研究設計。而且憂鬱、焦慮、生活品質只來自**一項研究**（第一作者團隊的 Rozental et al., 2015a），多數比較不顯著（焦慮和考試焦慮全部不顯著） | PDF p. 5 "a synthesis of the results was not feasible." ；PDF p. 8 "This is presently the only study that has assessed the effects of a psychological" | 改標 ⚪[理論推論]（作者對個別研究的整理），寫成「作者整理個別研究的結果…；其中憂鬱、焦慮、生活品質只來自一項研究，多數比較不顯著」 |
| 5 | B 只寫一面 | 內容 | wiki/strategies/psychological-treatments.md:49 | 只寫自尊的結果偏向對照組，漏了完美主義也偏向對照組（Larson, 1992）。另外依新的範本規則，作者對這個結果的回應（可能只是量表或樣本的隨機變異）也要寫出 | PDF p. 9 "In addition, the results seemed to go in an opposite direction in two studies exploring the effects for perfectionism and self-esteem, i.e., favoring control" | 改成「兩項研究在完美主義和自尊上的結果偏向對照組」，附這句；另加一行作者的回應（p. 11 "might just represent an artifact of the self-report measures being used or the random variation in the samples included."） |
| 6 | B 只寫一面 | 內容 | wiki/strategies/psychological-treatments.md:29 | 發表偏誤只寫了讓人放心的一面（Egger 檢定不顯著），漏了作者也提到的：漏斗圖看起來有些不對稱，而且只有一個納入研究事先註冊 | PDF p. 5 "Performing a visual inspection suggested some funnel plot asymmetry." ；PDF p. 12 "This is particularly relevant given that only one of the included studies was pre-registered as a clinical trial (Rozental et al., 2015a)." | 補兩行；保留作者的整體判斷（風險相當低），讓兩面並列 |
| 7 | B 過度推論 | 內容 | wiki/topics/improving-procrastination.md:12、31；wiki/strategies/goal-setting-and-deadlines.md:21 | 主題頁寫「其他策略都沒有統合分析支持」，目標設定頁也寫「沒有統合分析支持」。但自我控制、自我監控、目標設定的隨機對照試驗**有被納入**這篇統合分析的整體效果（見 Table 1），只是沒有單獨的合併結果。另外主題頁第 31 行「CBT 常用的技巧可以對應到…四個變項」寫成事實，原文是作者引用 Rozental & Carlbring (2014) 的論點 | PDF p. 11 "In addition, it should be noted that several of the other studies that were explored used specific interventions that are often employed as part of CBT, such as self-monitoring, and goal setting techniques." | 改成「這些策略沒有單獨的統合結果；部分目標設定、自我控制和自我監控的研究被納入心理治療的整體統合分析」；第 31 行改成「Rozental 等人引用的論點認為…」 |
| 8 | B 講錯 | 內容 | wiki/sources/rozental-et-al-2018.md:44 | 「作者把心理治療的**效果**和時間動機理論的四個變項對應起來」不對：原文對應的是 CBT 的**技巧**，不是效果，也沒有檢驗各變項的效果 | PDF p. 11（同 #1 的原句） | 改成「作者轉述 Rozental & Carlbring (2014) 的論點：CBT 常用的技巧可以對應到 Steel (2007) 提出的四個變項」 |
| 9 | F 名稱衝突（預防） | 內容 | wiki/sources/rozental-et-al-2018.md:55 附近 | 原文在 p. 11–12 引用了**另一篇** Rozental et al. (2018)（網路 CBT 和團體 CBT 的隨機試驗），和本 wiki 的引用鍵 `Rozental et al., 2018` 同名同年。目前 wiki 沒有使用那篇的結果，但之後很容易混淆 | PDF p. 12 "Some evidence of this was provided by Rozental et al. (2018), in which participants in group treatment fared better in the long-run than those only receiving an unguided intervention format" | 在來源頁限制段加一行說明；之後若要引用，寫成 `［原始研究：Rozental et al. 2018 團體治療試驗］`，並在中文寫明「另一篇同名研究」 |
| 10 | F 可追溯性 | 內容 | wiki/strategies/psychological-treatments.md:16 | 「做法」對心理治療的寬鬆定義沒有出處 | PDF p. 3 "using a very broad definition of psychological treatments to identify studies where some form of intervention has been delivered in a pre-specified and coherent fashion." | 附 ⚪[理論推論] 和這句原文 |
| 11 | F 利益關係 | 內容 | wiki/strategies/psychological-treatments.md:42–43 | 策略頁唯一舉的單一研究例子（Rozental et al., 2015a，中到大的效果）是第一作者團隊自己的研究，來源頁寫了，策略頁沒有寫 | PDF p. 11 "The only study that has explicitly developed its treatment in accordance with these variables is performed by Rozental et al. (2015a), warranting further exploration and replication by an independent group of researchers." | 在第 42 行下補一句「這是本文第一作者團隊的研究，作者也建議由獨立團隊重複驗證」 |
| 12 | F 限制段漏列 | 內容 | wiki/sources/rozental-et-al-2018.md:46–56 | 作者自己列的限制漏了三項，而且依新的範本規則，作者的回應也要寫：(a) 只有一人做文獻搜尋，灰色文獻沒找（作者回應：無法取得的博士論文樣本小、偏誤高，影響不大）；(b) 只納入和無治療組比較的研究，排除了 14 個研究（作者回應：不同對照組不建議放在同一個統合分析）；(c) 納入標準很寬，造成異質性。第 53 行「各研究用的量表差異很大」也沒有出處 | PDF p. 12 "However, given that only AR conducted the search, some studies might have been missed out." ；PDF p. 12 "However, as a consequence, a total of 14 studies were excluded from the quantitative synthesis, some of which might have been informative with regard to their benefits for treating procrastination." | 補三行 ⚪，每行下附作者的回應；第 53 行附 p. 12 "Lastly, the use of self-report measures varied greatly between the included studies" |

**特別檢查的結果**

- **轉述的研究被當成 raw/ 來源**：沒有發現。Steel (2010) 在來源頁、定義頁和迷思頁都寫明不在 raw/ 裡、和 Steel (2007) 是不同篇。問題只在標註類型（#2）。但要注意兩件反方向的事：Rozental & Carlbring (2014) 其實在 raw/ 裡（#1）；原文另外引用了一篇同名同年的 Rozental et al. (2018)（#9）。
- **策略頁誇大效果**：psychological-treatments.md 的整體寫法很保守（摘要和限制都寫了「不能保證有效」、CBT 合併時不顯著、中等效果頂多是暫定的）。誇大的地方集中在次要結果（#4）和只寫一面的地方（#5、#6）。goal-setting 頁的問題是把三種介入的結果算到目標設定上（#3）。

**沒有發現問題的項目**

- 統合分析的主要數字（g = 0.34、CBT 0.35 和 0.55、異質性、Egger 檢定、92% 的盲化偏誤風險）都標 🟢，研究設計 (實驗) 或 (描述) 正確；作者的形容（small、quite modest、tentative at best）都標 ⚪ 並附原句。
- 盛行率頁的「最多約 20%」標 🟡 (描述) 並附原始研究，也註明了和 Steel (2007) 引用的研究都有 Ferrari 參與。
- outcomes 頁的兩行都標 ⚪，正確呈現作者的轉述和「幾乎都來自自評量表的相關」。
- 抽查的原句和頁碼都和 PDF 一致。

### Johansson et al. (2023)

已依本段報告修正，見 `wiki/log.md` 和 commit 6547fe2。

審查日期：2026-11-30
範圍：`wiki/` 中所有以 `(Johansson et al., 2023` 引用的頁面（5 頁，共 36 行引用），加上連到這些頁面的 2 個主題頁（consequences-of-procrastination、what-is-procrastination）。對照 `raw/2023-johansson-et-al-procrastination-health.pdf`（`pdftotext` 逐頁抽取）。審查的是尚未 commit 的 ingest 版本。
結果：7 個問題，全部屬於「內容」類，**怎麼修由使用者決定**。依嚴重程度排序：B 過度推論或翻譯不符 → C 白話摘要 → E 證據標記 → F 可追溯性與小問題。這次沒有發現講反、說話者歸屬錯誤或策略頁的問題（沒有策略頁引用本篇）。

| # | 檢查項目 | 類別 | 位置 | 問題 | 原文依據 | 建議修法 |
|---|---|---|---|---|---|---|
| 1 | B 翻譯和原句不符 | 內容 | wiki/concepts/procrastination-outcomes.md:50 | 中文寫「雖然關聯不強，拖延可能和健康的許多面向都有關」，但附的原句講的是另一件事：**介入拖延**不太可能對單一健康結果有大的效果，但可能有許多小的效果。這是作者對介入效果的推測，本研究沒有檢驗介入。中文對應的其實是前一句 | 前一句 PDF p. 8 "Still, even though the associations are not very strong, it seems that procrastination could have associations with many different aspects of health, including mental health, physical pain, lifestyle behaviors, and psychosocial health factors." | 把原句換成這句。若要保留介入那句，另寫一行「作者推測，介入拖延可能對許多健康結果有小的效果（本研究沒有檢驗介入）」 |
| 2 | B 只寫一面 | 內容 | wiki/sources/johansson-et-al-2023.md:50；wiki/concepts/procrastination-outcomes.md:80 | 限制段只寫「未測量的干擾因子可能解釋掉這些關聯」，沒有寫作者緊接著的兩點：(a) 這種干擾必須和拖延、結果都有中度關聯，而且已控制大量干擾因子；(b) 控制先前的拖延程度後結果相似。讀者會以為限制比作者評估的更嚴重 | PDF p. 8 "Given the large number of confounders adjusted for in these analyses, it is likely that a substantial proportion of any unmeasured confounding is already accounted for in our analyses." | 在來源頁第 50 行下補一行 ⚪，附這句原文；另可補敏感度分析，附 p. 8 "Controlling for prior procrastination levels gave results similar to those in the main analysis, limiting the risk of reverse causality and unmeasured confounding" |
| 3 | C 白話摘要／可追溯性 | 內容 | wiki/concepts/procrastination-health-model.md:12、57 | 摘要寫「也沒有檢驗壓力的中介角色」，第 57 行寫「沒有檢驗模型的中介路徑」。原文沒有這樣的說法，這是 wiki 從「沒看到中介分析」推出的負面陳述。原文的設計是把壓力當成 16 項結果之一，而且刻意讓共變項不當中介 | PDF p. 4 "All covariates were measured at prebaseline to ensure that none were mediators between procrastination and the outcomes." | 改成「這項研究把壓力當成健康結果之一，原文沒有報告中介分析」，並附 p. 1 原句 "Sixteen self-reported health outcomes were assessed at the 9-month follow-up." |
| 4 | F 可追溯性 | 內容 | wiki/sources/johansson-et-al-2023.md:33、53；wiki/concepts/procrastination-outcomes.md:33 | 「健康結果共 16 項，都是自評」「拖延和健康結果都是自評」這些說法有數字或屬於重點，卻沒有出處（因為沒有引用鍵，lint 抓不到） | PDF p. 1 "Sixteen self-reported health outcomes were assessed at the 9-month follow-up." | 在來源頁第 33 行附 🟡[單一研究] (描述) 和這句原文；第 53 行和 outcomes 第 33 行改成連到來源頁 |
| 5 | F 限制段漏列 | 內容 | wiki/sources/johansson-et-al-2023.md:46–55 | 作者自己列的兩項限制沒有收錄：(a) 沒回覆追蹤的人，先前的健康結果比較差，可能影響外部效度（作者認為不影響內部效度）；(b) 部分結果的測量誤差可能讓關聯被低估 | PDF p. 8 "There were, however, small differences in prebaseline characteristics, especially prior outcome levels, between responders and nonresponders, which could affect external validity" | 補兩行 ⚪；(b) 可附 p. 8 "misclassification may have attenuated the observed associations for some of the outcomes." |
| 6 | E 證據標記 | 內容 | wiki/concepts/procrastination-outcomes.md:47 | 「效果最大的憂鬱症狀也只有 0.13 個標準差」標 ⚪，但這句的主體是本研究的結果數字，只是加上作者的形容 only。依「看這一句話本身」的規則，也可以標 🟡[單一研究] (縱貫相關)。請使用者決定 | PDF p. 8 "For instance, a 1-SD increase in procrastination was associated with a mean increase in subsequent depression symptoms of only 0.13 SDs, and many of the associations were weaker than this." | 二選一：改標 🟡 (縱貫相關)；或維持 ⚪，在 citation-and-tags.md 寫明「作者對自己結果的形容標 ⚪」 |
| 7 | F 小問題 | 內容 | wiki/concepts/procrastination-outcomes.md:47 | 「效果最大的憂鬱症狀」不準確：Table 2 裡 β 只能和 β 比（憂鬱 0.13 是三項 β 裡最大的）；RR 是另一種指標，不能和 β 比大小。原句說的是 "many of the associations were weaker than this"，不是「最大」 | PDF p. 8（同 #6） | 改成「作者舉例：憂鬱症狀只增加 0.13 個標準差，很多關聯比這更弱」 |

**沒有發現問題的項目**

- 證據標記：本研究的結果都標 🟡[單一研究] (縱貫相關)，樣本描述標 (描述)，作者詮釋和前言背景標 ⚪，和來源頁第 25 行的說明一致（#6 為可討論的例外）。
- 相關寫成因果：沒有發現。來源頁和 outcomes 頁都寫了「不能說拖延導致健康變差」，也引用了作者「因果假設不太可能完全成立」的說法。
- 說話者：definition 頁和 health-model 頁的 `［轉述：…］` 用法正確；依參考文獻，第 12、17 號確實是 Sirois (2007) 和 Sirois, Melia-Gordon, & Pychyl (2003)。
- 單一研究寫法：摘要、主題頁和 trait 頁都寫成「一項研究」「一項追蹤研究」，也寫了作者形容關聯「很弱」。
- 抽查的原句、表格列名和 Table 2 的數字都和 PDF 一致。

### Sirois & Pychyl (2013)

已依本段報告修正，見 `wiki/log.md` 和 commit 614d0ac。

審查日期：2026-11-30
範圍：`wiki/` 中所有以 `(Sirois & Pychyl, 2013` 引用的頁面（12 頁，共 53 行引用），加上連到這些頁面的 4 個主題頁（依 `docs/lint-spec.md` §2 的新規則）。對照 `raw/2013-sirois-pychyl-mood-regulation.pdf`（`pdftotext` 逐頁抽取）。
結果：15 個問題，全部屬於「內容」類，**怎麼修由使用者決定**。依嚴重程度排序：A 講反或歸屬錯誤 → B 過度推論 → C 白話摘要 → D 策略頁語氣 → F 可追溯性與小問題。證據標記沒有發現錯誤。

| # | 檢查項目 | 類別 | 位置 | 問題 | 原文依據 | 建議修法 |
|---|---|---|---|---|---|---|
| 1 | A 歸屬錯誤 | 內容 | wiki/myths/myth-anxious-personality.md:39；wiki/debates/tmt-vs-mood-regulation.md:41；wiki/concepts/mood-regulation-perspective.md:20 | 「厭惡的任務引起焦慮和擔心，逃避是為了躲開負面情緒」被寫成 Sirois & Pychyl 自己的主張（迷思頁寫「主張」，爭議頁放在「說法 B」）。原文是作者在轉述 **Tice 和 Bratslavsky (2000)** 的論點，前文是 "They argue"，這句用 "the argument is" 帶出 | PDF p. 8 "In terms of procrastination, the argument is that aversive tasks lead to anxiety and worry, and that task avoidance is a strategy to avoid this negative mood." | 三處都改成「Sirois & Pychyl 轉述 Tice 和 Bratslavsky (2000) 的論點：…」，並加上 `［原始研究：Tice & Bratslavsky 2000］` |
| 2 | A 過度推論 | 內容 | wiki/myths/myth-anxious-personality.md:66；wiki/debates/tmt-vs-mood-regulation.md:39–46 | 小結寫「Sirois 和 Pychyl 主張面對任務時的焦慮是拖延的機制」，爭議頁第 2 點也只列這一面。但作者在同一篇明確保留：負面情緒可能**不是唯一**的動機，失去做事的樂趣也有關（見情緒調節觀點頁第 44–45 行） | PDF p. 15 "suggesting that just feeling bad about a task may not be the only motivation to avoid it through procrastination." | 小結改成「Sirois 和 Pychyl 認為面對任務時的負面情緒是拖延的機制之一，但也指出它可能不是唯一動機」；爭議頁「說法 B」補一行附這句原文 |
| 3 | B 過度推論 | 內容 | wiki/debates/tmt-vs-mood-regulation.md:16、18–29 | 爭議頁把兩篇寫成對立的兩方（「兩者在以下三點的說法不同」），但 Sirois & Pychyl **全文沒有提到時間動機理論**，而且把 Steel (2007) 的統合分析當成背景引用。第 1 點的「對立」是 wiki 自己的並列，不是兩篇作者之間的爭論。作者批評「只是相關、缺少歷程解釋」的對象是人格特質和任務特性的研究，不是 TMT | PDF p. 6 "As reviewed in meta-analyses conducted by VanEerde (2003) and Steel (2007), measures of procrastination share variance with some core personality traits, particularly Conscientiousness of the Big Five" | 在「爭議是什麼」加一行：Sirois & Pychyl 沒有直接討論 TMT，第 1 點是兩種解釋的重點不同，不是作者之間的爭論。第 1 點標題可考慮改成「解釋的重點」 |
| 4 | B 過度推論 | 內容 | wiki/concepts/mood-regulation-perspective.md:12、32；wiki/concepts/procrastination-outcomes.md:49 | 「優先修復短期情緒，常常讓人之後更難受」寫成通則（摘要寫「往往」），但作者在這裡引用的證據只有**一項**追蹤研究（Tice & Baumeister, 1997） | PDF p. 9 "Not only does the procrastination potentially undermine performance with a hasty effort at the last minute, but as Tice and Baumeister (1997) have demonstrated, the overall level of negative affect is likely to be even greater than if we had worked on the task all along." | 在第 32 行和 outcomes 第 49 行下各加一行，註明作者的依據是一項研究；摘要改成「作者主張…，主要依據一項研究」 |
| 5 | B 過度推論 | 內容 | wiki/concepts/mood-regulation-perspective.md:12、40 | 「對自己拖延的負面情緒，可能反而助長之後的拖延」：作者引用的 Sirois (2004a)，依 p. 14 的描述，是讓受試者對兩個**假想的焦慮情境**寫出反事實思考，原文沒有寫它測量了之後的拖延。所以這是作者的延伸推論，不是那項研究的直接發現 | PDF p. 14 "in response to two anxiety-provoking scenarios, procrastinators in one study favored making immediate mood-repairing downward counterfactuals" | 第 40 行改成「作者依一項反事實思考的情境研究推論…」；第 39 行補上「研究用的是兩個假想情境」；摘要保留「可能」，並加上「作者推論」 |
| 6 | B 過度推論 | 內容 | wiki/concepts/mood-regulation-perspective.md:45 | 「原因是失去做事的樂趣」：原文的 explained 是統計上的解釋（中介），而且出自一項當時還沒發表的研究，寫成「原因」太強 | PDF p. 15 "loss of task enjoyment rather than increased task frustration explained why procrastinators were more susceptible to positive social temptations." | 改成「…這個關聯可以用失去做事的樂趣來解釋，而不是挫折感增加」 |
| 7 | B 過度推論＋D 策略頁 | 內容 | wiki/strategies/other-strategies.md:49 | 「減少這種負面情緒可以減少拖延」只來自一項研究（Wohl et al., 2010），卻在策略頁寫成通則。前半句「對過去拖延的負面情緒可能助長拖延」也不是引用原句支持的內容 | PDF p. 21 "whereas reducing negative affect about past procrastinating can reduce procrastination (Wohl et al., 2010)." | 拆成兩行：(1) 作者認為對過去拖延的負面情緒似乎會助長拖延，附 p. 21 "and with the act of procrastination in the past (Lay, 1994; Tykocinski & Pittman, 1998), appear to promote procrastination (Stainton et al., 2000)"；(2) 「作者引用一項研究，認為減少對過去拖延的負面情緒可能減少拖延」 |
| 8 | B 證據強度說明 | 內容 | wiki/concepts/procrastination-health-model.md:30、35、41–42；wiki/concepts/procrastination-outcomes.md:26 | 頁面寫「部分支持研究引用時尚未發表」，低估了問題：健康行為的兩項追蹤研究，一項是 in revision，一項是研討會報告；壓力中介的「至少一項追蹤研究」也正是那篇研討會報告（Sirois, Voth, & Pychyl, 2009）。也就是說，原文引用的追蹤證據**全部**還沒正式發表 | PDF p. 19 "and at least one longitudinal study (Sirois et al., 2009)." 對照 PDF p. 30（參考文獻）"Paper presented at the 6th Biennial conference of Counselling the Procrastinator in Academic Settings" | 第 35 行和限制段明確寫出：唯一的追蹤證據是研討會報告；第 30 行寫出兩項追蹤研究都沒有正式發表 |
| 9 | C 白話摘要 | 內容 | wiki/concepts/present-and-future-self.md:12 | 「研究發現，拖延和重視當下享樂的時間觀有關」：依據是兩項研究（第 23 行），依新規則要寫出研究數量；摘要也漏了「當下宿命」 | PDF p. 10 "positively associated with a present-hedonistic and present-fatalistic time orientation (Ferrari & Díaz-Morales, 2007; Jackson, Fritch, Nagasaka, & Pope, 2003)." | 改成「兩項研究發現，拖延和重視當下享樂、當下宿命的時間觀有關」 |
| 10 | C 白話摘要 | 內容 | wiki/topics/why-we-procrastinate.md:12、24 | 主題頁把情緒調節觀點寫成「拖延常常是為了躲開任務帶來的不舒服」，沒有提到作者自己的保留（正面情緒、失去樂趣也有關），讀者會以為這個觀點只談負面情緒 | PDF p. 15（同 #2） | 加半句：「作者也指出，失去做事的樂趣可能也有關」 |
| 11 | F 小問題 | 內容 | wiki/debates/tmt-vs-mood-regulation.md:36 | 中文「拖延看起來和焦慮無關」漏掉原句前半的保留（雖然可能有關聯） | Steel, 2007, PDF p. 17 "Although there can be a connection, procrastination does not appear to be anxiety related." | 改成「雖然可能有關聯，但拖延看起來和焦慮無關」 |
| 12 | F 可追溯性 | 內容 | wiki/sources/sirois-pychyl-2013.md:40 | 「拖延透過壓力和健康行為兩條路徑和健康有關」寫成事實，而且沒有出處和標記；原文是模型「主張」（proposed） | PDF p. 17 "the procrastination-health model (Sirois et al., 2003) proposed that procrastination confers risk for poor health-related outcomes through both direct (stress) and indirect (behavioral) routes." | 改成「拖延—健康模型主張…」，附 ⚪[理論推論] 和原句 |
| 13 | F 主題頁 | 內容 | wiki/topics/what-is-procrastination.md:12、18 | (a) 摘要寫拖延「是一種相對穩定的人格特質」，比概念頁的「研究者把拖延視為…」更確定；(b) 第 18 行說定義頁會比較拖延和「什麼都不做」，但上一輪修正已刪掉定義頁的這個說法 | 對照 wiki/concepts/procrastination-as-trait.md:12、wiki/concepts/procrastination-definition.md:12 | (a) 改成「研究者把它視為一種相對穩定的人格特質」；(b) 刪掉「什麼都不做」 |
| 14 | F 主題頁 | 內容 | wiki/topics/consequences-of-procrastination.md:38–40 | 「主要來源」只列 Steel (2007)，但本頁已經連到依 Sirois & Pychyl (2013) 寫成的健康模型頁和爭議頁 | — | 補上 [[sirois-pychyl-2013\|Sirois & Pychyl (2013)]] |
| 15 | F 主題頁 | 內容 | wiki/topics/improving-procrastination.md:38–40 | 本頁收錄了情緒調節觀點的策略，但「相關爭議和迷思」寫「目前尚無」，沒有連到時間動機說 vs 情緒調節說的爭議頁（小問題，可不改） | — | 視需要補連結 |

**沒有發現問題的項目**

- 證據標記：53 行引用全部標 ⚪（結構化拖延標 🔴），沒有研究設計標記，符合 `empirical: false` 的規則。爭議頁也說明了「標記差異不代表證據強弱」。
- 相關寫成因果：沒有發現。健康模型頁的限制段寫了「不能說拖延導致生病」。
- 🔴 當證據：結構化拖延標 🔴，並註明作者是把它當作未來研究方向，不是建議做法。
- 策略頁保證有效：other-strategies.md 寫了「不能保證有效」；唯一的語氣問題是 #7。
- 未發表研究：都有標「引用時未發表」或「簡報不使用」（除了 #8 的程度問題）。
- 抽查的原句和頁碼都和 PDF 一致；Steel p. 17 新引用的原句也存在。

### Steel (2007)

已依本段報告修正，見 `wiki/log.md` 2026-11-30 的 edit 紀錄。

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
