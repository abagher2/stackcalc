# StackCalc SC-32 — Scientific RPN Calculator

**General Scientific & Engineering** · *FE / PE / SAT / ACT / AP Non-CAS Compliant*

Welcome to the quick-start hub for your **StackCalc SC-32**. Every worked example and display value on this page is verified directly on the real `RPNCore` calculator engine.

[Try the Interactive App (iOS & Watch)](https://apps.apple.com/app/id6801788040){ .md-button .md-button--primary } [Download Printable One-Sheet (PDF)](../downloads/sc32_reference_sheet_letter.pdf){ .md-button }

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
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_pip.mp4">Download the SC-32 Print-in-Place assembly video (MP4)</a>.
</video>

### Option B: Wood Faceplate + TPU Membrane

*(Insert the TPU membrane straight into the wood faceplate **first**, then slide the combined unit into the chassis.)*

<video controls playsinline preload="metadata" poster="../assets/videos/stackcalc_assembly_wood_poster.jpg" style="width:100%;max-width:860px;border-radius:8px;border:1px solid #334155;">
  <source src="../assets/videos/stackcalc_assembly_wood.mp4" type="video/mp4">
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_wood.mp4">Download the SC-32 Wood + TPU assembly video (MP4)</a>.
</video>

## Never Used RPN? It Takes 30 Seconds

There is no **`=`** button and no parentheses. Type the numbers first, then the operation.

| Calculator | Keystrokes | Result |
|---|---|---|
| Standard | `( 2 + 3 ) × 4 =` | `20` |
| **StackCalc (RPN)** | `2` `ENTER` `3` `+` `4` `×` | **`20`** |

The **4-level stack** (`T`, `Z`, `Y`, `X`) holds your intermediate results on screen so you can see your work as you go.

## Built-in Guided Tutorials

Press **[↰]** + **[C]** (`?`) **twice** on your SC-32 to choose from **24 interactive lesson(s)**:

- CONTROLS
- RPN BASICS
- COMPLEX PAIRS
- RADIANS
- INDIRECT REGS
- FRACTIONS
- FRACTION MATH
- FIXED FRACTIONS
- TVM
- UNIT CONVERSIONS
- INTEGER DIVISION
- LASTX & DIVISOR
- TIME CONVERSION
- BASE MODES
- STATISTICS
- STD DEV
- SMART KEYS
- POLY SOLVER
- EQUATIONS
- SOLVE
- INTEGRATE
- CALCULATE A TIP
- SPLIT A CHECK
- UIL CHALLENGE

## Worked Examples (Engine-Verified)

Try these common SC-32 workflows right out of the box. Every **Display** value is captured from the real calculator engine.

### Monthly payment on a 30-year mortgage

Before you sign for a loan, find the level monthly payment: $400,000 at 6% APR over 30 years.

| Keys | Display | What happens |
|---|---|---|
| **[↰]** `TVM` | `0` | Open the TVM workspace. Softkeys: N, I%, PV, PMT, FV, END/BEG. |
| `360` **[N]** `0.5` **[I%]** | `0.5` | N = 360 months. I% = 0.5 per month (6% ÷ 12). |
| `400000` **[PV]** | `400,000` | PV = 400000, the amount borrowed (FV stays 0). |
| **[PMT]** | `-2,398.2021` | PMT solves: −2398.20. Negative means money you pay out each month. |

### Nest egg from monthly savings

See what saving $200 a month for 10 years grows to at 6% a year (0.5% a month).

| Keys | Display | What happens |
|---|---|---|
| **[↰]** `TVM` `120` **[N]** `0.5` **[I%]** | `0.5` | TVM: N = 120 months, I% = 0.5 per month. |
| `200` `+/-` **[PMT]** | `-200` | PMT = −200: deposits are money you pay out, so they are negative. |
| **[FV]** | `32,775.86936` | FV solves: about 32775.87 dollars at the end of year 10. |

### The stack: (3 + 4) × 5

No parentheses needed. ENTER lifts a number so the next one can follow it.

| Keys | Display | What happens |
|---|---|---|
| `3` `ENTER` `4` `+` | `7` | 3 ENTER 4 +: X now holds the sum, 7. |
| `5` `×` | `35` | Type 5 and multiply: 7 × 5 = 35. |

### Percent change in price

A part went from $80 to $100. How big is the increase, as a percent of the old price?

| Keys | Display | What happens |
|---|---|---|
| `80` `ENTER` `100` | `100` | Old price 80 waits in Y, new price 100 is in X. |
| **[↱]** `%CHG` | `25` | %CHG: (new − old) ÷ old × 100 = 25 percent up. |

### Mean and standard deviation of lab readings

Four measurements: 10, 12, 14, 16. Get the average and the spread without a spreadsheet.

| Keys | Display | What happens |
|---|---|---|
| `10` `Σ+` `12` `Σ+` `14` `Σ+` `16` `Σ+` | `4` | Each Σ+ adds one reading; the display shows the count n (4 after the last). |
| **[↱]** `𝑥̄,𝑦̄` **[x̄]** | `13` | Open the mean menu and choose x̄: the average is 13. |
| **[↱]** `s,σ` **[sx]** | `2.5819888975` | Open the deviation menu and choose sx (sample standard deviation). |

### Length of a diagonal (rectangular to polar)

A part is 3 cm over and 4 cm up. How long is the straight line to it?

| Keys | Display | What happens |
|---|---|---|
| `3` `ENTER` `4` | `4` | The two legs are in Y and X. |
| **[↰]** `▸θ,r` | `5` | ▸θ,r: X shows the length r = 5 cm; Y holds the angle. |

### Complex reciprocal 1/(3 + 4i)

AC circuit work: find the admittance of an impedance of 3 + 4 ohms j.

| Keys | Display | What happens |
|---|---|---|
| `3` `ENTER` `4` | `4` | A complex number is a pair: real part in Y (3), imaginary part in X (4). |
| **[↰]** `CMPLX` `𝑥⁻¹` | `-0.16` | CMPLX then 1/x: Y = 0.12 (real), X = −0.16 (imaginary), so 0.12 − 0.16i. |

### Show 255 in hex and binary

Reading a register or a colour value? Convert a decimal number to another base in one keystroke.

| Keys | Display | What happens |
|---|---|---|
| `255` **[↰]** `BASE` **[HEX]** | `FFh` | BASE then HEX: the display shows FFh (h marks hexadecimal). |
| **[↰]** `BASE` **[BIN]** | `11111111b` | BASE then BIN: the same value shown as eight 1s, 11111111b. |

## Complete Function Reference

Every reachable operation on the SC-32 keypad (93 functions), grouped by category.

### Powers & Logs

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `√𝑥` | **Square root** | Square root of X; result replaces X. | `16 √x → 4` |
| **[↰]** `𝑥²` | **Square** | X squared; result replaces X. | `7 x² → 49` |
| `𝑒ˣ` | **e to the x** | Natural exponential eˣ of X. | `1 eˣ → 2.71828` |
| **[↰]** `10ˣ` | **Ten to the x** | Common antilog 10ˣ of X. | `3 10ˣ → 1000` |
| `LN` | **Natural log** | Natural logarithm of X. | `10 LN → 2.302585` |
| **[↰]** `LOG` | **Common log** | Base-10 logarithm of X. | `1000 LOG → 3` |
| `𝑦ˣ` | **Power** | Y raised to the power X; result in X, stack drops. | `2 ENTER 10 yˣ → 1024` |
| **[↰]** `ˣ√𝑦` | **x-th root** | X-th root of Y; result in X, stack drops. | `27 ENTER 3 ˣ√y → 3` |
| `𝑥⁻¹` | **Reciprocal** | 1 divided by X; result replaces X. | `4 1/x → 0.25` |
| **[↰]** `𝑥!` | **Factorial / Gamma** | X! (Gamma function for non-integers); result replaces X. | `5 x! → 120` |

### Number Parts

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `PARTS` | **PARTS menu** | Opens softkeys IP, FP, ABS, SGN, GCD, LCM. | `7.25 PARTS IP → 7` |
| **[↱]** `\|x\|` | **Absolute value** | Absolute value (magnitude) of X. | `7 +/- \|x\| → 7` |
| **[↱]** `÷R` | **Quotient & remainder** | Y÷X: integer quotient to X, remainder to Y. | `17 ENTER 5 ÷R → 3 (Y=2)` |

### Probability

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `PROB` | **PROB menu** | Opens softkeys Cn,r, Pn,r, n!, RAND, SD (n in Y, r in X). | `5 ENTER 2 PROB Cn,r → 10` |

### Statistics

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `L.R.` | **Linear regression** | Opens softkeys ŷ, x̂, r, m, b for the Σ+ data fit. | `y=2x data; 5 L.R. ŷ → 10` |
| **[↱]** `𝑥̄,𝑦̄` | **Means menu** | Opens softkeys x̄, ȳ, x̄w; selected mean goes to X. | `x=2,4,6; x̄ → 4` |
| **[↱]** `s,σ` | **Std-deviation menu** | Opens softkeys sx, sy, σx, σy; selection goes to X. | `x=2,4,6; sx → 2` |
| `Σ+` | **Sigma-plus** | Adds (X,Y) to the statistics sums; X shows count n. | `3 Σ+ 5 Σ+ → 2` |
| **[↰]** `Σ-` | **Sigma-minus** | Removes the point (X,Y) from the sums; X shows new n. | `3 Σ+ 5 Σ+ 5 Σ- → 1` |
| **[↱]** `SUMS` | **Sums menu** | Opens softkeys Σx, Σy, Σx², Σy², Σxy, n; selection goes to X. | `x=2,4,6; Σx → 12` |

### Memory

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `STO` | **Store** | Copies X into the variable (A–Z) you name next; stack unchanged. | `6 STO A; 7 RCL A × → 42` |
| `RCL` | **Recall** | Pushes the named variable (A–Z) onto the stack. | `25 STO A; 3 ENTER RCL A + → 28` |
| **[↱]** `𝑥⇄?` | **Exchange with variable** | Swaps X with the named variable (A–Z). | `5 STO A; 9 x⇄ A → 5` |
| **[↰]** `REGS` | **REGS viewer** | Opens STACK, STO, STATS, DATA register browser (read-only). | — |
| **[↱]** `VIEW` | **VIEW** | Shows a named variable without recalling it. | — |

### Complex

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `CMPLX` | **Complex prefix** | Next function treats (Y,X) as one complex number. | `3 ENTER 4 CMPLX \|x\| → 5` |

### Equations

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `EQN` | **Equation bank** | Opens the equation list: NEW and stored equations for editing. | — |
| **[↱]** `SCRL` | **Scroll** | Scrolls long equation text on the display. | — |
| `XEQ` | **Execute** | Evaluates the selected equation; in POLY, solves for the roots. | `POLY x³−7x+6; XEQ x⇄y → -3` |
| **[↰]** `FN=` | **Select function** | Prompts for the equation label used by SOLVE and integrate. | — |
| **[↱]** `POLY` | **Polynomial solver** | Opens the A,B,C,D coefficient softkeys; XEQ then solves. | — |
| **[↰]** `↓` | **Step down** | Steps down through the equation or register list. | — |
| **[↱]** `SOLVE` | **Solve** | Prompts for equation and variable, then root-finds it (Brent). | — |
| **[↰]** `↑` | **Step up** | Steps up through the equation or register list. | — |
| **[↱]** `∫` | **Integrate** | Prompts for equation and variable; integrates between Y and X. | — |
| **[↰]** `LBL` | **Label** | Inserts a label token into an equation. | — |
| **[↱]** `RTN` | **Return** | Inserts a return token into an equation. | — |

### Display

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `DISP` | **DISP menu** | Sets display precision & format: FIX (n decimals), SCI (scientific), ENG (×10³ⁿ), or ALL (full precision). FIX/SCI/ENG prompt for 0–9 digits. | — |
| **[↰]** `RND` | **Round** | Rounds the stored value in X to the precision set by DISP (e.g. in FIX 2, π becomes 3.14). | `FIX 2; π RND → 3.14` |
| **[↱]** `SHOW` | **SHOW** | Shows X at full precision while the key is held. | — |
| **[↰]** `FDISP` | **Fraction display** | Toggles X between decimal and mixed-fraction display. | — |
| **[↱]** `/c` | **Fraction denominator** | Sets max fraction denominator from X (2–4095) and turns fractions on. | — |

### Stack

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `R↓` | **Roll down** | Rotates stack down: X goes to top, Y moves to X. | `1 2 3 4 R↓ → X=3` |
| **[↱]** `R↑` | **Roll up** | Rotates stack up: top goes to X, X goes to Y. | `1 2 3 4 R↑ → X=1` |
| `ENTER` | **ENTER** | Copies X into Y (stack lifts) and ends digit entry. | `3 ENTER × → 9` |
| **[↰]** `LAST𝑥` | **Last X** | Recalls X as it was before the last operation. | `12 ENTER 4 ÷ LASTx → 4` |
| `𝑥⇄𝑦` | **Swap X and Y** | Exchanges X and Y. | `10 ENTER 4 x⇄y − → -6` |

### Trig

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `HYP` | **Hyperbolic prefix** | Next SIN, COS or TAN becomes the hyperbolic function. | `1 HYP SIN → 1.1752` |
| `SIN` | **Sine** | Sine of X (current angle mode). | `30 SIN → 0.5` |
| **[↰]** `ASIN` | **Arc sine** | Inverse sine of X, in current angle mode. | `0.5 ASIN → 30` |
| `COS` | **Cosine** | Cosine of X (current angle mode). | `60 COS → 0.5` |
| **[↰]** `ACOS` | **Arc cosine** | Inverse cosine of X, in current angle mode. | `0.5 ACOS → 60` |
| `TAN` | **Tangent** | Tangent of X (current angle mode). | `45 TAN → 1` |
| **[↰]** `ATAN` | **Arc tangent** | Inverse tangent of X, in current angle mode. | `1 ATAN → 45` |

### Constants

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `π` | **Pi** | Pushes π (3.14159…) onto the stack. | `π → 3.14159` |

### Percent

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `%` | **Percent** | X% of Y; result in X, Y kept. | `200 ENTER 15 % → 30` |
| **[↱]** `%CHG` | **Percent change** | Percent change from Y to X; result in X. | `80 ENTER 100 %CHG → 25` |

### System

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `MEM` | **Memory status** | Shows free memory and VARS, EQN, REGS catalogs. | — |
| **[↰]** `CLEAR` | **CLEAR menu** | Opens CLEQN, CLVARS, CLALL, CLSTAT, CLREGS, CLSTK softkeys. | — |
| `C` | **C (clear / wake)** | Clears entry, dismisses an error or exits a menu; also wakes calculator. | — |
| **[↰]** `?` | **Tutorial** | Starts the interactive guided tutorial. | — |
| **[↱]** `OFF` | **Off** | Puts the calculator to sleep; memory is kept. | — |

### Entry

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `+/-` | **Change sign** | Negates X (or the exponent while typing E). | `5 +/- → -5` |
| `E` | **Exponent entry** | Starts a power-of-ten exponent while typing a number. | `1 E 3 → 1000` |
| `<-` | **Backspace / CLx** | Deletes last typed digit; on a finished number clears X. | `123 ← → 12` |
| `.` | **Decimal point** | Enters the radix point while typing a number. | `2.5 → 2.5` |

### Modes

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `MODES` | **MODES menu** | Opens DEG, RAD, GRAD angle modes and . / , radix softkeys. | — |
| **[↰]** `BASE` | **BASE menu** | Opens HEX, DEC, OCT, BIN display bases for integers. | `255 BASE HEX → FFh` |
| **[↱]** `FLAGS` | **FLAGS menu** | Opens the 0–9 flag grid and STACK, MODE, UI, EXAM, SF, CF softkeys. | — |

### Conversion

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `▸km` | **Miles to km** | Converts X from miles to kilometres. | `10 ▸km → 16.0934` |
| **[↱]** `▸mi` | **km to miles** | Converts X from kilometres to miles. | `10 ▸mi → 6.2137` |
| **[↰]** `▸θ,r` | **Rectangular to polar** | Y=y, X=x becomes X=r, Y=θ. | `4 ENTER 3 ▸θ,r → r=5, θ=53.13` |
| **[↱]** `▸y,x` | **Polar to rectangular** | Y=θ, X=r becomes X=x, Y=y. | `60 ENTER 2 ▸y,x → X=1, Y=1.7321` |
| **[↰]** `▸HR` | **H.MMSS to decimal** | Converts H.MMSS to decimal hours/degrees. | `1.3 ▸HR → 1.5` |
| **[↱]** `▸HMS` | **Decimal to H.MMSS** | Converts decimal hours/degrees to H.MMSSss. | `1.5 ▸HMS → 1.3` |
| **[↰]** `▸DEG` | **Radians to degrees** | Converts X from radians to degrees. | `π ▸DEG → 180` |
| **[↱]** `▸RAD` | **Degrees to radians** | Converts X from degrees to radians. | `180 ▸RAD → 3.14159` |
| **[↰]** `▸kg` | **Pounds to kg** | Converts X from pounds to kilograms. | `10 ▸kg → 4.5359` |
| **[↱]** `▸lb` | **kg to pounds** | Converts X from kilograms to pounds. | `10 ▸lb → 22.0462` |
| **[↰]** `▸°C` | **°F to °C** | Converts X from Fahrenheit to Celsius. | `212 ▸°C → 100` |
| **[↱]** `▸°F` | **°C to °F** | Converts X from Celsius to Fahrenheit. | `100 ▸°F → 212` |
| **[↰]** `▸cm` | **Inches to cm** | Converts X from inches to centimetres. | `1 ▸cm → 2.54` |
| **[↱]** `▸in` | **cm to inches** | Converts X from centimetres to inches. | `2.54 ▸in → 1` |
| **[↰]** `▸l` | **Gallons to litres** | Converts X from US gallons to litres. | `1 ▸l → 3.7854` |
| **[↱]** `▸gal` | **Litres to gallons** | Converts X from litres to US gallons. | `3.785412 ▸gal → 1` |

### Arithmetic

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `÷` | **Divide** | Y÷X; result in X, stack drops. | `5 ENTER 3 ÷ → 1.6667` |
| `×` | **Multiply** | Y×X; result in X, stack drops. | `6 ENTER 7 × → 42` |
| `-` | **Subtract** | Y−X; result in X, stack drops. | `10 ENTER 4 − → 6` |
| `𝑥∥𝑦` | **Parallel** | X∥Y = XY/(X+Y), e.g. parallel resistors; stack drops. | `6 ENTER 3 x∥y → 2` |
| `+` | **Add** | Y+X; result in X, stack drops. | `2 ENTER 3 + → 5` |

### Tests

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `𝑥?𝑦` | **x?y menu** | Opens x=y, x≠y, x>y, x<y, x≥y, x≤y; shows YES or NO. | `3 ENTER 3 x?y x=y → YES` |
| **[↱]** `𝑥?0` | **x?0 menu** | Opens x=0, x≠0, x>0, x<0, x≥0, x≤0; shows YES or NO. | `5 x?0 x>0 → YES` |

### Financial

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `TVM` | **TVM solver** | Opens N, I%, PV, PMT, FV, END/BEG; a softkey stores X or solves. | `TVM 10 N 0 I% 1000 PV PMT → -100` |

## Companion App, Firmware & Support

- **iOS & Apple Watch App:** [Download StackCalc on the App Store ↗](https://apps.apple.com/app/id6801788040) — same RPN engine, softkeys, and tutorials in your pocket.
- **Printable Reference Insert:** [Download SC-32 One-Sheet Insert (PDF)](../downloads/sc32_reference_sheet_letter.pdf)
- **Firmware Updates (`.uf2`):** [How to Flash New V2 Firmware](../firmware.md) · [Firmware Directory on GitHub ↗](https://github.com/abagher2/stackcalc/tree/main/firmware)
- **More Manuals & Downloads:** [Free PDF Downloads](../downloads.md)
- **Need help or replacement parts?** [Support & Contact](../support.md)
