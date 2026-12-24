# StackCalc SC-6 — Elementary & Middle-Grade RPN

**K–6 Visual Math & Manipulative Companion** · *K–6 Standards & Classroom STEM Lab*

Welcome to the quick-start hub for your **StackCalc SC-6**. Every worked example and display value on this page is verified directly on the real `RPNCore` calculator engine.

[Try the Interactive App (iOS & Watch)](https://apps.apple.com/us/app/stackcalc-calculator/id6801788040?ppid=adb09508-b8f0-4e64-9913-15c8eabb57a8){ .md-button .md-button--primary } [Download Printable One-Sheet (PDF)](../downloads/sc6_reference_sheet_letter.pdf){ .md-button }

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
3. **Press **[f]** + **[C]** (`?`):**
   - **Once (`HELP: TAP KEY`):** tap *any* key (or shift + key) to open its built-in help card on screen.
   - **Twice:** launch **Interactive Tutorial Mode**, which walks you step-by-step and checks every keypress. Press `C` anytime to exit.

> **Battery Note & Safety:** Requires 1× CR2032 3V lithium coin cell (**not included**). Keep coin cells out of reach of children; swallowing can cause severe injury. Dispose of used cells according to local regulations.

## Assembly Videos

Choose the video matching your faceplate kit. Both include sliding on the **TPU protective pouch**, **lifting the calculator out of the desktop stand for handheld use**, and **turning it on with `C`**:

### Option A: Print-in-Place (PLA / PETG) Faceplate

<video controls playsinline preload="metadata" poster="../assets/videos/stackcalc_assembly_pip_poster.jpg" style="width:100%;max-width:860px;border-radius:8px;border:1px solid #334155;">
  <source src="../assets/videos/stackcalc_assembly_pip.mp4" type="video/mp4">
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_pip.mp4">Download the SC-6 Print-in-Place assembly video (MP4)</a>.
</video>

### Option B: Wood Faceplate + TPU Membrane

*(Insert the TPU membrane straight into the wood faceplate **first**, then slide the combined unit into the chassis.)*

<video controls playsinline preload="metadata" poster="../assets/videos/stackcalc_assembly_wood_poster.jpg" style="width:100%;max-width:860px;border-radius:8px;border:1px solid #334155;">
  <source src="../assets/videos/stackcalc_assembly_wood.mp4" type="video/mp4">
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_wood.mp4">Download the SC-6 Wood + TPU assembly video (MP4)</a>.
</video>

## Never Used RPN? It Takes 30 Seconds

There is no **`=`** button and no parentheses. Type the numbers first, then the operation.

| Calculator | Keystrokes | Result |
|---|---|---|
| Standard | `( 2 + 3 ) × 4 =` | `20` |
| **StackCalc (RPN)** | `2` `ENTER` `3` `+` `4` `×` | **`20`** |

The **4-level stack** (`T`, `Z`, `Y`, `X`) holds your intermediate results on screen so you can see your work as you go.

## Built-in Guided Tutorials

Press **[f]** + **[C]** (`?`) **twice** on your SC-6 to choose from **11 interactive lesson(s)**:

- RPN BASICS
- CALCULATE A TIP
- SPLIT A CHECK
- FRACTIONS
- FRACTION MATH
- FIXED FRACTIONS
- UNIT CONVERSIONS
- TIME CONVERSION
- INTEGER DIVISION
- LASTX & DIVISOR
- STATISTICS

## Worked Examples (Engine-Verified)

Try these common SC-6 workflows right out of the box. Every **Display** value is captured from the real calculator engine.

### Add 1/2 + 1/3 of a pizza

You ate half a pizza and then a third of another. How much pizza is that altogether?

| Keys | Display | What happens |
|---|---|---|
| `0.1.2` `ENTER` | `1/2` | Type 0, point, 1, point, 2 for 1/2. ENTER stores it. |
| `0.1.3` `+` | `5/6` | Type 1/3, then +. The screen shows 5/6 of a pizza. |

### Make 12/18 simpler

Your answer is 12/18 but the teacher wants lowest terms. SIMP shrinks it for you.

| Keys | Display | What happens |
|---|---|---|
| `0.12.18` `ENTER` | `12/18` | Enter 12/18 with two decimal points: 0 . 12 . 18. |
| **[g]** `SIMP` | `2/3` | SIMP divides top and bottom by 6. The screen shows 2/3. |

### Find 2/3 of 3/4

A recipe uses 3/4 cup of milk and you only want 2/3 of it. How much is that?

| Keys | Display | What happens |
|---|---|---|
| `0.2.3` `ENTER` `0.3.4` `×` | `6/12` | Enter 2/3, ENTER, 3/4, then x. The screen shows 6/12. |
| **[g]** `SIMP` | `1/2` | SIMP reduces 6/12 to 1/2 cup. |

### 17 marbles in bags of 5

You have 17 marbles and put 5 in each bag. How many full bags, and how many are left over?

| Keys | Display | What happens |
|---|---|---|
| `17` `ENTER` `5` **[g]** `÷R` | `3` | Divide with remainder. X shows 3 full bags. |
| `𝑥⇄𝑦` | `2` | x<>y shows the leftover 2 marbles. Press x<>y again to go back. |

### Biggest equal groups of 36 and 48

36 boys and 48 girls form teams with equal numbers. What is the biggest team size that works?

| Keys | Display | What happens |
|---|---|---|
| `36` `ENTER` `48` `GCF` | `12` | GCF (greatest common factor) of 36 and 48 is 12. |

### When do 4 and 6 meet?

One bus comes every 4 minutes and another every 6 minutes. When do they arrive together?

| Keys | Display | What happens |
|---|---|---|
| `4` `ENTER` `6` **[f]** `LCM` | `12` | LCM (least common multiple): both buses arrive together after 12 minutes. |

### 15% of a $48 bill

Dinner costs $48 and you want to leave a 15% tip. How much is the tip?

| Keys | Display | What happens |
|---|---|---|
| `48` `ENTER` `15` `%` | `7` | 15% of 48 is 7.2, so the tip is $7.20. |

### Area of a 5 by 8 rectangle

A poster is 5 units wide and 8 units tall. How many square units does it cover?

| Keys | Display | What happens |
|---|---|---|
| `5` `ENTER` `8` **[f]** `RECT` | `40` | Type the two sides, then the area key. The area is 40 square units. |

### Integer mode vs. Decimal mode

Switch between K–3 whole-number display (INT) and full decimal display (f NUM).

| Keys | Display | What happens |
|---|---|---|
| `INT` `17` `ENTER` `5` `÷` | `3` | INT turns on Integer mode (whole numbers only, no decimals). 17 ÷ 5 displays 3. |
| **[f]** `NUM` `17` `ENTER` `5` `÷` | `3.4` | f NUM switches to Decimal mode (full precision). 17 ÷ 5 displays 3.4. |

## Complete Function Reference

Every reachable operation on the SC-6 keypad (104 functions), grouped by category.

### Powers & Logs

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `√𝑥` | **Square root** | Square root of X; replaces X. | `144 f √𝑥 → 12` |
| **[g]** `𝑦ˣ` | **Power** | Y raised to the power X; stack drops. | `2 ENTER 10 g 𝑦ˣ → 1,024` |
| **[g]** `ˣ√𝑦` | **x-th root** | X-th root of Y; result in X, stack drops. | `27 ENTER 3 g ˣ√𝑦 → 3` |
| **[f]** `10ˣ` | **Ten to the x** | Common antilog 10ˣ of X; replaces X. | `3 f 10ˣ → 1,000` |
| **[g]** `LOG` | **Common log** | Base-10 logarithm of X; replaces X. | `1000 g LOG → 3` |
| **[f]** `1/x` | **Reciprocal** | 1 ÷ X; replaces X. | `4.0 f 1/x → 0.25` |

### Probability

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `nCr` | **Combinations** | Choose X from Y: nCr = Y! / (X!(Y−X)!). | `5 ENTER 2 f nCr → 10` |
| **[g]** `nPr` | **Permutations** | Arrange X from Y: nPr = Y! / (Y−X)!. | `5 ENTER 2 g nPr → 20` |
| **[f]** `1…x` | **Random 1…X** | Random integer from 1 to X (inclusive). | `1 f 1…x → 1` |
| **[g]** `t…x` | **Random Y…X** | Random integer from Y to X (inclusive). | `4 ENTER 4 g t…x → 4` |

### Constants

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `𝑒` | **Euler's e** | Pushes e (2.71828...) onto the stack. | `0.0 f 𝑒 → 2.7182818285` |

### Number Parts

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `IP` | **Integer part** | Drops fractional part of X (truncates toward 0). | `3.75 f IP → 3` |
| **[g]** `FP` | **Fractional part** | Keeps fractional part of X; drops integer part. | `3.75 g FP → 0.75` |
| **[g]** `\|x\|` | **Absolute value** | Magnitude of X; replaces X. | `7 +/- g \|x\| → 7` |
| `NUM` | **Whole number** | Switches to whole-number entry/display mode. | — |
| **[f]** `MOD` | **Modulo** | Remainder of Y ÷ X; result in X. | `17 ENTER 5 f MOD → 2` |
| **[g]** `÷R` | **Quotient & remainder** | Y ÷ X: quotient in X, remainder in Y. | `17 ENTER 5 g ÷R → 3` |

### Display

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `$` | **Currency format** | Formats X as currency ($X.XX). | — |
| **[g]** `RND` | **Round** | Rounds the stored value in X to the precision set by DISP (e.g. in FIX 2, π becomes 3.14). | `17 ENTER 5 g RND → 15` |
| `FDISP` | **Fraction display** | Toggles X between decimal and fraction display. | — |
| **[g]** `SHOW` | **SHOW** | Shows full-precision X while held. | — |
| **[f]** `SCI` | **Scientific format** | Displays X in scientific notation. | — |
| **[g]** `FIX` | **Fixed decimals** | Sets fixed decimal places (0–9). | — |

### Fractions

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[g]** `/c` | **Fraction denominator** | Sets max fraction denominator (2–4095). | — |
| `a ᵇ/c` | **Mixed fraction** | Enters or displays mixed fraction a b/c. | `0.7.4 ENTER a ᵇ/c → 1 3/4` |
| **[f]** `d/c` | **Improper fraction** | Converts decimal/mixed X to improper d/c form. | `1.3.4 ENTER f d/c → 7/4` |
| **[g]** `SIMP` | **Simplify step** | Reduces fraction by one common factor. | — |
| **[g]** `a:b` | **Ratio** | Simplifies Y:X to lowest whole-number ratio. | — |
| **[f]** `0.3̄` | **Repeating decimal** | Displays X with repeating-decimal overbar. | — |

### Number Theory

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `GCF` | **Greatest common factor** | GCF of integers Y and X; result in X. | `36 ENTER 48 GCF → 12` |
| **[f]** `LCM` | **Least common multiple** | LCM of integers Y and X; result in X. | `4 ENTER 6 f LCM → 12` |
| `PRIME` | **Prime check** | Tests whether X is prime and shows prime factors. | `13 PRIME → 13` |
| **[f]** `C.FAC` | **Common factors** | Lists factors shared by Y and X. | `12 ENTER 18 f C.FAC → 6` |
| **[g]** `FACT` | **Factor list** | Lists positive factors of integer X. | `60 g FACT → 60` |

### Stack

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `𝑥⇄𝑦` | **Swap X and Y** | Exchanges X and Y registers. | `3 ENTER 5 𝑥⇄𝑦 → 3` |
| **[f]** `R↓` | **Roll down** | Rotates stack down: X goes to T, Y goes to X. | `1 ENTER 2 ENTER 3 f R↓ → 2` |
| `ENTER` | **ENTER** | Copies X into Y (lifts stack) and ends digit entry. | `7 ENTER + → 14` |
| **[f]** `LAST𝑥` | **Last X** | Recalls X as it was before the last operation. | `5 ENTER 3 + f LAST𝑥 → 3` |
| **[f]** `CSTK` | **Clear stack** | Sets all four stack registers (X, Y, Z, T) to 0. | `5 ENTER 6 f CSTK → 0` |

### Modes

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[g]** `REP` | **Repeating helper** | Shows repeating-decimal bar notation for fraction. | `2 g REP × × → 8` |
| `🕒` | **Clock model** | Interactive analog/digital clock learning mode. | — |
| `▦` | **Ten-frame** | Visual ten-frame arithmetic learning mode. | — |
| **[f]** `LINE` | **Number line** | Interactive visual number line mode. | — |
| **[g]** `COUNT` | **Counters** | Visual counting manipulatives mode. | — |
| `🎲` | **Dice roller** | Interactive dice simulation mode. | — |
| **[g]** `FLAGS` | **FLAGS menu** | Opens system flags and settings grid. | — |

### Entry

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `+/-` | **Change sign** | Negates X (or exponent while typing E). | `5.0 +/- → -5.0` |
| **[f]** `E` | **Exponent entry** | Starts a power-of-ten exponent while typing. | `2.0 f E 3 ENTER → 2,000` |
| `<-` | **Backspace / CLx** | Deletes last typed digit; clears X when finished. | `123 <- → 12` |
| `.` | **Decimal point** | Enters a decimal point while typing a number. | `2.5 ENTER → 2.5` |

### Statistics

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `FRQ` | **Frequency** | Shows count/frequency of X in statistics data. | — |
| **[f]** `MED` | **Median** | Median value of stored statistics data. | `g CLΣ 1 Σ+ 3 Σ+ 5 Σ+ 7 Σ+ 9 Σ+ 11 Σ+ 13 Σ+ 15 Σ+ f MED → 8` |
| **[g]** `MODE` | **Mode** | Most frequent value in stored statistics data. | `g CLΣ 2 Σ+ 3 Σ+ 3 Σ+ 5 Σ+ g MODE → 3` |
| `RNG` | **Range** | Range (max − min) of stored statistics data. | `g CLΣ 1 Σ+ 3 Σ+ 5 Σ+ 7 Σ+ 9 Σ+ 11 Σ+ 13 Σ+ 15 Σ+ RNG → 14` |
| **[f]** `MIN` | **Minimum** | Minimum value in stored statistics data. | `g CLΣ 1 Σ+ 3 Σ+ 5 Σ+ 7 Σ+ 9 Σ+ 11 Σ+ 13 Σ+ 15 Σ+ f MIN → 1` |
| **[g]** `MAX` | **Maximum** | Maximum value in stored statistics data. | `g CLΣ 1 Σ+ 3 Σ+ 5 Σ+ 7 Σ+ 9 Σ+ 11 Σ+ 13 Σ+ 15 Σ+ g MAX → 15` |
| `IQR` | **Interquartile range** | IQR (Q3 − Q1) of stored statistics data. | `g CLΣ 1 Σ+ 3 Σ+ 5 Σ+ 7 Σ+ 9 Σ+ 11 Σ+ 13 Σ+ 15 Σ+ IQR → 8` |
| **[f]** `1Q` | **First quartile** | Q1 (25th percentile) of stored statistics data. | `g CLΣ 1 Σ+ 3 Σ+ 5 Σ+ 7 Σ+ 9 Σ+ 11 Σ+ 13 Σ+ 15 Σ+ f 1Q → 4` |
| **[g]** `3Q` | **Third quartile** | Q3 (75th percentile) of stored statistics data. | `g CLΣ 1 Σ+ 3 Σ+ 5 Σ+ 7 Σ+ 9 Σ+ 11 Σ+ 13 Σ+ 15 Σ+ g 3Q → 12` |
| `Σ+` | **Sigma-plus** | Adds X to the statistics list; shows count N. | `g CLΣ 1 Σ+ 3 Σ+ 5 Σ+ 7 Σ+ 9 Σ+ 11 Σ+ 13 Σ+ 15 Σ+ N → 8` |
| **[f]** `Σ−` | **Sigma-minus** | Removes X from the statistics list; shows N. | `g CLΣ 4 Σ+ 9 Σ+ 9 f Σ− N → 1` |
| **[g]** `MAD` | **Mean abs deviation** | MAD of stored statistics data. | `g CLΣ 1 Σ+ 3 Σ+ 5 Σ+ 7 Σ+ 9 Σ+ 11 Σ+ 13 Σ+ 15 Σ+ g MAD → 4` |
| `N` | **Count N** | Number of items in stored statistics data. | `g CLΣ 1 Σ+ 3 Σ+ 5 Σ+ 7 Σ+ 9 Σ+ 11 Σ+ 13 Σ+ 15 Σ+ N → 8` |
| **[f]** `Σx` | **Sum Σx** | Sum of all items in stored statistics data. | `g CLΣ 1 Σ+ 3 Σ+ 5 Σ+ 7 Σ+ 9 Σ+ 11 Σ+ 13 Σ+ 15 Σ+ f Σx → 64` |
| **[g]** `x̄` | **Mean** | Arithmetic mean x̄ of stored statistics data. | `g CLΣ 1 Σ+ 3 Σ+ 5 Σ+ 7 Σ+ 9 Σ+ 11 Σ+ 13 Σ+ 15 Σ+ g x̄ → 8` |
| **[g]** `CLΣ` | **Clear stats** | Clears all accumulated Σ+ statistics sums. | `5 Σ+ g CLΣ N → 0` |

### Percent

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `%` | **Percent** | X% of Y; result in X, Y is kept. | `200 ENTER 15 % → 30` |
| **[f]** `▸%` | **To percent** | Multiplies X by 100 as a percentage. | `0.25 f ▸% → 25` |
| **[g]** `%CHG` | **Percent change** | Percent change from Y to X; result in X. | `50 ENTER 60 g %CHG → 20` |

### Conversion

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `▸HR` | **H.MMSS to decimal** | Converts H.MMSS time to decimal hours. | `1.30 f ▸HR → 1.5` |
| **[g]** `▸HMS` | **Decimal to H.MMSS** | Converts decimal hours to H.MMSS. | `1.5 g ▸HMS → 1.3` |
| **[f]** `▸g` | **oz to grams** | Converts X from ounces to grams. | `2.0 f ▸g → 56.69904` |
| **[g]** `▸oz` | **Grams to oz** | Converts X from grams to ounces. | `100.0 g ▸oz → 3.5273965838` |
| **[f]** `▸ft` | **Miles to feet** | Converts X from miles to feet (×5280). | `2.0 f ▸ft → 10,560` |
| **[g]** `▸mi` | **km to miles** | Converts X from kilometres to miles. | `5280.0 g ▸mi → 1` |
| **[f]** `▸mL` | **fl oz to mL** | Converts X from US fl oz to millilitres. | `2.0 f ▸mL → 59.14706` |
| **[g]** `▸fl` | **mL to fl oz** | Converts X from mL to US fluid ounces. | `100.0 g ▸fl → 3.3814022202` |
| **[f]** `▸kg` | **lb to kg** | Converts X from pounds to kilograms. | `10.0 f ▸kg → 4.5359237` |
| **[g]** `▸lb` | **kg to lb** | Converts X from kilograms to pounds. | `10.0 g ▸lb → 22.046226218` |
| **[f]** `▸°C` | **°F to °C** | Converts X from Fahrenheit to Celsius. | `212.0 f ▸°C → 100` |
| **[g]** `▸°F` | **°C to °F** | Converts X from Celsius to Fahrenheit. | `100.0 g ▸°F → 212` |
| **[f]** `▸cm` | **Inches to cm** | Converts X from inches to centimetres. | `10.0 f ▸cm → 25.4` |
| **[g]** `▸in` | **cm to inches** | Converts X from centimetres to inches. | `25.4 g ▸in → 10` |
| **[f]** `▸L` | **Gallons to liters** | Converts X from US gallons to liters. | `1.0 f ▸L → 3.785411784` |
| **[g]** `▸gal` | **Liters to gallons** | Converts X from liters to US gallons. | `3.785411784 g ▸gal → 1` |

### Geometry

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `RECT` | **Rectangle area** | Area Y × X for width and height. | `5 ENTER 8 f RECT → 40` |
| **[g]** `TRI` | **Triangle area** | Area ½·Y·X for base and height. | `14 ENTER 9 g TRI → 63` |
| **[f]** `CIRC` | **Circle area** | Area π·r² for radius r in X. | `10.0 f CIRC → 314.15926536` |
| **[g]** `HYP` | **Hypotenuse** | Computes √(Y² + X²); stack drops. | `3 ENTER 4 g HYP → 5` |
| **[f]** `PRISM` | **Prism volume** | Volume of rectangular prism (Z·Y·X). | `12 ENTER 5 f PRISM → 60` |
| **[g]** `CONE` | **Cone volume** | Volume ⅓·π·r²·h (Y=r, X=h). | `12 ENTER 9 g CONE → 36` |

### Arithmetic

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `÷` | **Divide** | Y ÷ X; result in X, stack drops. | `6.0 ENTER 4 ÷ → 1.5` |
| `×` | **Multiply** | Y × X; result in X, stack drops. | `6 ENTER 7 × → 42` |
| `-` | **Subtract** | Y − X; result in X, stack drops. | `12 ENTER 5 - → 7` |
| `+` | **Add** | Y + X; result in X, stack drops. | `8 ENTER 5 + → 13` |

### System

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `C` | **C (clear / wake)** | Clears entry, exits menus/errors; wakes calculator. | — |
| **[f]** `?` | **Tutorial / Quiz** | Starts built-in guided tutorials and practice. | — |
| **[g]** `OFF` | **Off** | Puts the calculator to sleep; memory is kept. | — |

### Memory

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `REGS` | **REGS viewer** | Opens read-only register and stack browser. | — |

### Tests

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `≠` | **Not equal** | Compares Y ≠ X; shows YES or NO. | — |
| **[f]** `>` | **Greater than** | Compares Y > X; shows YES or NO. | — |
| **[g]** `<` | **Less than** | Compares Y < X; shows YES or NO. | — |
| **[f]** `≥` | **Greater or equal** | Compares Y ≥ X; shows YES or NO. | — |
| **[g]** `≤` | **Less or equal** | Compares Y ≤ X; shows YES or NO. | — |

## Companion App, Firmware & Support

- **iOS & Apple Watch App:** [Download StackCalc on the App Store ↗](https://apps.apple.com/us/app/stackcalc-calculator/id6801788040?ppid=adb09508-b8f0-4e64-9913-15c8eabb57a8) — same RPN engine, softkeys, and tutorials in your pocket.
- **Printable Reference Insert:** [Download SC-6 One-Sheet Insert (PDF)](../downloads/sc6_reference_sheet_letter.pdf)
- **Firmware Updates (`.uf2`):** [How to Flash New V2 Firmware](../firmware.md) · [Firmware Directory on GitHub ↗](https://github.com/abagher2/stackcalc/tree/main/firmware)
- **More Manuals & Downloads:** [Free PDF Downloads](../downloads.md)
- **Need help or replacement parts?** [Support & Contact](../support.md)
