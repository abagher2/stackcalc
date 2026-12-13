# StackCalc SC-80 — Clinical Nursing & Pharmacy RPN

**Bedside Dosing, IV Rate & Renal CrCl** · *NCLEX / NAPLEX Validated Formulae*

Welcome to the quick-start hub for your **StackCalc SC-80**. Every worked example and display value on this page is verified directly on the real `RPNCore` calculator engine.

[Try the Interactive App (iOS & Watch)](https://apps.apple.com/app/id6801788040){ .md-button .md-button--primary } [Download Printable One-Sheet (PDF)](../downloads/sc80_reference_sheet_letter.pdf){ .md-button }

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
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_pip.mp4">Download the SC-80 Print-in-Place assembly video (MP4)</a>.
</video>

### Option B: Wood Faceplate + TPU Membrane

*(Insert the TPU membrane straight into the wood faceplate **first**, then slide the combined unit into the chassis.)*

<video controls playsinline preload="metadata" poster="../assets/videos/stackcalc_assembly_wood_poster.jpg" style="width:100%;max-width:860px;border-radius:8px;border:1px solid #334155;">
  <source src="../assets/videos/stackcalc_assembly_wood.mp4" type="video/mp4">
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_wood.mp4">Download the SC-80 Wood + TPU assembly video (MP4)</a>.
</video>

## Never Used RPN? It Takes 30 Seconds

There is no **`=`** button and no parentheses. Type the numbers first, then the operation.

| Calculator | Keystrokes | Result |
|---|---|---|
| Standard | `( 2 + 3 ) × 4 =` | `20` |
| **StackCalc (RPN)** | `2` `ENTER` `3` `+` `4` `×` | **`20`** |

The **4-level stack** (`T`, `Z`, `Y`, `X`) holds your intermediate results on screen so you can see your work as you go.

## Built-in Guided Tutorials

Press **[f]** + **[C]** (`?`) **twice** on your SC-80 to choose from **3 interactive lesson(s)**:

- DAILY DOSE (RPN)
- BODY SURFACE AREA
- VASOACTIVE DRIP (DRP)

## Worked Examples (Engine-Verified)

Try these common SC-80 workflows right out of the box. Every **Display** value is captured from the real calculator engine.

### Creatinine clearance (Cockcroft–Gault)

Renally cleared drugs are dosed by CrCl: here a 68-year-old man, 88 kg, creatinine 1.6 mg/dL.

| Keys | Display | What happens |
|---|---|---|
| `68` `ENTER` `88` `ENTER` `1.6` `GFR` | `55` | Age, weight (kg), serum creatinine (mg/dL), then GFR: CrCl = 55.0 mL/min. |

### Body surface area (Mosteller)

Chemotherapy and many paediatric doses are written per m², so BSA comes first.

| Keys | Display | What happens |
|---|---|---|
| `175` `ENTER` `88` `BSA` | `2.068278941` | Height 175 cm, weight 88 kg, then BSA: 2.0683 m². |

### Dopamine 5 mcg/kg/min to pump rate

Convert a weight-based order to mg/h, then to the mL/h you program (bag 400 mg in 250 mL).

| Keys | Display | What happens |
|---|---|---|
| `70` `ENTER` `5` `DRP` | `21` | Weight 70 kg, dose 5 mcg/kg/min, DRP: 21 mg/h. |
| `250` `ENTER` `400` `÷` | `0.625` | Bag volume ÷ bag drug = 0.625 mL per mg; 21 mg/h stays in Y. |
| `×` | `13.125` | 21 mg/h × 0.625 mL/mg = 13.125 mL/h to set on the pump. |

### IV pump rate for 1000 mL over 8 h

Set a primary infusion pump: volume divided by hours gives mL/h.

| Keys | Display | What happens |
|---|---|---|
| `1000` `ENTER` `8` `IV` | `125` | Volume 1000 mL, time 8 h, IV: 125 mL/h. |

### Gravity drip rate at 125 mL/h

With no pump, count drops: mL/h × drop factor ÷ 60 = drops per minute.

| Keys | Display | What happens |
|---|---|---|
| `125` `ENTER` `15` `gtt` | `31.25` | Rate 125 mL/h, set 15 gtt/mL, gtt: 31.25 drops/min. |

### Ideal and adjusted body weight

Obese patients are dosed on adjusted weight: IBW + 0.4 × (actual − IBW).

| Keys | Display | What happens |
|---|---|---|
| `175` **[f]** `IBW` | `70.464566929` | Height 175 cm, IBW (male): 70.46 kg. |
| `88` **[g]** `ABW` | `77.478740157` | Actual 88 kg with IBW in Y, ABW: 77.48 kg. |

### Maintenance fluid for an 18 kg child

The 4-2-1 rule gives hourly maintenance: 4/10 kg, then 2 mL/kg, then 1 mL/kg.

| Keys | Display | What happens |
|---|---|---|
| `18` **[g]** `421` | `56` | Weight 18 kg, 421: 40 + 2×8 = 56 mL/h. |

### Mean arterial pressure

MAP guides vasopressor titration (target usually 65 mmHg or higher).

| Keys | Display | What happens |
|---|---|---|
| `120` `ENTER` `80` **[f]** `MAP` | `93.333333333` | Systolic 120, diastolic 80, MAP: 93.33 mmHg. |

## Complete Function Reference

Every reachable operation on the SC-80 keypad (95 functions), grouped by category.

### Clinical

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `BSA` | **Body surface area** | Mosteller BSA m² = √(Y·X/3600), Y=height cm, X=weight kg; result in X, Y consumed | `175 ENTER 88 BSA → 2.06828` |
| `DRP` | **Vasoactive drip mg/h** | Y=weight kg, X=dose mcg/kg/min → Y·X·60/1000 mg/h; stack drops | `70 ENTER 5 DRP → 21` |
| `GFR` | **Creatinine clearance** | Cockcroft-Gault: Z=age, Y=weight kg, X=SCr mg/dL → mL/min (×0.85 if female profile) | `68 ENTER 88 ENTER 1.6 GFR → 55` |
| `PK` | **Half-life from k** | t½ = ln2 ÷ X (k per h → half-life h); X replaced. Workspace key PK | `0.1 PK → 6.93147` |
| **[f]** `PED` | **Pediatric dose (Clark)** | Y=child weight lb, X=adult dose → Y/150·X (profile BSA ratio used if a profile is set) | `75 ENTER 500 PED → 250` |
| **[g]** `PCO2` | **Winter's expected PCO2** | X=HCO3 mEq/L → 1.5·X + 8 expected PCO2 mmHg; X replaced | `24 PCO2 → 44` |
| `IV` | **IV pump rate** | Y=volume mL, X=time h → Y÷X mL/h; stack drops. No args opens the IV workspace | `1000 ENTER 8 IV → 125` |
| **[f]** `ALG` | **Alligation** | \|Y−X\|: difference between two strengths (parts for alligation); stack drops | `70 ENTER 20 ALG → 50` |
| **[g]** `IST` | **Isotonicity (NaCl req.)** | 0.9 − Y·X (NaCl % still needed); Y·X must be ≤ 0.9; stack drops | `0.5 ENTER 0.4 IST → 0.7` |
| `EOSM` | **Effective osmolality** | Y=Na mEq/L, X=glucose mg/dL → 2·Y + X/18 mOsm/kg | `140 ENTER 90 EOSM → 285` |
| **[f]** `FWD` | **Free water deficit** | Y=weight kg, X=serum Na (≥140) → 0.6·Y·(X/140−1) L (0.5 if female profile) | `70 ENTER 154 FWD → 4.2` |
| **[g]** `mg/h` | **Dose to mass rate (mg/h)** | Y·X÷60: scales a per-hour quantity Y by X to per-minute; stack drops | `120 ENTER 30 mg/h → 60` |
| `gtt` | **Drip rate (gtt/min)** | Y=mL/h, X=drop factor gtt/mL → Y·X/60 gtt/min; stack drops | `125 ENTER 15 gtt → 31.25` |
| **[f]** `GIR` | **Glucose infusion rate** | Y=rate mL/h, X=dextrose % → Y·X/6 (mg/min of dextrose); stack drops | `10 ENTER 12.5 GIR → 20.8333` |
| `A-a` | **A-a gradient** | Y=PaCO2, X=PaO2 → (150 − 1.25·Y) − X mmHg (room air); stack drops | `40 ENTER 90 A-a → 10` |
| **[f]** `VIL` | **Isotope decay** | Y=initial activity, X=elapsed h → Y·2^(−X/H); H register or 6 h default. Workspace key | `100 ENTER 6 VIL → 50` |
| **[g]** `Na⁺` | **Corrected sodium** | Y=Na, X=glucose mg/dL → Y + 0.016·(X−100); stack drops | `130 ENTER 600 Na⁺ → 138` |
| **[f]** `QTc` | **Corrected QT (Bazett)** | Y=QT ms, X=heart rate bpm (or RR s if ≤10) → QT/√RR; stack drops | `400 ENTER 75 QTc → 447.214` |
| **[g]** `BMI` | **BMI** | Y=height cm, X=weight kg → X/(Y/100)²; stack drops | `175 ENTER 88 BMI → 28.7347` |
| **[f]** `IBW` | **Ideal body weight** | X=height (cm if >100, else inches) → Devine 50 + 2.3·(in−60) kg (45.5 female); X replaced | `175 IBW → 70.4646` |
| **[g]** `ABW` | **Adjusted body weight** | Y=IBW, X=actual weight → Y + 0.4·(X−Y); stack drops | `70 ENTER 100 ABW → 82` |
| **[f]** `MAP` | **Mean arterial pressure** | Y=systolic, X=diastolic (Y>X) → X + (Y−X)/3; stack drops | `120 ENTER 80 MAP → 93.3333` |
| **[g]** `BRN` | **Parkland burn fluid** | Y=weight kg, X=%TBSA burned (≤100) → 4·Y·X mL in 24 h; stack drops | `70 ENTER 20 BRN → 5600` |
| **[f]** `O₂` | **O2 tank duration** | Y=tank psi (≥200), X=flow L/min → (Y−200)·0.28/X minutes; stack drops | `2000 ENTER 10 O₂ → 50.4` |
| **[g]** `FENa` | **FENa (Y÷X×100)** | Y÷X×100 percent (Y/X ratio as %); stack drops. Workspace key for FENa | `2 ENTER 50 FENa → 4` |
| **[g]** `VET` | **Veterinary energy (VET)** | X=weight kg → 70·kg^0.75 kcal/day; X replaced | `10 VET → 393.639` |
| `ICU` | **Cardiac output (ICU)** | Y=heart rate, X=stroke volume mL → Y·X/1000 L/min; stack drops | `75 ENTER 70 ICU → 5.25` |
| **[f]** `REE` | **Resting energy (REE)** | X=weight kg → 70·kg^0.75 kcal/day; X replaced | `20 REE → 662.019` |
| **[g]** `421` | **Holliday-Segar (4-2-1)** | X=weight kg → maintenance mL/h (4/2/1 per kg tiers); X replaced | `25 421 → 65` |

### Math

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `𝑥²` | **Square** | X² ; X replaced | `12 𝑥² → 144` |
| **[g]** `√𝑥` | **Square root** | √X ; X replaced | `144 √𝑥 → 12` |
| **[f]** `10ˣ` | **Ten to the X** | 10^X ; X replaced | `2 10ˣ → 100` |
| **[g]** `𝑒ˣ` | **e to the X** | e^X ; X replaced | `1 𝑒ˣ → 2.71828` |
| **[f]** `LN` | **Natural log** | ln X ; X replaced | `10 LN → 2.30259` |
| **[g]** `LOG` | **Common log** | log10 X ; X replaced | `1000 LOG → 3` |
| **[f]** `𝑦ˣ` | **Power** | Y^X ; stack drops | `2 ENTER 10 𝑦ˣ → 1024` |
| **[g]** `𝑥⁻¹` | **Reciprocal** | 1/X ; X replaced | `8 𝑥⁻¹ → 0.125` |

### Constants

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `BSA₀` | **Standard adult BSA** | Pushes 1.73 m², the standard adult body surface area | `BSA₀ → 1.73` |
| **[f]** `W₀` | **Standard adult weight** | Pushes 70 kg, the standard adult reference weight | `W₀ → 70` |
| **[g]** `Alb₀` | **Normal albumin** | Pushes 4.0 g/dL, the normal serum albumin reference | `Alb₀ → 4` |
| `kD` | **Dextrose kcal/g** | Pushes 3.4 kcal/g (dextrose caloric density) | `150 ENTER kD × → 510` |
| **[f]** `kAA` | **Amino acid kcal/g** | Pushes 4.0 kcal/g (amino acid caloric density) | `60 ENTER kAA × → 240` |
| **[g]** `kLip` | **Lipid kcal/g** | Pushes 9.0 kcal/g (lipid caloric density) | `30 ENTER kLip × → 270` |

### Memory

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `STO` | **Store** | STO then a register name/digit: copies X into that register; stack unchanged | `42 STO H RCL H → 42` |
| `RCL` | **Recall** | RCL then a register name/digit: pushes that register to X, lifting the stack | — |
| **[f]** `REGS` | **Registers** | Opens the register view/browser (R0-R9, variables) | — |

### Program

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[g]** `EQN` | **Equation menu** | Opens the equation workspace/ledger of domain equations with softkeys for variables | — |
| `XEQ` | **Execute** | XEQ: run a stored program or open the domain equation chooser | — |

### Mode

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `DISP` | **Display format** | Sets display precision & format: FIX (n decimals), SCI (scientific), ENG (×10³ⁿ), or ALL (full precision). FIX/SCI/ENG prompt for 0–9 digits. | — |
| **[f]** `MODES` | **Modes** | Opens the MODES menu (angle, base, display and similar settings) | — |
| **[g]** `FLAGS` | **Flags** | Opens the FLAGS menu (system flags such as stack depth) | — |
| **[g]** `OFF` | **Off** | Turns the calculator off | — |
| **[f]** `FDISP` | **Fraction display** | Opens fraction display options | — |
| **[g]** `/c` | **Fraction** | Switches to fraction display mode (a b/c) | — |

### Display

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `RND` | **Round** | Rounds the stored value in X to the precision set by DISP (e.g. in FIX 2, π becomes 3.14). | — |
| **[g]** `SHOW` | **Show** | Temporarily shows X at full precision | — |
| **[g]** `▦` | **Reference table** | Toggles the live reference ledger (▦) of constants and values | — |
| **[f]** `CLEAR` | **Clear** | Clears the stack/entry (f CLEAR); see manual | — |
| **[f]** `↑` | **Scroll up** | Scrolls the display/menu up | — |
| `C` | **Clear entry** | C: clears the current entry / X register; double-press clears more | — |
| **[f]** `↓` | **Scroll down** | Scrolls the display/menu down | — |

### Arithmetic

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[g]** `%` | **Percent** | Y·X/100; Y is kept in the stack (HP-style) | `200 ENTER 15 % → 30` |
| **[g]** `Δ%` | **Percent change** | (X−Y)/Y·100; stack drops | `80 ENTER 100 Δ% → 25` |
| `÷` | **Divide** | Y÷X; result in X, stack drops | `5 ENTER 4 ÷ → 1.25` |
| `×` | **Multiply** | Y×X; result in X, stack drops | `6 ENTER 7 × → 42` |
| `-` | **Subtract** | Y−X; result in X, stack drops | `5 ENTER 3 - → 2` |
| `+` | **Add** | Y+X; result in X, stack drops | `5 ENTER 3 + → 8` |

### Stack

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `ENTER` | **Enter** | Copies X into Y (stack lifts), terminates number entry | `5 ENTER 5 + → 10` |
| **[f]** `LAST𝑥` | **Last X** | Pushes the value X held before the last operation | `12 ENTER 4 ÷ LAST𝑥 → 4` |
| `𝑥⇄𝑦` | **Swap X,Y** | Exchanges X and Y | `2 ENTER 7 𝑥⇄𝑦 → 2` |
| **[f]** `R↓` | **Roll down** | Rotates the stack down: X←Y, Y←Z, Z←T, T←X | `1 ENTER 2 ENTER 3 ENTER 4 R↓ → 3` |
| **[g]** `R↑` | **Roll up** | Rotates the stack up: X←T, T←Z, Z←Y, Y←X | `1 ENTER 2 ENTER 3 ENTER 4 R↑ → 1` |
| `+/-` | **Change sign** | Negates X (or the exponent while typing) | `5 +/- → -5` |

### Entry

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `E` | **Enter exponent** | EEX: starts the power-of-ten exponent of the number being typed | `1.5 E 3 ENTER → 1500` |
| `<-` | **Backspace** | Deletes the last typed digit; if no entry in progress clears X | `123 <- → 12` |
| `.` | **Decimal point** | Inserts the decimal point in the number being typed | — |

### Conversion

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[g]** `▸tb` | **mL to tbsp** | X mL → X÷14.7868 tbsp | `30 ▸tb → 2.02884` |
| **[f]** `▸mEq` | **to mEq (×1)** | Engine: X → X unchanged (X≥0); mmol equals mEq for monovalent ions | `5 ▸mEq → 5` |
| **[g]** `▸mM` | **to mmol (×1000)** | Engine: X → X×1000 (e.g. mol to mmol); X≥0 | `2 ▸mM → 2000` |
| **[f]** `▸mg` | **mcg to mg** | X mcg → X÷1000 mg | `500 ▸mg → 0.5` |
| **[g]** `▸mcg` | **mg to mcg** | X mg → X×1000 mcg | `2 ▸mcg → 2000` |
| **[f]** `▸gr` | **mg to grains** | X mg → X÷64.79891 grains | `65 ▸gr → 1.0031` |
| **[g]** `▸mg` | **grains to mg** | X grains → X×64.79891 mg | `5 ▸mg → 323.995` |
| **[f]** `▸oz` | **mL to fl oz** | X mL → X÷29.5735 fl oz | `60 ▸oz → 2.02884` |
| **[g]** `▸mL` | **fl oz to mL** | X fl oz → X×29.5735 mL | `2 ▸mL → 59.1471` |
| **[f]** `▸tsp` | **mL to tsp** | X mL → X÷4.92892 tsp | `15 ▸tsp → 3.04326` |
| **[f]** `▸kg` | **lb to kg** | X lb → X×0.45359237 kg | `154 ▸kg → 69.8532` |
| **[g]** `▸lb` | **kg to lb** | X kg → X÷0.45359237 lb | `70 ▸lb → 154.324` |
| **[f]** `▸°C` | **°F to °C** | X °F → (X−32)×5/9 °C | `98.6 ▸°C → 37` |
| **[g]** `▸°F` | **°C to °F** | X °C → X×9/5+32 °F | `37 ▸°F → 98.6` |
| **[f]** `▸cm` | **in to cm** | X in → X×2.54 cm | `70 ▸cm → 177.8` |
| **[g]** `▸in` | **cm to in** | X cm → X÷2.54 in | `177.8 ▸in → 70` |
| **[g]** `▸l` | **gal to L** | X US gal → X×3.78541 L | `2 ▸l → 7.57082` |
| **[g]** `▸gal` | **L to gal** | X L → X÷3.78541 US gal | `4 ▸gal → 1.05669` |

### Help

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[f]** `?` | **Help / quiz** | Opens key help (?) | — |

## Companion App, Downloads & Support

- **iOS & Apple Watch App:** [Download StackCalc on the App Store ↗](https://apps.apple.com/app/id6801788040) — same RPN engine, softkeys, and tutorials in your pocket.
- **Printable Reference Insert:** [Download SC-80 One-Sheet Insert (PDF)](../downloads/sc80_reference_sheet_letter.pdf)
- **More Manuals & Downloads:** [Free PDF Downloads](../downloads.md)
- **Need help or replacement parts?** [Support & Contact](../support.md)
