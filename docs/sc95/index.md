# StackCalc SC-95 — Finance, Risk & Six Sigma RPN

**Capital Budgeting, Bonds & SPC Quality** · *CFA / CFP / ASQ Six Sigma Compliant*

Welcome to the quick-start hub for your **StackCalc SC-95**. Every worked example and display value on this page is verified directly on the real `RPNCore` calculator engine.

[Try the Interactive App (iOS & Watch)](https://apps.apple.com/app/id6801788040){ .md-button .md-button--primary } [Download Printable One-Sheet (PDF)](../downloads/sc95_reference_sheet_letter.pdf){ .md-button }

## Start Here (First 3 Minutes)

1. **Assemble face down** on a soft cloth — every part slides lengthwise through the open top end *(never mash or press down on the front keys to pull or seat the PCB)*:
   1. Chassis face down
   2. **Keypad print-in-place faceplate** *(install BEFORE the screen faceplate)*
   3. Upper screen faceplate
   4. TPU membrane
   5. Insert a **CR2032 coin cell (not included, flat `+` side up)** into the PCB holder, then slide in the PCB face down
   6. Closed top cap (no battery holder)
   7. **Modular stand + removable columns** — twist columns/caps to assemble; strut props an **11.6°** desk incline
   8. Dock your calculator at **78°**
2. **Press `C` to wake** the display.
3. **Press **[↰]** + **[C]** (`?`):**
   - **Once (`HELP: TAP KEY`):** tap *any* key (or shift + key) to open its built-in help card on screen.
   - **Twice:** launch **Interactive Tutorial Mode**, which walks you step-by-step and checks every keypress. Press `C` anytime to exit.

> **Battery Note & Safety:** Requires 1× CR2032 3V lithium coin cell (**not included**). Keep coin cells out of reach of children; swallowing can cause severe injury. Dispose of used cells according to local regulations.

## Assembly Videos

Choose the video matching your faceplate kit. Both include sliding on the **TPU protective pouch**, **lifting the calculator out of the desktop stand for handheld use**, and **turning it on with `C`**:

### Option A: Print-in-Place (PLA / PETG) Faceplate

<video controls playsinline preload="metadata" poster="../assets/videos/stackcalc_assembly_pip_poster.jpg" style="width:100%;max-width:860px;border-radius:8px;border:1px solid #334155;">
  <source src="../assets/videos/stackcalc_assembly_pip.mp4" type="video/mp4">
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_pip.mp4">Download the SC-95 Print-in-Place assembly video (MP4)</a>.
</video>

### Option B: Wood Faceplate + TPU Membrane

*(Insert the TPU membrane straight into the wood faceplate **first**, then slide the combined unit into the chassis.)*

<video controls playsinline preload="metadata" poster="../assets/videos/stackcalc_assembly_wood_poster.jpg" style="width:100%;max-width:860px;border-radius:8px;border:1px solid #334155;">
  <source src="../assets/videos/stackcalc_assembly_wood.mp4" type="video/mp4">
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_wood.mp4">Download the SC-95 Wood + TPU assembly video (MP4)</a>.
</video>

## Never Used RPN? It Takes 30 Seconds

There is no **`=`** button and no parentheses. Type the numbers first, then the operation.

| Calculator | Keystrokes | Result |
|---|---|---|
| Standard | `( 2 + 3 ) × 4 =` | `20` |
| **StackCalc (RPN)** | `2` `ENTER` `3` `+` `4` `×` | **`20`** |

The **4-level stack** (`T`, `Z`, `Y`, `X`) holds your intermediate results on screen so you can see your work as you go.

## Built-in Guided Tutorials

Press **[↰]** + **[C]** (`?`) **twice** on your SC-95 to choose from **2 interactive lesson(s)**:

- OPERATING PROFIT (RPN)
- NORMAL CDF (pN)

## Worked Examples (Engine-Verified)

Try these common SC-95 workflows right out of the box. Every **Display** value is captured from the real calculator engine.

### Monthly payment on a 30-year mortgage

A buyer or lender needs the monthly payment on a $400,000 loan before committing to the purchase.

| Keys | Display | What happens |
|---|---|---|
| `TVM` | `0` | Open the TVM workspace. Softkeys: N, I%, PV, PMT, FV. |
| `360` **[N]** `6.5` `ENTER` `12` `÷` **[I%]** | `0.5416666667` | N = 360 months. Monthly rate = 6.5 ÷ 12 stored in I%. |
| `400000` **[PV]** `0` **[FV]** | `0` | Loan received is positive: PV = 400000. Balloon FV = 0. |
| **[PMT]** | `-2,528.27209` | PMT softkey computes the payment: negative because it is cash out. |

### Balance owed after 5 years

Before refinancing or selling, a borrower checks what is still owed to the bank after 60 payments.

| Keys | Display | What happens |
|---|---|---|
| `TVM` `360` **[N]** `6.5` `ENTER` `12` `÷` **[I%]** `400000` **[PV]** `0` **[FV]** **[PMT]** | `-2,528.27209` | Same 30-year loan: PMT is solved and stored. |
| `60` **[*N]** | `60` | Change N to 60 payments made. |
| **[*FV]** | `-374,443.91` | FV softkey computes the remaining balance, negative (still owed). |

### Retirement fund value

An investor wants the future value of saving $500 every month for 20 years at 7% a year.

| Keys | Display | What happens |
|---|---|---|
| `TVM` `240` **[N]** `7` `ENTER` `12` `÷` **[I%]** `0` **[PV]** | `0` | N = 240 months, monthly rate 7 ÷ 12, PV = 0 (nothing saved yet). |
| `500` `+/-` **[PMT]** | `-500` | Deposits are cash out: PMT = −500. |
| **[FV]** | `260,463.3299` | FV softkey: the account grows to this positive balance. |

### Net present value of a project

A CFO checks whether a $120,000 machine saving $32,000 a year for 5 years beats a 10% hurdle rate.

| Keys | Display | What happens |
|---|---|---|
| **[↱]** `CF` | `0` | Open the NPV workspace. Softkeys: V, C, R, N, I. |
| `32000` **[C]** `10` **[R]** `5` **[N]** `120000` **[I]** | `120,000` | C = yearly cash flow, R = rate %, N = years, I = initial investment. |
| **[↱]** `SOLVE` **[V]** | `1,305.176621` | SOLVE then V: NPV is positive, so the project clears the hurdle. |

### Internal rate of return

Rank competing projects by the return that sets NPV to zero.

| Keys | Display | What happens |
|---|---|---|
| **[↱]** `CF` `32000` **[C]** `5` **[N]** `120000` **[I]** `0` **[V]** | `0` | Same project, but force NPV (V) to 0. |
| **[↱]** `SOLVE` **[R]** | `10.42484458` | SOLVE then R: the break-even rate is the IRR in percent. |

### Price of a 5% coupon bond

A fund manager prices a bond paying 5 per 100 each period for 10 periods when the market yield is 6%.

| Keys | Display | What happens |
|---|---|---|
| **[↱]** `BND` | `0` | Open the bond workspace. Softkeys: P, C, Y, N, F (F defaults to 100). |
| `5` **[C]** `6` **[Y]** `10` **[N]** | `10` | C = coupon, Y = yield %, N = periods. |
| **[↱]** `SOLVE` **[P]** | `92.639912949` | SOLVE then P: price below 100 because yield exceeds the coupon. |

### Process capability Cp

A quality engineer compares the spec width with six sigma of the process before releasing a lot.

| Keys | Display | What happens |
|---|---|---|
| **[↱]** `Cpk` | `0` | Open the capability workspace. Softkeys: C, U, L, S. |
| `10.05` **[U]** `9.95` **[L]** `0.01` **[S]** | `0.01` | U = upper limit, L = lower limit, S = process sigma. |
| **[↱]** `SOLVE` **[C]** | `1.6666666667` | SOLVE then C: Cp above 1.33 means a capable process. |

### Share of parts below a limit

A process averages 10.00 mm with sigma 0.02; find the fraction of parts at or below 10.03 mm.

| Keys | Display | What happens |
|---|---|---|
| **[↱]** `pN` | `0` | Open the NORM workspace. Softkeys: P, X, M, S (M=0 and S=1 by default). |
| `10` **[*M]** `0.02` **[*S]** `10.03` **[X]** | `10.03` | M = mean, S = sigma, X = the limit. |
| **[↱]** `SOLVE` **[P]** | `0.9331927987` | SOLVE then P: cumulative probability, z = 1.5. |

### 95% two-tailed t critical value

A sample of n = 20 (df = 19) needs the t* multiplier for a 95% confidence interval (upper tail 0.975).

| Keys | Display | What happens |
|---|---|---|
| `0.975` `ENTER` `19` **[↰]** `qt` | `2.0930240544` | P in Y, df in X, then f qt (works directly for pN/qN, pt/qt, pχ²/qχ², pF/qF). |

### 95% chi-square critical value

Goodness-of-fit test with 6 categories (df = 5) at alpha = 0.05 (cumulative P = 0.95).

| Keys | Display | What happens |
|---|---|---|
| `0.95` `ENTER` `5` **[↰]** `qχ²` | `11.070497694` | P in Y, df in X, then f qχ². |

## Complete Function Reference

Every reachable operation on the SC-95 keypad (95 functions), grouped by category.

### Powers & Logs

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `√𝑥` | **Square root** | Square root of X; replaces X. | `144 √𝑥 → 12` |
| **[↰]** `𝑥²` | **Square** | X squared; replaces X. | `12 f 𝑥² → 144` |
| **[↱]** `𝑥⁻¹` | **Reciprocal** | 1 ÷ X; replaces X. | `4 g 𝑥⁻¹ → 0.25` |
| `𝑒ˣ` | **e to the x** | Natural exponential eˣ of X; replaces X. | `1 𝑒ˣ → 2.7182818285` |
| **[↰]** `LN` | **Natural log** | Natural logarithm of X; replaces X. | `10 f LN → 2.302585093` |
| **[↱]** `𝑦ˣ` | **Power** | Y raised to the power X; stack drops. | `2 ENTER 10 g 𝑦ˣ → 1,024` |

### Finance

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `TVM` | **TVM solver** | Opens N, I%, PV, PMT, FV, END/BEG softkeys. | `TVM 10 [N] 5 [I%] 1000 +/- [PV] 0 [PMT] [FV] → 1,628.894627` |
| **[↰]** `BS` | **Black-Scholes d1/d2** | Black-Scholes workspace; call/put pricing. | `100 ENTER 100 ENTER 1 f BS → 0.15` |
| **[↱]** `CF` | **Cash flow** | NPV / IRR cash-flow workspace. | `g CF 100 [C] 10 [R] 1 [N] 0 [I] g SOLVE [V] → 90.909090909` |
| **[↱]** `BND` | **Bond price/yield** | Bond pricing and yield workspace. | `g BND 0 [C] 5 [Y] 2 [N] g SOLVE [P] → 90.702947846` |
| **[↰]** `MGN` | **Margin / Markup** | Gross margin and markup calculator. | `60 ENTER 80 f MGN → 25` |
| **[↱]** `CAGR` | **CAGR** | Compound annual growth rate from start/end/n. | `1000 ENTER 2000 ENTER 5 g CAGR → 14.8698355` |
| **[↰]** `EAR` | **Effective rate** | Effective annual rate from nominal rate & m. | `12 ENTER 12 f EAR → 12.682503013` |
| **[↱]** `Dmod` | **Modified duration** | Bond modified duration from Macaulay/yield. | `7.5 ENTER 5 g Dmod → 7.1428571429` |
| **[↰]** `BEP` | **Break-even** | Break-even units workspace (FC, P, VC). | `f BEP 5000 [F] 40 [P] 15 [V] g SOLVE [Q] → 200` |
| **[↱]** `CAP` | **Cap rate** | Real estate cap rate (NOI ÷ Value). | `50000 ENTER 625000 g CAP → 8` |
| **[↰]** `CAPM` | **CAPM** | Expected return Rf + β·(Rm − Rf). | `3 ENTER 1.2 ENTER 5 f CAPM → 9` |
| **[↱]** `DSCR` | **DSCR** | Debt service coverage ratio (NOI ÷ DS). | `150 ENTER 100 g DSCR → 1.5` |
| **[↱]** `EOQ` | **EOQ** | Economic order quantity √(2DS/H). | `g EOQ 1000 [D] 50 [S] 2 [H] g SOLVE [Q] → 223.60679775` |
| **[↱]** `DDM` | **Gordon growth** | DDM stock value D1 ÷ (r − g). | `2 ENTER 8 g DDM → 25` |
| **[↱]** `DEP` | **Depreciation** | SL, SOYD, and DB depreciation schedules. | `10000 ENTER 1000 ENTER 5 g DEP → 1,800` |

### Distributions

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `rB` | **Binomial random** | Random draw from Binomial(n, p). | — |
| **[↰]** `qB` | **Binomial quantile** | Inverse binomial CDF. | `0.5 ENTER 10 ENTER 0.5 f qB → 5` |
| **[↱]** `pB` | **Binomial CDF** | Binomial probability / CDF. | `g pB 3 [K] 10 [N] 0.5 [Q] g SOLVE [P] → 0.171875` |
| **[↰]** `PDF` | **PDF modifier** | Toggles next distribution key from CDF to PDF. | `0 f PDF g pN → 0.3989422804` |
| `rN` | **Normal random** | Random draw from N(0, 1). | — |
| **[↰]** `qN` | **Normal quantile** | Inverse standard normal Φ⁻¹(p). | `0.975 f qN → 1.9599639845` |
| **[↱]** `pN` | **Normal CDF** | Standard normal cumulative probability Φ(z). | `1.96 g pN → 0.9750021049` |
| `rt` | **Student-t random** | Random draw from t(df). | — |
| **[↰]** `qt` | **Student-t quantile** | Inverse Student's t CDF. | `0.975 ENTER 10 f qt → 2.228138852` |
| **[↱]** `pt` | **Student-t CDF** | Student's t cumulative probability. | `2.228 ENTER 10 g pt → 0.9749941141` |
| `rχ²` | **Chi-square random** | Random draw from χ²(df). | — |
| **[↰]** `qχ²` | **Chi-square quantile** | Inverse chi-square CDF. | `0.95 ENTER 1 f qχ² → 3.8414588207` |
| **[↱]** `pχ²` | **Chi-square CDF** | Chi-square CDF for x and df. | `3.841 ENTER 1 g pχ² → 0.9499863162` |
| `rF` | **F random** | Random draw from F(d1, d2). | — |
| **[↰]** `qF` | **F quantile** | Inverse F-distribution CDF. | `0.95 ENTER 5 ENTER 10 f qF → 3.3258345304` |

### Statistics

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `𝑥̄,𝑦̄` | **Means menu** | Opens x̄, ȳ, x̄w softkeys for Σ+ data. | `2 Σ+ 4 Σ+ 6 Σ+ 𝑥̄,𝑦̄ [x̄] → 4` |
| **[↰]** `MED` | **Median / quartiles** | Median and quartiles of Σ+ data. | `2 ENTER 8 f MED → 5` |
| **[↱]** `s,σ` | **Std-deviation menu** | Opens sx, sy, σx, σy softkeys for Σ+ data. | `2 Σ+ 4 Σ+ 6 Σ+ g s,σ [sx] → 2` |
| `Σ+` | **Sigma-plus** | Adds (X, Y) to statistics sums; shows n. | `5 Σ+ → 1` |
| **[↰]** `Σ-` | **Sigma-minus** | Removes (X, Y) from statistics sums; shows n. | `5 Σ+ 7 Σ+ 7 f Σ- → 1` |
| **[↱]** `L.R.` | **Linear regression** | Opens ŷ, x̂, r, m, b softkeys for Σ+ data. | `1 ENTER 2 Σ+ 2 ENTER 4 Σ+ 3 ENTER 6 Σ+ g L.R. [m] → 0.5` |
| **[↱]** `pF` | **F / ANOVA p-value** | Upper/lower tail F distribution p-value. | `3.3258 ENTER 5 ENTER 10 g pF → 0.9499985985` |
| **[↱]** `Cpk` | **Process capability** | Computes Cpk capability index. | `0.2 ENTER 0.01 g Cpk → 3.3333333333` |
| **[↱]** `SPC` | **Control chart** | SPC control-chart limits (UCL/LCL). | `50 ENTER 2 g SPC → 56` |
| **[↱]** `CI` | **Confidence interval** | Confidence interval half-width/bounds. | `g CI 1.96 [Z] 10 [S] 100 [N] g SOLVE [E] → 1.96` |
| **[↰]** `z₀` | **One-sample z-test** | One-sample z statistic. | `f z₀ 105 [X] 100 [M] 10 [S] 25 [N] g SOLVE [Z] → 2.5` |
| **[↰]** `t₂` | **Two-sample t-test** | Two-sample t statistic workspace. | `f t₂ 10 [X] 8 [Y] 4 [S] 32 [N] g SOLVE [T] → 2` |
| **[↱]** `A/B` | **A/B test** | Two-proportion A/B significance test. | `g A/B 0.6 [P] 0.5 [Q] 100 [N] g SOLVE [Z] → 2` |
| **[↰]** `n*` | **Sample size** | Required sample size n* for margin of error. | `15 ENTER 3 f n* → 96.04` |
| **[↱]** `P\|B` | **Bayes posterior** | Bayes theorem posterior probability P(A\|B). | `0.1 ENTER 0.9 g P\|B → 0.5` |
| **[↱]** `β` | **PERT mean** | Beta-PERT weighted mean (O + 4M + P) / 6. | `2 ENTER 4 ENTER 12 g β → 5` |

### Memory

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `STO` | **Store** | Copies X into named variable (A–Z). | `7 STO 1 0 RCL 1 → 7` |
| `RCL` | **Recall** | Pushes named variable (A–Z) onto the stack. | `7 STO 1 0 RCL 1 → 7` |
| **[↰]** `REGS` | **REGS viewer** | Opens read-only register and stack browser. | — |

### Equations

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `EQN` | **Equation bank** | Opens equation list for editing and evaluation. | — |
| `XEQ` | **Execute** | Evaluates active equation or program label. | — |
| **[↰]** `FN=` | **Select function** | Selects equation label for SOLVE. | — |
| **[↱]** `SOLVE` | **Solve** | Root-finds active equation variable (Brent). | — |
| **[↰]** `↑` | **Step up** | Steps up through equation or register list. | — |
| **[↰]** `↓` | **Step down** | Steps down through equation or register list. | — |

### Display

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `DISP` | **DISP menu** | Sets display precision & format: FIX (n decimals), SCI (scientific), ENG (×10³ⁿ), or ALL (full precision). FIX/SCI/ENG prompt for 0–9 digits. | — |
| **[↰]** `RND` | **Round** | Rounds the stored value in X to the precision set by DISP (e.g. in FIX 2, π becomes 3.14). | — |
| **[↱]** `SHOW` | **SHOW** | Shows full-precision X while held. | — |
| **[↰]** `FDISP` | **Fraction display** | Toggles X between decimal and fraction display. | — |
| **[↱]** `$` | **Currency format** | Formats X as currency ($X.XX). | — |

### Stack

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `ENTER` | **ENTER** | Copies X into Y (lifts stack) and ends digit entry. | `7 ENTER + → 14` |
| **[↰]** `LAST𝑥` | **Last X** | Recalls X as it was before the last operation. | `9 √𝑥 f LAST𝑥 → 9` |
| `𝑥⇄𝑦` | **Swap X and Y** | Exchanges X and Y registers. | `2 ENTER 5 𝑥⇄𝑦 → 2` |
| **[↰]** `R↓` | **Roll down** | Rotates stack down: X goes to T, Y goes to X. | `4 ENTER 3 ENTER 2 ENTER 1 f R↓ → 2` |
| **[↱]** `R↑` | **Roll up** | Rotates stack up: T goes to X, X goes to Y. | `4 ENTER 3 ENTER 2 ENTER 1 g R↑ → 4` |

### Entry

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `+/-` | **Change sign** | Negates X (or exponent while typing E). | `5 +/- → -5` |
| `E` | **Exponent entry** | Starts a power-of-ten exponent while typing. | `1.5 E 3 → 1.5E3` |
| `<-` | **Backspace / CLx** | Deletes last typed digit; clears X when finished. | `123 <- → 12` |
| `.` | **Decimal point** | Enters a decimal point while typing a number. | — |

### Modes

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `MODES` | **MODES menu** | Opens angle, radix, and decimal separator modes. | — |
| **[↱]** `FLAGS` | **FLAGS menu** | Opens system flags and stack settings. | — |

### System

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `▦` | **Lookup table** | Opens quick reference tables for SC-95. | — |
| **[↰]** `CLEAR` | **CLEAR menu** | Opens CLEQN, CLVARS, CLALL, CLSTAT, CLREGS, CLSTK. | `5 f CLEAR [CLSTK] → 0` |
| `C` | **C (clear / wake)** | Clears entry, exits menus/errors; wakes calculator. | `5 C → 0` |
| **[↰]** `?` | **Tutorial** | Starts built-in guided tutorials (? key). | — |
| **[↱]** `OFF` | **Off** | Puts the calculator to sleep; memory is kept. | — |

### Arithmetic

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `÷` | **Divide** | Y ÷ X; result in X, stack drops. | `5 ENTER 3 ÷ → 1.6666666667` |
| `×` | **Multiply** | Y × X; result in X, stack drops. | `5 ENTER 3 × → 15` |
| `-` | **Subtract** | Y − X; result in X, stack drops. | `5 ENTER 3 - → 2` |
| `+` | **Add** | Y + X; result in X, stack drops. | `5 ENTER 3 + → 8` |

### Probability

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `𝑥!` | **Factorial / Gamma** | X! (Gamma for non-integers); replaces X. | `5 f 𝑥! → 120` |
| **[↰]** `nCr` | **Combinations** | Choose X from Y: nCr = Y! / (X!(Y−X)!). | `5 ENTER 2 f nCr → 10` |

### Conversion

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `▸YR` | **Annualize** | Annualizes period value to yearly basis. | `0.5 f ▸YR → 6` |
| **[↱]** `▸YMD` | **ISO date** | Converts date value to YYYYMMDD format. | `2026.0315 g ▸YMD → 3.152026` |
| **[↱]** `▸bps` | **To basis points** | Converts decimal rate to basis points (×10000). | `0.25 g ▸bps → 25` |

### Dates

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `DT+` | **Date add** | Adds X days to date Y (YYYY.MMDD). | `2026.0131 ENTER 30 f DT+ → 2,026.0302` |
| **[↱]** `ΔD` | **Days between** | Days between dates Y and X (YYYY.MMDD). | `2026.0101 ENTER 2026.0301 g ΔD → 59` |

### Percent

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `%` | **Percent** | X% of Y; result in X, Y is kept. | `200 ENTER 15 % → 30` |
| **[↰]** `Δ%` | **Percent change** | Percent change from Y to X; result in X. | `80 ENTER 100 f Δ% → 25` |

## Companion App, Firmware & Support

- **iOS & Apple Watch App:** [Download StackCalc on the App Store ↗](https://apps.apple.com/app/id6801788040) — same RPN engine, softkeys, and tutorials in your pocket.
- **Printable Reference Insert:** [Download SC-95 One-Sheet Insert (PDF)](../downloads/sc95_reference_sheet_letter.pdf)
- **Firmware Updates (`.uf2`):** [How to Flash New V2 Firmware](../firmware.md) · [Firmware Directory on GitHub ↗](https://github.com/abagher2/stackcalc/tree/main/firmware)
- **More Manuals & Downloads:** [Free PDF Downloads](../downloads.md)
- **Need help or replacement parts?** [Support & Contact](../support.md)
