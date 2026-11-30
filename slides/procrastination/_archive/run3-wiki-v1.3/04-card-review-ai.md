# G2 卡片 AI 審查（第 1 輪）

- 結果：**退回 N2**
- 模型：claude-opus-5-5

| # | 卡片 | 檢查項目 | 問題 | 建議 |
|---|---|---|---|---|
| 1 | why-perfect-finish | 3. 說話者和語氣 | `speaker` 是「作者主張」，但原文（myth-perfectionism.md 第 25 行）是 Steel 在註腳中轉述一位審稿人的看法，第 26 行子項也寫明「這個看法出自審稿人，不是作者自己的主張」。這是「轉述別人的論點被當成作者主張」：如果投影片顯示說話者標籤，「作者主張」和卡片文字「轉述一位審稿人的看法」互相矛盾，讀者可能以為這是 Steel 自己的主張。 | **只能改 wiki**：`speaker` 由規則推出，第 25 行沒有［轉述：…］標記，所以得到「作者主張」。應在 wiki 第 25 行補上轉述標記（例如［轉述：匿名審稿人］），重跑後會變成「作者轉述論點」。卡片層級只能選擇不用這張卡，但它是 why-perfect 組的配套卡，不建議移除。 |
| 2 | why-neuro-rc | 2. 漏掉上下文／3. 語氣 | 卡片文字寫「這可能可以解釋它和拖延的相關，**而不是上面 Steel (2007) 寫的衝動性**」，讀起來像 Rozental & Carlbring (2014) 直接反駁了 Steel 的衝動性解釋。但引文只講神經質的內容，沒有提到衝動性或 Steel；同一頁第 33 行也寫明「本 wiki 在 Rozental & Carlbring (2014) 原文中，未找到對 Steel (2007)『主要來自衝動性』這個結論的討論」。這個對比是 wiki 自己加的，不是作者的說法。第 33 行沒有引文，依規則不能做成卡，所以卡片層級補不回來。（配套卡 why-neuro、why-neuro-imp 都在牌組裡，這部分沒有問題。） | **只能改 wiki**：把 myth-anxious-personality.md 第 32 行改寫成不會被讀成作者原意的寫法，例如「…這可能可以解釋它和拖延的相關（本 wiki 註：這和 Steel (2007) 的衝動性解釋不同，作者沒有討論 Steel 的結論）」。或把「作者沒有回應 Steel」改成有引文的行。 |
| 3 | why-tmt（以及 deb1A、why-tmt-switch） | 2. 漏掉上下文 | temporal-motivation-theory.md 第 68 行（有引文）寫了 TMT 的主要限制：「TMT 的各個變項已分別被檢驗，但還沒有在同一個研究裡一起檢驗過」，該頁的白話摘要也特別點出這一點。牌組裡有介紹 TMT 的卡（why-tmt）、TMT 的推論（why-tmt-switch），以及說法 A「拖延的相關因素可以用四個變項整合」（deb1A），卻沒有任何一張卡帶到這個限制。讀者可能以為整個理論已經被直接驗證過。 | **改卡片就能修**：從 temporal-motivation-theory.md 第 68 行新增一張配套卡（第 69 行子項會放進 notes），在大綱階段和 why-tmt／deb1A 放在同一頁。 |

## 已檢查、沒有問題的項目（簡述）

- **display**：全部 97 張卡都沒有 `display` 欄位，不會有截短後講大或講窄的問題。
- **debate A/B**：deb1A（第 28 行）、deb1-moodA（第 66 行）、deb2A（第 22 行）、deb3A（第 22 行）都在各自爭議頁的「說法 A」下；deb1B（第 33 行）、deb1-moodB（第 70 行）、deb2B（第 28 行）、deb3B／deb3B-years（第 28–29 行）都在「說法 B」下。全部一致。
- **用其他卡補足的上下文**：
  - what-age 的「未校正」→ what-age-group 補上群體層級不顯著。
  - what-gender 的負號方向 → what-gender-code 補上編碼方式。
  - what-scales 說「沒有再測信度」→ what-stable-long 和 what-scales-list 補上對照（第 26–27 行的並列說明沒有引文，但兩張有引文的卡已經足以讓讀者看出差異）。
  - why-neuro → why-neuro-imp、why-neuro-rc。
  - why-perfect 系列 → why-perfect-social、why-perfect-finish、why-perfect-distal。
  - aff-perf／aff-never → deb2B（「小而且不一致」）。
  - imp-cbt-three 的 0.55 → imp-cbt-all 和該卡的 notes（「頂多是暫定的」）。
  - imp-goal-range 的範圍 → 卡片文字已說明不是目標設定單獨的結果，imp-goal-rct 和 imp-goal-pooled 是配套卡。
  - aff-cohort → aff-weak、aff-smaller。
- **stat／strength 和 claim_zh 放在一起**：imp-overall（0.34）的 notes 已帶出「小的效果」和「研究間差異大」；why-perfect-social（r̄ = .18）的卡片文字已說明是和其他害怕失敗的指標一起分析的；aff-weak 的「很弱」和原文一致。沒有發現會誤導的組合。
