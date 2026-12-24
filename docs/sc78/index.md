# StackCalc SC-78 — Culinary, Baking & Brewing RPN

**Commercial Baking & Craft Brewing** · *Commercial Kitchen & Brewing Formulae*

Welcome to the quick-start hub for your **StackCalc SC-78**. Every worked example and display value on this page is verified directly on the real `RPNCore` calculator engine.

[Try the Interactive App (iOS & Watch)](https://apps.apple.com/app/id6801788040){ .md-button .md-button--primary } [Download Printable One-Sheet (PDF)](../downloads/sc78_reference_sheet_letter.pdf){ .md-button }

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
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_pip.mp4">Download the SC-78 Print-in-Place assembly video (MP4)</a>.
</video>

### Option B: Wood Faceplate + TPU Membrane

*(Insert the TPU membrane straight into the wood faceplate **first**, then slide the combined unit into the chassis.)*

<video controls playsinline preload="metadata" poster="../assets/videos/stackcalc_assembly_wood_poster.jpg" style="width:100%;max-width:860px;border-radius:8px;border:1px solid #334155;">
  <source src="../assets/videos/stackcalc_assembly_wood.mp4" type="video/mp4">
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_wood.mp4">Download the SC-78 Wood + TPU assembly video (MP4)</a>.
</video>

## Never Used RPN? It Takes 30 Seconds

There is no **`=`** button and no parentheses. Type the numbers first, then the operation.

| Calculator | Keystrokes | Result |
|---|---|---|
| Standard | `( 2 + 3 ) × 4 =` | `20` |
| **StackCalc (RPN)** | `2` `ENTER` `3` `+` `4` `×` | **`20`** |

The **4-level stack** (`T`, `Z`, `Y`, `X`) holds your intermediate results on screen so you can see your work as you go.

## Built-in Guided Tutorials

Press **[↰]** + **[C]** (`?`) **twice** on your SC-78 to choose from **3 interactive lesson(s)**:

- DOUGH HYDRATION (RPN)
- BAKER'S %
- WATER TEMP (DDT)

## Worked Examples (Engine-Verified)

Try these common SC-78 workflows right out of the box. Every **Display** value is captured from the real calculator engine.

### Salt as a baker's percentage

Every formula is written relative to flour = 100%, so you check each ingredient as a percent of flour weight.

| Keys | Display | What happens |
|---|---|---|
| `1000` `ENTER` `20` | `20` | Flour 1000 g waits in Y; type the salt weight, 20 g. |
| `BK%` | `2` | BK%: salt is 2.0 % of flour weight. |

### Equilibrium brine salt weight

Find salt weight needed for a 2% equilibrium brine with 1,000 g total food + water.

| Keys | Display | What happens |
|---|---|---|
| `1000` `ENTER` `2` | `2` | Total mass 1000 g in Y, target 2 % in X. |
| **[↱]** `SAL` | `20.408163265` | ← SAL: S = (1000 × 2) ÷ (100 - 2) = 20.41 g salt. |

### Mixing water temperature for dough

Hit a desired dough temperature of 24 °C by adjusting the water for flour and room temperatures.

| Keys | Display | What happens |
|---|---|---|
| `24` `ENTER` `22` | `22` | Desired dough 24 °C in Y; average of flour 21 and room 23 °C = 22 in X. |
| `Tw` | `28` | Tw = 3×24 − 2×22: add water at 28 °C. |

### Alcohol by volume from gravity

Compare original and final gravity to report the strength of a finished beer.

| Keys | Display | What happens |
|---|---|---|
| `1.06` `ENTER` `1.012` | `1.012` | OG 1.060 in Y, FG 1.012 in X. |
| `ABV` | `6.3` | ABV = (OG − FG) × 131.25 = 6.3 %. |

### Mash strike water temperature

Heat strike water so the mash settles at 67 °C when the grain starts at 20 °C.

| Keys | Display | What happens |
|---|---|---|
| `67` `ENTER` `20` | `20` | Target mash 67 °C in Y, grain temperature 20 °C in X. |
| `MSH` | `73.266666667` | Strike water: 73.3 °C (at 1.5 qt/lb). |

### Molecular SO2 from free SO2 & pH

Check antimicrobial protection in wine: 30 ppm free SO2 at pH 3.5.

| Keys | Display | What happens |
|---|---|---|
| `30` `ENTER` `3.5` | `3.5` | Free SO2 (30 ppm) in Y, pH (3.5) in X. |
| **[↰]** `MSO2` | `0.6002655342` | Molecular SO2 = 0.600 mg/L (target ~0.8 mg/L). |

### Beer color (Morey SRM)

Estimate finished beer color from 3,300 MCU total malt color units in 310 gal (10 bbl).

| Keys | Display | What happens |
|---|---|---|
| `3300` `ENTER` `310` | `310` | Total MCU (3300) in Y, batch gal (310) in X. |
| **[↱]** `SRM` | `7.5570232994` | Morey SRM = 7.56 SRM (amber/pale ale). |

### Wort gravity from refractometer Brix

Convert a 12.0 °Brix refractometer reading directly to specific gravity (SG) on brew day.

| Keys | Display | What happens |
|---|---|---|
| `12` | `12` | Type the refractometer reading (12.0 °Brix). |
| **[↰]** `BRX` | `1.0483782422` | ← BRX converts 12.0 °Brix → 1.0484 SG. |

### Pearson square dairy/syrup blend

Blend 40% heavy cream with 0% skim milk to hit 10% fat.

| Keys | Display | What happens |
|---|---|---|
| `40` `ENTER` `0` `ENTER` `10` | `10` | Push high (40%), low (0%), target (10%). |
| **[↱]** `BLND` | `25` | → BLND: 25 % cream in X, 75 % skim in Y. |

## Complete Function Reference

Every reachable operation on the SC-78 keypad (95 functions), grouped by category.

### Baking

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `BK%` | **Baker's %** | Flour in Y, ingredient in X: X÷Y×100; logs it in the formula ledger. | `500 ENTER 35 BK% → 7` |
| `LEV` | **Levain/starter** | Y×X (e.g. flour × starter fraction); result in X, stack drops. | `500 ENTER 0.2 LEV → 100` |
| **[↰]** `PRF` | **Proof time** | Y÷X; result in X, stack drops (base time ÷ rate factor). | `90 ENTER 3 PRF → 30` |
| **[↱]** `LV%` | **Levain %** | Flour in Y, levain in X: X÷Y×100 (%). | `1000 ENTER 200 LV% → 20` |
| `PAN` | **Pan scale** | Y×X; result in X (recipe amount × pan-size factor). | `800 ENTER 1.5 PAN → 1200` |
| **[↰]** `SCL` | **Scale batch** | Y×X; with a BK% ledger, scales flour and every ledger row by X (or to target X). | `500 ENTER 3 SCL → 1500` |
| **[↱]** `HYD` | **Hydration** | Flour in Y, water in X: X÷Y×100 (%). | `500 ENTER 350 HYD → 70` |
| `Tw` | **Water temp (Tw)** | 3×Y−2×X; opens the DDT equation if X or Y is empty. Shows USE ICE if negative. | `26 ENTER 23 Tw → 32` |
| `ΣW` | **Total dough weight** | Pushes flour + all ledger ingredients (from BK%); otherwise acts as +. | `1000 ENTER 720 BK% ΣW → 1720` |
| **[↰]** `DIV` | **Portion divide** | Y÷X; total dough ÷ count (or ÷ unit mass), stack drops. | `2400 ENTER 8 DIV → 300` |
| **[↱]** `ΔHf` | **Ice latent heat ΔHf** | Pushes 80, the latent heat of fusion of ice in cal/g. | `ΔHf → 80` |

### Math

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `𝑥²` | **Square** | Replaces X with X². | `12 𝑥² → 144` |
| **[↱]** `√𝑥` | **Square root** | Replaces X with √X. | `144 √𝑥 → 12` |
| **[↰]** `𝑦ˣ` | **Power yˣ** | Y raised to the power X; result in X, stack drops. | `2 ENTER 10 𝑦ˣ → 1024` |
| **[↱]** `𝑥⁻¹` | **Reciprocal** | Replaces X with 1/X. | `8 𝑥⁻¹ → 0.125` |

### Brewing

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `kABV` | **ABV factor kABV** | Pushes 131.25, the ABV factor in ABV=(OG−FG)×131.25. | `kABV → 131.25` |
| **[↰]** `BRX` | **Refractometer Brix→SG** | Converts X °Brix to specific gravity (rational formula); replaces X. | `12 BRX → 1.04838` |
| **[↱]** `SGΔ` | **Hydrometer correction (°F)** | Y×poly(X)/poly(60): SG in Y read at X °F corrected to 60 °F. | `1.05 ENTER 80 SGΔ → 1.05245` |
| `C₁V₁` | **C₁V₁ dilution** | Y÷X; with Z: Z×Y÷X (C1·V1÷C2 = V2). Opens equation if empty. | `10 ENTER 2 ENTER 4 C₁V₁ → 5` |
| **[↰]** `MSO2` | **Molecular SO₂** | Y÷(1+10^(X−1.81)): free SO₂ in Y at pH X gives molecular SO₂. | `30 ENTER 3.5 MSO2 → 0.600266` |
| `ABV` | **ABV** | (Y−X)×131.25: Y=OG, X=FG gives alcohol % by volume. | `1.06 ENTER 1.01 ABV → 6.5625` |
| **[↰]** `CHP` | **Chaptalization** | (Y−X)×1000: gravity points between Y (target) and X (current). | `1.075 ENTER 1.06 CHP → 15` |
| **[↱]** `SRM` | **Beer color SRM** | 1.4922×(Y÷X)^0.6859: Y=Σ(lb×°L), X=gallons (Morey). | `3300 ENTER 310 SRM → 7.55702` |
| `MSH` | **Mash strike temp** | Y+(0.2/1.5)(Y−X): Y=rest temp, X=grain temp (1.5 qt/lb). | `66.5 ENTER 19 MSH → 72.8333` |
| **[↰]** `SPG` | **Sparge/boil volume** | Y×X; result in X (volume × factor). | `6.5 ENTER 1.1 SPG → 7.15` |
| `IBU` | **IBU** | Y×X×0.25×74.89÷5: Y=hop oz, X=alpha %, 0.25 utilization, 5 gal. | `1.75 ENTER 10.5 IBU → 68.8052` |
| **[↰]** `ACD` | **Acid adjust** | Y×X; result in X (volume × dose rate). | `20 ENTER 0.5 ACD → 10` |
| **[↱]** `SGT` | **Hydrometer correction (°C)** | Y+0.0013×(X−20)/10: SG in Y read at X °C. | `1.045 ENTER 65 SGT → 1.05085` |

### Culinary

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `F0` | **F0 lethality** | Y×10^((X−121.1)/10): F0 equivalent minutes at X °C for Y minutes. | `5 ENTER 131.1 F0 → 50` |
| **[↰]** `MAC` | **Macros** | Y×X; grams × kcal/g (Atwater factors) for energy. | `30 ENTER 4 MAC → 120` |
| **[↱]** `CST` | **Plate cost %** | Y÷X×100: cost in Y, menu price in X gives food-cost %. | `3.5 ENTER 14 CST → 25` |
| **[↱]** `PU` | **Pasteurization units** | Y×1.393^(X−60): minutes Y at X °C as PU. | `30 ENTER 65 PU → 157.354` |
| **[↰]** `BLOM` | **Bloom scaling** | Y×√X (two values); with Z: Z×√(Y/X). | `4 ENTER 9 BLOM → 12` |
| **[↱]** `PRC` | **Menu price** | Y÷(X/100): cost in Y, target food-cost % in X gives price. | `3.5 ENTER 25 PRC → 14` |
| **[↱]** `Aw` | **Water activity** | aw = X÷100 for X = equilibrium relative humidity %. | `85 Aw → 0.85` |
| **[↰]** `SAL` | **Brine %** | Salt in X, water in Y: X÷(Y+X)×100 (%). | `1000 ENTER 50 SAL → 4.7619` |
| **[↱]** `SV` | **Sous-vide time** | Y×X²; coefficient × thickness squared (heat penetration). | `2 ENTER 3 SV → 18` |
| **[↱]** `SYR` | **Syrup Brix** | Sugar in X, water in Y: X÷(Y+X)×100 (%). | `500 ENTER 500 SYR → 50` |

### Memory

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `STO` | **Store** | Prompts for a register letter and stores X there. | `42 STO alpha H 7 RCL alpha H → 42` |
| `RCL` | **Recall** | Prompts for a register letter and pushes its value onto the stack. | — |

### Workspace

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `EQN` | **EQN** | Opens the equation workspace to enter/solve stored equations. | — |
| **[↰]** `DISP` | **DISP** | Sets display precision & format: FIX (n decimals), SCI (scientific), ENG (×10³ⁿ), or ALL (full precision). FIX/SCI/ENG prompt for 0–9 digits. | — |
| **[↰]** `MODES` | **MODES** | Opens the Modes menu (angle/number/display modes) on the softkeys. | — |
| **[↱]** `▦` | **Ledger ▦** | Toggles the lookup table view (e.g. the BK% recipe ledger). | — |
| **[↰]** `CLEAR` | **CLEAR** | Opens the CLEAR menu on the softkeys (clear stack, registers, etc.). | — |
| **[↱]** `FLAGS` | **FLAGS** | Opens the Flags menu to view and toggle user/system flags. | — |
| **[↰]** `REGS` | **REGS** | Opens the register viewer listing stored register values. | — |
| **[↰]** `FDISP` | **FDISP** | Opens the fraction display settings (denominator limits) and enters fraction mode. | — |
| **[↱]** `/c` | **Fraction /c** | Switches to fraction display; X is shown as a fraction (denominators up to 4095). | — |

### Stack

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `RND` | **Round** | Rounds the stored value in X to the precision set by DISP (e.g. in FIX 2, π becomes 3.14). | `1 ENTER 3 ÷ RND → 0.3333` |
| `ENTER` | **Enter** | Copies X up into Y (lifts the stack); ends digit entry. | `7 ENTER × → 49` |
| **[↰]** `LAST𝑥` | **Last X** | Pushes the value X held before the last operation onto the stack. | `12 ENTER 4 ÷ LAST𝑥 → 4` |
| `𝑥⇄𝑦` | **Swap X⇄Y** | Exchanges X and Y; the rest of the stack is unchanged. | `10 ENTER 4 𝑥⇄𝑦 → 10` |
| **[↰]** `R↓` | **Roll down (R↓)** | Rotates the stack down: X←Y, Y←Z, Z←T, old X wraps to the top. | `1 ENTER 2 ENTER 3 ENTER 4 R↓ → 3` |
| **[↱]** `R↑` | **Roll up (R↑)** | Rotates the stack up: X→Y, Y→Z, Z→T, old top wraps into X. | `1 ENTER 2 ENTER 3 ENTER 4 R↑ → 1` |
| `+/-` | **Change sign** | Negates X (or the exponent while typing one). | `5 +/- ENTER → -5` |

### Coffee

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `EXT%` | **Extraction yield** | Y×X÷18 (brew weight × TDS% ÷ 18 g dose); with Z: Z×Y÷X. | `36 ENTER 9 EXT% → 18` |
| **[↰]** `DTR` | **Development time ratio** | X÷Y×100 (%): development time as a percent of total roast time. | `600 ENTER 90 DTR → 15` |
| **[↱]** `TDS` | **TDS extraction** | Y×X÷18: beverage weight × TDS% ÷ 18 g dose = extraction %. | `40 ENTER 8.1 TDS → 18` |

### Display

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `SHOW` | **SHOW** | Temporarily shows X in full precision. | — |
| **[↰]** `↑` | **Scroll up (↑)** | Scrolls the active menu or view up one item. | — |
| **[↰]** `?` | **? Quiz** | Quiz/help key; quiz modes belong to the SC-6 and have no calculator effect here. | — |
| **[↱]** `a:b` | **Ratio a:b** | Y:X as a ratio; X becomes Y÷X and is shown as a:b, stack drops. | `3 ENTER 2 a:b → 1.5` |
| **[↰]** `↓` | **Scroll down (↓)** | Scrolls the active menu or view down one item. | — |

### Entry

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `E` | **Exponent entry (E)** | Starts entering a power-of-ten exponent for the number being typed. | `1.5 E 3 ENTER → 1500` |
| `<-` | **Backspace** | Deletes the last typed digit; with no entry in progress it clears X. | `125 <- ENTER → 12` |
| `C` | **Clear (C)** | Clears the entry/X register (stack and memories are kept). | — |
| `.` | **Decimal point** | Inserts a decimal point in the number being typed. | `3 . 5 ENTER → 3.5` |

### Program

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `XEQ` | **XEQ** | Opens the program/label menu to execute a stored program by label. | — |

### Conversion

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `▸Brx` | **SG→Brix** | Converts specific gravity X (0.9–2) to °Brix (cubic). | `1.05 ▸Brx → 12.387` |
| **[↱]** `▸SG` | **Brix→SG** | Converts °Brix X (0–100) to specific gravity. | `12 ▸SG → 1.04838` |
| **[↰]** `▸°P` | **SG→°Plato** | Converts specific gravity X (0.9–2) to °Plato (cubic). | `1.05 ▸°P → 12.3876` |
| **[↱]** `▸PRF` | **ABV→proof** | Replaces X (ABV %) with 2×X. | `40 ▸PRF → 80` |
| **[↰]** `▸tb` | **tsp→tbsp** | Converts teaspoons X to tablespoons (÷3). | `6 ▸tb → 2` |
| **[↱]** `▸tsp` | **tbsp→tsp** | Converts tablespoons X to teaspoons (×3). | `2 ▸tsp → 6` |
| **[↰]** `▸cup` | **mL→cup** | Converts mL X to US cups (÷236.588); snaps to nearest measuring-cup fraction. | `473.176473 ▸cup → 2` |
| **[↱]** `▸pt` | **mL→pint** | Converts milliliters X to US pints (÷473.176). | `946.352946 ▸pt → 2` |
| **[↰]** `▸mL` | **fl oz→mL** | Converts US fluid ounces X to milliliters (×29.5735). | `8 ▸mL → 236.588` |
| **[↱]** `▸fl` | **mL→fl oz** | Converts milliliters X to US fluid ounces (÷29.5735). | `250 ▸fl → 8.45351` |
| **[↰]** `▸tsp` | **mL→tsp** | Converts mL X to teaspoons (÷4.92892); snaps to nearest measuring-spoon fraction. | `24.6446 ▸tsp → 5` |
| **[↰]** `▸kg` | **lb→kg** | Converts pounds X to kilograms (×0.45359237). | `10 ▸kg → 4.53592` |
| **[↱]** `▸lb` | **kg→lb** | Converts kilograms X to pounds (÷0.45359237). | `2 ▸lb → 4.40925` |
| **[↰]** `▸°C` | **°F→°C** | Converts °F X to °C: (X−32)×5/9. | `212 ▸°C → 100` |
| **[↱]** `▸°F` | **°C→°F** | Converts °C X to °F: X×9/5+32. | `100 ▸°F → 212` |
| **[↰]** `▸g` | **oz→g** | Converts ounces X to grams (×28.34952). | `2 ▸g → 56.699` |
| **[↱]** `▸oz` | **g→oz** | Converts grams X to ounces (÷28.34952). | `100 ▸oz → 3.5274` |
| **[↱]** `▸l` | **gal→L** | Converts US gallons X to liters (×3.785412). | `5 ▸l → 18.9271` |
| **[↱]** `▸gal` | **L→gal** | Converts liters X to US gallons (÷3.785412). | `10 ▸gal → 2.64172` |

### Arithmetic

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `÷` | **Divide** | Y÷X; result in X, stack drops. | `5 ENTER 3 ÷ → 1.66667` |
| `×` | **Multiply** | Y×X; result in X, stack drops. | `6 ENTER 7 × → 42` |
| `-` | **Subtract** | Y−X; result in X, stack drops. | `10 ENTER 4 - → 6` |
| `%` | **Percent** | X% of Y; result in X, Y is kept. | `200 ENTER 15 % → 30` |
| **[↰]** `Δ%` | **Percent change** | Percent change from Y to X: (X−Y)/Y×100; Y is kept. | `80 ENTER 100 Δ% → 25` |
| `+` | **Add** | Y+X; result in X, stack drops. | `2 ENTER 3 + → 5` |

### System

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `OFF` | **OFF** | Powers the calculator off. | — |

## Companion App, Firmware & Support

- **iOS & Apple Watch App:** [Download StackCalc on the App Store ↗](https://apps.apple.com/app/id6801788040) — same RPN engine, softkeys, and tutorials in your pocket.
- **Printable Reference Insert:** [Download SC-78 One-Sheet Insert (PDF)](../downloads/sc78_reference_sheet_letter.pdf)
- **Firmware Updates (`.uf2`):** [How to Flash New V2 Firmware](../firmware.md) · [Firmware Directory on GitHub ↗](https://github.com/abagher2/stackcalc/tree/main/firmware)
- **More Manuals & Downloads:** [Free PDF Downloads](../downloads.md)
- **Need help or replacement parts?** [Support & Contact](../support.md)
