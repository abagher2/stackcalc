# StackCalc SC-60 — Chemistry & Wet-Lab RPN

**Analytical Chemistry & Biochemistry** · *ACS Chemistry / AP Chem / MCAT Compliant*

Welcome to the quick-start hub for your **StackCalc SC-60**. Every worked example and display value on this page is verified directly on the real `RPNCore` calculator engine.

[Try the Interactive App (iOS & Watch)](https://apps.apple.com/app/id6801788040){ .md-button .md-button--primary } [Download Printable One-Sheet (PDF)](../downloads/sc60_reference_sheet_letter.pdf){ .md-button }

## Start Here (First 3 Minutes)

1. **Assemble face down** on a soft cloth — every part slides lengthwise through the open top end:
   1. Chassis face down
   2. **Keypad print-in-place faceplate** *(install BEFORE the screen faceplate)*
   3. Upper screen faceplate
   4. TPU membrane
   5. Insert a **CR2032 coin cell (not included, flat `+` side up)** into the PCB holder, then slide in the PCB
   6. Closed top cap (no battery holder)
   7. **Keep the 4 packaging corners** — interlock them into your desk stand
   8. Dock your calculator at 78°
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
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_pip.mp4">Download the SC-60 Print-in-Place assembly video (MP4)</a>.
</video>

### Option B: Wood Faceplate + TPU Membrane

*(Insert the TPU membrane straight into the wood faceplate **first**, then slide the combined unit into the chassis.)*

<video controls playsinline preload="metadata" poster="../assets/videos/stackcalc_assembly_wood_poster.jpg" style="width:100%;max-width:860px;border-radius:8px;border:1px solid #334155;">
  <source src="../assets/videos/stackcalc_assembly_wood.mp4" type="video/mp4">
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_wood.mp4">Download the SC-60 Wood + TPU assembly video (MP4)</a>.
</video>

## Never Used RPN? It Takes 30 Seconds

There is no **`=`** button and no parentheses. Type the numbers first, then the operation.

| Calculator | Keystrokes | Result |
|---|---|---|
| Standard | `( 2 + 3 ) × 4 =` | `20` |
| **StackCalc (RPN)** | `2` `ENTER` `3` `+` `4` `×` | **`20`** |

The **4-level stack** (`T`, `Z`, `Y`, `X`) holds your intermediate results on screen so you can see your work as you go.

## Built-in Guided Tutorials

Press **[f]** + **[C]** (`?`) **twice** on your SC-60 to choose from **3 interactive lesson(s)**:

- REAGENT MASS (RPN)
- LAB STOICHIOMETRY
- BUFFER PH (BUF)

## Worked Examples (Engine-Verified)

Try these common SC-60 workflows right out of the box. Every **Display** value is captured from the real calculator engine.

### Molar mass of water, H₂O

Every grams-to-moles conversion starts with a molar mass. Let the SC-60 add up the atoms for you.

| Keys | Display | What happens |
|---|---|---|
| `MW` | `0` | Open the MW workspace. Softkey F4 is FML (formula entry). |
| **[FML]** | `FML: _` | FML: the display asks for a formula (FML: _). |
| **[NUM]** `2` | `FML: 2_` | NUM mode. Type the count first: 2 hydrogens. |
| **[ELE]** `H` `O` | `FML: 2H O_` | ELE mode. Type the element letters printed on the keys: H (on RCL), O (on +/−). 2 H O = H₂O. |
| **[FML]** | `18.015` | FML again to finish. X now holds the molar mass: 18.015 g/mol. |

### Moles in 36 g of water

A student weighs 36 g of water and needs the number of moles (n = mass ÷ molar mass).

| Keys | Display | What happens |
|---|---|---|
| `36` `ENTER` | `36` | Put the mass in the stack first (it waits in Y). |
| `MW` **[FML]** **[NUM]** `2` **[ELE]** `H` `O` **[FML]** | `18.015` | MW, FML, 2 H O, FML: the molar mass of H₂O lands in X, the mass is in Y. |
| `÷` | `1.9983347211` | mass ÷ molar mass = 1.998 mol of water. |

### Molar mass of sulfuric acid, H₂SO₄

Counts always come before the element they multiply: 2 H, S, 4 O.

| Keys | Display | What happens |
|---|---|---|
| `MW` **[FML]** | `FML: _` | Open MW, then FML. |
| **[NUM]** `2` **[ELE]** `H` `S` | `FML: 2H S_` | NUM 2, ELE H S. (2 H, then 1 S.) |
| **[NUM]** `4` **[ELE]** `O` | `FML: 2H S 4O_` | NUM 4, ELE O: 4 oxygens. |
| **[FML]** | `98.072` | FML to finish: 98.072 g/mol. |

### Weigh out NaCl for 250 mL of 0.50 M

Moles needed = molarity × volume. Mass to weigh = moles × molar mass.

| Keys | Display | What happens |
|---|---|---|
| `0.5` `ENTER` `0.25` **[f]** `RXN` | `0.125` | RXN: 0.50 M × 0.250 L = 0.125 mol of NaCl. |
| `MW` **[FML]** `N` `A` `C` `L` **[FML]** | `58.44` | MW, FML, type N A C L, FML: molar mass 58.44 g/mol in X, moles in Y. |
| `×` | `7.305` | moles × molar mass = about 7.31 g of NaCl to weigh out. |

### Dilute 2.0 M stock to 100 mL of 0.10 M

C₁V₁ = C₂V₂. Enter what you know, then solve for what you need.

| Keys | Display | What happens |
|---|---|---|
| `C₁V₁` | `0` | Open the dilution workspace. Softkeys: C=C₁, V=V₁, D=C₂, U=V₂. |
| `2` **[C]** | `2` | Stock concentration C₁ = 2 M. |
| `0.1` **[D]** | `0.1` | Target concentration C₂ = 0.10 M. |
| `100` **[U]** | `100` | Final volume V₂ = 100 mL. |
| **[g]** `SOLVE` **[V]** | `5` | SOLVE then V: you need 5 mL of stock, topped up to 100 mL. |

### pH of an acetate buffer

Henderson–Hasselbalch: pH = pKa + log([A⁻]/[HA]). Acetic acid pKa = 4.76, [A⁻] = 0.10 M, [HA] = 0.050 M.

| Keys | Display | What happens |
|---|---|---|
| **[f]** `BUF` | `0` | Open the buffer workspace. Softkeys: P=pH, K=pKa, A=[A⁻], H=[HA]. |
| `4.76` **[K]** | `4.76` | pKa = 4.76. |
| `0.1` **[A]** `0.05` **[H]** | `0.05` | [A⁻] = 0.10 and [HA] = 0.050. |
| **[g]** `SOLVE` **[P]** | `5.0610299957` | SOLVE then P: pH = 5.061. |

### Identify an unknown acid from its pKa

A buffer has [A⁻] = 45 mM, [HA] = 15 mM and reads pH 4.25 on the meter. What is the pKa?

| Keys | Display | What happens |
|---|---|---|
| **[f]** `BUF` `4.25` **[P]** | `4.25` | Open BUF, store pH = 4.25. |
| `45` **[A]** `15` **[H]** | `15` | [A⁻] = 45 and [HA] = 15 (same units). |
| **[g]** `SOLVE` **[K]** | `3.7728787453` | SOLVE then K: pKa = 3.773, close to glycolic acid (3.83). |

### pH of 0.001 M hydrochloric acid

pH = −log[H⁺]. HCl is a strong acid, so [H⁺] = 0.001 M.

| Keys | Display | What happens |
|---|---|---|
| `0.001` | `0.001` | Type the hydrogen-ion concentration. |
| `pH` | `3` | pH key: the display shows 3. |

### Atomic mass from the atomic number

Look up an element by Z. Iron is element 26.

| Keys | Display | What happens |
|---|---|---|
| `26` `Z` | `55.845` | Z returns the atomic mass of iron (Fe): 55.845 g/mol. |

### Concentration from absorbance (Beer–Lambert)

A = εbc. A = 0.680, ε = 42,500 M⁻¹cm⁻¹, path length b = 1 cm. Find c.

| Keys | Display | What happens |
|---|---|---|
| **[g]** `εbc` | `0` | Open the workspace. Softkeys: A, E (ε), B (path), C (concentration). |
| `0.68` **[A]** `42500` **[E]** `1` **[B]** | `1` | Store A = 0.68, ε = 42500, b = 1. |
| **[g]** `SOLVE` **[C]** | `1.6E-5` | SOLVE then C: c = 1.6×10⁻⁵ M (16 µM). |

### Pressure of 1 mol of gas at STP volume

PV = nRT in SI units: P in Pa, V in m³, T in K. 1 mol at 273.15 K occupies 22.414 L = 0.022414 m³.

| Keys | Display | What happens |
|---|---|---|
| **[g]** `PVT` | `0` | Open the gas-law workspace. Softkeys: P, V, N, T. |
| `0.022414` **[V]** `1` **[N]** `273.15` **[T]** | `273.15` | V = 0.022414 m³, n = 1 mol, T = 273.15 K. |
| **[g]** `SOLVE` **[P]** | `101,324.8623` | SOLVE then P: about 101,325 Pa = 1 atm. |

## Complete Function Reference

Every reachable operation on the SC-60 keypad (95 functions), grouped by category.

### Arithmetic

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `√x` | **Square root** | Replaces X with its square root; error if X is negative. | `144 √x → 12` |
| **[f]** `x2` | **Square** | Replaces X with X². | `12 f x² → 144` |
| `ex` | **e to the x** | Replaces X with eˣ (natural exponential). | `1 eˣ → 2.71828` |
| **[f]** `10x` | **10 to the x** | Replaces X with 10ˣ. | `3 f 10ˣ → 1000` |
| `LOG` | **Common log** | Replaces X with log₁₀(X); X must be positive. | `1000 LOG → 3` |
| **[f]** `LN` | **Natural log** | Replaces X with ln(X); X must be positive. | `100 f LN → 4.60517` |
| **[f]** `yx` | **Y to the x** | Y raised to the power X; result in X, stack drops. | `2 ENTER 10 f yˣ → 1024` |
| **[g]** `x−1` | **Reciprocal** | Replaces X with 1/X; error if X = 0. | `8 g x⁻¹ → 0.125` |
| **[g]** `%` | **Percent** | X% of Y; result in X, Y is kept (not dropped). | `200 ENTER 15 g % → 30` |
| **[g]** `Δ%` | **Percent change** | Percent change from Y to X: (X−Y)/Y×100; Y is kept. | `80 ENTER 100 g Δ% → 25` |
| `+/-` | **Change sign** | Negates X (or the exponent while typing). | `5 +/− ENTER → −5` |
| `÷` | **Divide** | Y÷X; result in X, stack drops; error if X = 0. | `5 ENTER 3 ÷ → 1.6667` |
| `×` | **Multiply** | Y×X; result in X, stack drops. | `0.5 ENTER 40 × → 20` |
| `-` | **Subtract** | Y−X; result in X, stack drops. | `20 ENTER 7.5 − → 12.5` |
| `+` | **Add** | Y+X; result in X, stack drops. | `12.5 ENTER 7.5 + → 20` |

### Chemistry

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[g]** `Keq` | **Equilibrium ΔG°** | ΔG°=−R·T·ln K: Y=T, X=K; result in X, stack drops. | `298.15 ENTER 100 g Keq → −11416` |
| **[g]** `Ea` | **Arrhenius factor** | exp(−Ea/(R·T)): Y=Ea (J/mol), X=T (K); stack drops. | `50000 ENTER 300 g Ea → 1.96E-9` |
| **[g]** `pKa` | **pKa** | Replaces X (Ka) with −log₁₀(X). | `0.000018 g pKa → 4.7447` |
| `Z` | **Element by Z** | Z (1-118) → element atomic mass in X; on a formula gives its Z; at X=0 starts formula entry. | — |
| `MW` | **Molar mass** | Opens MW workspace; FML builds a formula (ELE letters, NUM counts) and returns molar mass in X. | `MW FML N A C L FML → 58.44` |
| **[f]** `w/w` | **Mass percent (w/w)** | X÷Y×100 as percent; with a formula and element it gives that element's mass percent. | `20 ENTER 5 f w/w → 25` |
| **[g]** `εbc` | **Beer–Lambert (εbc)** | A=ε·b·c: on the stack Z×Y×X; with empty stack opens EBC workspace. | `42500 ENTER 1 ENTER 0.00002 g εbc → 0.85` |
| **[f]** `HH` | **Henderson–Hasselbalch** | pH = pKa + log(base/acid): Z=pKa, Y=base, X=acid; result in X, stack drops 2. | `4.76 ENTER 0.1 ENTER 0.05 f HH → 5.061` |
| **[g]** `E°` | **Nernst (E°)** | E=E°−0.05916·log Q (n=1): Y=E°, X=Q; stack drops. | `1.1 ENTER 10 g E° → 1.04084` |
| `C1V1` | **Dilution C₁V₁** | C₁V₁=C₂V₂ workspace; on the stack Z×Y÷X, e.g. C₂, V₂, C₁ → V₁. | `0.1 ENTER 100 ENTER 2 C₁V₁ → 5` |
| **[f]** `RXN` | **Stoichiometry (RXN)** | Moles = C×V: Y×X; result in X, stack drops. | `0.5 ENTER 0.25 f RXN → 0.125` |
| **[g]** `w/v` | **Weight/volume %** | X÷Y×100: solute mass over volume as percent; stack drops. | `250 ENTER 5 g w/v → 2` |
| **[g]** `CLAU` | **Clausius–Clapeyron** | P₂=P₁·exp(−ΔH/R·(1/T₂−1/T₁)), ΔH default 40650 J/mol: Z=P₁,Y=T₁,X=T₂. | `101.325 ENTER 373.15 ENTER 353.15 g CLAU → 47.3` |
| **[f]** `ΔG` | **Gibbs free energy** | ΔG=ΔH−T·ΔS: Z=ΔH, Y=T, X=ΔS; with Y,X only uses T=298.15. | `92000 +/− ENTER 298.15 ENTER 198.7 +/− f ΔG → −32757.6` |
| **[f]** `EQV` | **Titration (EQV)** | Equivalence A×V=B×U: on the stack Z×Y÷X, e.g. N_a, V_a, N_b → V_b. | `0.1 ENTER 25 ENTER 0.2 f EQV → 12.5` |
| **[g]** `PVT` | **Ideal gas (PVT)** | Volume V=nRT/P (L, atm, K): Z=n, Y=T, X=P; empty stack opens PVT workspace. | `1 ENTER 273.15 ENTER 1 g PVT → 22.414` |
| **[g]** `%Y` | **Percent yield** | X÷Y×100: actual over theoretical yield; stack drops. | `25 ENTER 20 g %Y → 80` |
| `pH` | **pH** | Replaces X (H⁺ molarity) with −log₁₀(X). | `0.001 pH → 3` |
| **[f]** `BUF` | **Buffer workspace** | Opens BUF workspace: P = K + LOG(A/H); with Z,Y,X on the stack computes pH directly. | `7.21 ENTER 0.3 ENTER 0.1 g BUF → 7.6871` |
| **[g]** `CAL` | **Calorimetry (CAL)** | q=m·c·ΔT: Z=c, Y=m, X=ΔT; with Y,X only uses water c=4.184; empty opens CAL workspace. | `4.184 ENTER 50 ENTER 10 g CAL → 2092` |

### Stats

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[g]** `s,σ` | **Std deviation menu** | Opens a menu to pick sample or population standard deviation (s, σ). | `2 Σ+ 4 Σ+ 6 Σ+ g s,σ F1 → 2` |
| `Σ+` | **Sum add** | Adds X (and Y) to the statistics sums; X shows n. | `5 Σ+ → 1` |
| **[f]** `Σ-` | **Sum subtract** | Removes X (and Y) from the statistics sums; X shows n. | `5 Σ+ 9 Σ+ 9 Σ− → 1` |

### Memory

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `STO` | **Store** | Stores X in a register: STO then register number or letter. | `42 STO 1 … RCL 1 → 42` |
| `RCL` | **Recall** | Recalls a register into X: RCL then register number or letter. | `42 STO 1, 5, RCL 1 → 42` |
| **[f]** `REGS` | **Register view** | Opens the register viewer to browse stored values. | — |

### Programming

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[g]** `EQN` | **Equation editor** | Opens the equation editor to enter, save or list user equations. | — |
| `XEQ` | **Execute** | Opens the execute menu to run a saved equation/program by label. | — |
| **[f]** `FN=` | **Function = equation** | Opens the saved-equation menu to pick an equation. | — |
| **[g]** `SOLVE` | **Solve** | Solves the open equation workspace for the selected (unknown) variable softkey. | — |

### Reference

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `ION` | **Polyatomic ions** | Opens the polyatomic ion table (scroll with ↑/↓). | — |
| **[g]** `▦` | **Lookup table** | Toggles the on-screen SC-60 reference table (scroll with ↑/↓). | — |

### Trig

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `SIN` | **Sine** | Sine of X (angle in current mode, degrees by default). | `30 SIN → 0.5` |
| **[f]** `ASIN` | **Arc sine** | Inverse sine of X, in current angle mode. | `0.5 f ASIN → 30` |
| `COS` | **Cosine** | Cosine of X (current angle mode). | `60 COS → 0.5` |
| **[f]** `ACOS` | **Arc cosine** | Inverse cosine of X, in current angle mode. | `0.5 f ACOS → 60` |
| `TAN` | **Tangent** | Tangent of X (current angle mode). | `45 TAN → 1` |
| **[f]** `ATAN` | **Arc tangent** | Inverse tangent of X, in current angle mode. | `1 f ATAN → 45` |

### Constants

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[g]** `π` | **Pi** | Pushes π (3.14159…) into X. | `g π → 3.14159` |
| **[g]** `R` | **Gas constant R** | Pushes R = 8.314462618 J/(mol·K) into X. | `g R → 8.31446` |
| **[g]** `h` | **Planck h** | Pushes h = 6.62607015×10⁻³⁴ J·s into X. | `g h → 6.62607E-34` |
| **[f]** `kB` | **Boltzmann kB** | Pushes kB = 1.380649×10⁻²³ J/K into X. | `f kB → 1.38065E-23` |
| **[g]** `c` | **Speed of light c** | Pushes c = 299 792 458 m/s into X. | `g c → 299792458` |

### Stack

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `ENTER` | **Enter** | Copies X into Y (stack lifts); terminates number entry. | `7 ENTER + → 14` |
| **[f]** `LASTx` | **Last X** | Recalls the X value used before the last operation, pushing it. | `5 ENTER 3 + f LASTx → 3` |
| `x⇄y` | **Swap X and Y** | Exchanges X and Y. | `2 ENTER 10 x⇄y ÷ → 5` |
| **[f]** `R↓` | **Roll down** | Rotates the stack down: X gets Y; old X goes to the top. | `1 ENTER 2 ENTER 3 f R↓ → 2` |
| **[g]** `R↑` | **Roll up** | Rotates the stack up: old top goes to X, X goes to Y. | `1 ENTER 2 ENTER 3 ENTER 4 g R↑ → 1` |

### Display

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[g]** `SHOW` | **Show** | Shows X at full precision while the key is held; stack is unchanged. | — |
| **[f]** `DISP` | **Display menu** | Sets display precision & format: FIX (n decimals), SCI (scientific), ENG (×10³ⁿ), or ALL (full precision). FIX/SCI/ENG prompt for 0–9 digits. | — |
| **[f]** `↑` | **Scroll up** | Scrolls the open table/list up one line. | — |
| **[f]** `FDISP` | **Fraction display** | Opens the FDISP (fraction display) selector. | — |
| **[g]** `/c` | **Fraction mode** | Switches the display to fraction (a b/c) mode. | — |
| **[f]** `↓` | **Scroll down** | Scrolls the open table/list down one line. | — |

### Modes

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `MODES` | **Modes menu** | Opens the MODES menu (angle mode etc.) with softkeys. | — |
| **[g]** `FLAGS` | **Flags menu** | Opens the FLAGS menu to view/set user flags. | — |

### Editing

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `E` | **Enter exponent** | Starts exponent (EEX) entry: following digits are the power of ten. | `1.5 E 3 ENTER → 1500` |
| `<-` | **Backspace** | Deletes the last typed digit; with a computed X it clears X. | `123 ← ENTER → 12` |
| **[f]** `CLEAR` | **Clear X** | Clears the X register (to 0); in an equation workspace clears its variables. | — |
| `C` | **Clear all** | Clears stack and pending entry state; also cancels tutorials/alpha entry. | — |
| `.` | **Decimal point** | Inserts a decimal point in the number being typed. | — |

### Energy

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `▸eV` | **Joules to eV** | Converts X from joules to electron-volts (÷1.602176634×10⁻¹⁹). | `1.602176634 E −19 f ▸eV → 1` |
| **[g]** `▸J` | **eV to joules** | Converts X from electron-volts to joules (×1.602176634×10⁻¹⁹). | `2 g ▸J(eV) → 3.20435E-19` |
| **[f]** `▸J` | **cal to joules** | Converts X from calories to joules (×4.184). | `100 f ▸J(cal) → 418.4` |
| **[g]** `▸cal` | **Joules to cal** | Converts X from joules to calories (÷4.184). | `418.4 g ▸cal → 100` |

### Pressure

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `▸atm` | **kPa to atm** | Converts X from kilopascals to atmospheres (÷101.325). | `202.65 f ▸atm → 2` |
| **[g]** `▸kPa` | **atm to kPa** | Converts X from atmospheres to kilopascals (×101.325). | `2 g ▸kPa → 202.65` |

### Conversion

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `▸M` | **g/L to molarity** | Divides g/L (Y) by molar mass of the formula in X → mol/L; stack drops. Needs a formula in X. | `29.22 ENTER MW NaCl f ▸M → 0.5` |
| **[g]** `▸g/L` | **Molarity to g/L** | Molarity (Y) × molar mass of the formula in X → g/L; stack drops. Needs a formula in X. | `0.5 ENTER MW NaCl g ▸g/L → 29.22` |
| **[f]** `▸kg` | **lb to kg** | Converts X from pounds to kilograms (×0.45359237). | `10 f ▸kg → 4.53592` |
| **[g]** `▸lb` | **kg to lb** | Converts X from kilograms to pounds. | `1 g ▸lb → 2.20462` |
| **[f]** `▸°C` | **°F to °C** | Converts X from Fahrenheit to Celsius. | `212 f ▸°C → 100` |
| **[g]** `▸°F` | **°C to °F** | Converts X from Celsius to Fahrenheit. | `100 g ▸°F → 212` |
| **[f]** `▸g` | **Moles to grams** | With a formula in X and moles in Y, gives grams = Y×molar mass; stack drops. | `2 ENTER MW H₂O f ▸g → 36.03` |
| **[g]** `▸mol` | **Grams to moles** | With a formula in X and grams in Y, gives moles = Y÷molar mass; stack drops. | `36 ENTER MW H₂O g ▸mol → 1.998` |
| **[g]** `▸l` | **Gallons to liters** | Converts X from US gallons to liters (×3.785411784). | `2 g ▸l → 7.5708` |

### Spectroscopy

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `▸nm` | **Wavenumber to nm** | Converts X from cm⁻¹ to nanometers (10⁷÷X). | `20000 f ▸nm → 500` |
| **[g]** `▸WN` | **nm to wavenumber** | Converts X from nanometers to cm⁻¹ (10⁷÷X). | `500 g ▸WN → 20000` |

### Help

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `?` | **Quiz** | Starts the built-in practice quiz/tutorial prompt. | — |

### System

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[g]** `OFF` | **Off** | Powers the calculator off. | — |

## Companion App, Downloads & Support

- **iOS & Apple Watch App:** [Download StackCalc on the App Store ↗](https://apps.apple.com/app/id6801788040) — same RPN engine, softkeys, and tutorials in your pocket.
- **Printable Reference Insert:** [Download SC-60 One-Sheet Insert (PDF)](../downloads/sc60_reference_sheet_letter.pdf)
- **More Manuals & Downloads:** [Free PDF Downloads](../downloads.md)
- **Need help or replacement parts?** [Support & Contact](../support.md)
