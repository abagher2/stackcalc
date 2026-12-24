# StackCalc SC-50 — RF, Microwave & Antenna RPN

**RF Link Budget, Smith Chart & VSWR** · *IEEE Microwave / FCC GROL Formulae*

Welcome to the quick-start hub for your **StackCalc SC-50**. Every worked example and display value on this page is verified directly on the real `RPNCore` calculator engine.

[Try the Interactive App (iOS & Watch)](https://apps.apple.com/app/id6801788040){ .md-button .md-button--primary } [Download Printable One-Sheet (PDF)](../downloads/sc50_reference_sheet_letter.pdf){ .md-button }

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
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_pip.mp4">Download the SC-50 Print-in-Place assembly video (MP4)</a>.
</video>

### Option B: Wood Faceplate + TPU Membrane

*(Insert the TPU membrane straight into the wood faceplate **first**, then slide the combined unit into the chassis.)*

<video controls playsinline preload="metadata" poster="../assets/videos/stackcalc_assembly_wood_poster.jpg" style="width:100%;max-width:860px;border-radius:8px;border:1px solid #334155;">
  <source src="../assets/videos/stackcalc_assembly_wood.mp4" type="video/mp4">
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_wood.mp4">Download the SC-50 Wood + TPU assembly video (MP4)</a>.
</video>

## Never Used RPN? It Takes 30 Seconds

There is no **`=`** button and no parentheses. Type the numbers first, then the operation.

| Calculator | Keystrokes | Result |
|---|---|---|
| Standard | `( 2 + 3 ) × 4 =` | `20` |
| **StackCalc (RPN)** | `2` `ENTER` `3` `+` `4` `×` | **`20`** |

The **4-level stack** (`T`, `Z`, `Y`, `X`) holds your intermediate results on screen so you can see your work as you go.

## Built-in Guided Tutorials

Press **[↰]** + **[C]** (`?`) **twice** on your SC-50 to choose from **3 interactive lesson(s)**:

- RF LINK GAIN (RPN)
- RF LINK BUDGET
- FREE-SPACE LOSS (FSL)

## Worked Examples (Engine-Verified)

Try these common SC-50 workflows right out of the box. Every **Display** value is captured from the real calculator engine.

### Free-space path loss, 1 km at 2400 MHz

A link budget starts with how much a Wi-Fi/ISM hop loses in free space before antenna gains.

| Keys | Display | What happens |
|---|---|---|
| `FSL` | `0` | Open the FSL workspace. Softkeys: L = loss (dB), D = km, F = MHz. |
| `1` **[D]** `2400` **[F]** | `2,400` | Store D = 1 km and F = 2400 MHz. |
| `XEQ` | `100.04422483` | XEQ solves for L: about 100.04 dB of path loss. |

### 2.4 GHz microstrip patch (L, W)

Size a 2.4 GHz rectangular patch on 1.6 mm FR-4 (εr = 4.4).

| Keys | Display | What happens |
|---|---|---|
| `1.6` `ENTER` `4.4` `ENTER` `2400` | `2,400` | Push h=1.6 mm, εr=4.4, f=2400 MHz. |
| **[↰]** `PTCH` | `29.421593084` | ← PTCH gives L ≈ 29.4 mm in X (W ≈ 38.0 mm in Y). |

### VSWR from reflection coefficient 0.5

Judge how badly an antenna is mismatched: a reflection of 0.5 means a high standing-wave ratio.

| Keys | Display | What happens |
|---|---|---|
| `0.5` **[↰]** `SWR` | `3` | SWR = (1+\|Γ\|)/(1-\|Γ\|) = 3.0 (3:1). |

### 100 mW transmitter in dBm

Datasheets and link budgets use dBm, so convert a transmitter's milliwatts first.

| Keys | Display | What happens |
|---|---|---|
| `100` **[↰]** `▸dBm` | `20` | 10 log10(100 mW) = 20 dBm. |

### 30 dBm back to milliwatts

Turn a dBm figure from a spec sheet into real power to size a PA or attenuator.

| Keys | Display | What happens |
|---|---|---|
| `30` **[↱]** `▸mW` | `1,000` | 10^(30/10) = 1000 mW (1 W). |

### Receiver MDS & thermal noise floor

Find minimum detectable signal for a 1 MHz receiver with 4 dB noise figure.

| Keys | Display | What happens |
|---|---|---|
| `1000000` `ENTER` `4` | `4` | Push 1,000,000 Hz BW in Y, 4 dB NF in X. |
| **[↱]** `MDS` | `-110` | ← MDS = -174 + 10·log(BW) + NF = -110 dBm. |

### Quarter-wave matching section, 50 to 200 Ω

A λ/4 line of the right impedance matches two different resistive impedances.

| Keys | Display | What happens |
|---|---|---|
| `50` `ENTER` `200` | `200` | Source 50 Ω in Y, load 200 Ω in X. |
| **[↱]** `Zqtr` | `100` | Z0 = √(50 × 200) = 100 Ω for the λ/4 section. |

### Wavelength at 146 MHz

Cut a quarter-wave whip or dipole by first finding the free-space wavelength.

| Keys | Display | What happens |
|---|---|---|
| `146` **[↰]** `λ/L` | `2.053373` | 299.792458 / 146 MHz = 2.053 m. |

### Complex impedance 75 + j25 Ω → VSWR

In Native Complex Stack mode (CMPLX), every stack level holds R + jX and top softkeys give Γ, SWR, and RL.

| Keys | Display | What happens |
|---|---|---|
| **[↰]** `CMPLX` `75` `ENTER` `25` **[jX]** `+` | `75 + 25i` | CMPLX opens [Γ] [Z←Γ] [jX] [SWR] [RL] [Z0]. 75 ENTER 25 jX + puts 75 + j25 in X. |
| **[SWR]** | `1.7675918792` | SWR softkey computes VSWR = 1.766 directly from complex Z (Z0 = 50 Ω). |

## Complete Function Reference

Every reachable operation on the SC-50 keypad (95 functions), grouped by category.

### Arithmetic

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `√𝑥` | **Square root** | Square root of X; replaces X. | `144 √ → 12` |
| **[↰]** `𝑥²` | **Square** | X squared; replaces X. | `12 x² → 144` |
| **[↰]** `10ˣ` | **10 to the x** | 10ˣ of X; replaces X. | `3 10ˣ → 1000` |
| **[↱]** `𝑒ˣ` | **e to the x** | eˣ of X; replaces X. | `1 eˣ → 2.71828` |
| **[↰]** `𝑦ˣ` | **Power** | Y raised to the power X; result in X, stack drops. | `2 ENTER 10 yˣ → 1024` |
| **[↱]** `𝑥⁻¹` | **Reciprocal** | 1÷X; replaces X. | `8 1/x → 0.125` |
| `LN` | **Natural log** | Natural logarithm of X (X>0); replaces X. | `100 LN → 4.60517` |
| **[↰]** `LOG` | **Base-10 log** | Base-10 logarithm of X (X>0); replaces X. | `1000 LOG → 3` |
| **[↰]** `𝑥∥𝑦` | **Parallel** | Y·X÷(Y+X), parallel combination; result in X, stack drops. | `100 ENTER 100 x∥y → 50` |
| **[↱]** `%` | **Percent** | X% of Y; result in X, Y kept. | `200 ENTER 15 % → 30` |
| **[↱]** `Δ%` | **Percent change** | Percent change from Y to X; result in X. | `80 ENTER 100 Δ% → 25` |
| `+/-` | **Change sign** | Negates X. | `5 +/- → -5` |
| `÷` | **Divide** | Y÷X; result in X, stack drops. | `1 ENTER 8 ÷ → 0.125` |
| `×` | **Multiply** | Y×X; result in X, stack drops. | `6 ENTER 7 × → 42` |
| `-` | **Subtract** | Y−X; result in X, stack drops. | `7 ENTER 3 − → 4` |
| `+` | **Add** | Y+X; result in X, stack drops. | `5 ENTER 3 + → 8` |

### RF

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `TLN` | **Line impedance** | Z₀=√(Y·X); Y,X impedances (or L′,C′). Result in X, stack drops. | `50 ENTER 112.5 TLN → 75` |
| `SWR` | **VSWR** | VSWR=(1+\|Γ\|)/(1−\|Γ\|) from reflection coefficient in X (0…1). Replaces X. | `0.5 SWR → 3` |
| `FSL` | **Free-space path loss** | 20log(Y)+20log(X)+32.44 dB; Y=km, X=MHz. Result in X, stack drops. | `1 ENTER 2400 FSL → 100.04 dB` |
| **[↰]** `LNK` | **Link budget** | Z+Y−X (Tx dBm + gain dB − loss dB) = received dBm; stack drops 2. | `10 ENTER 12 ENTER 80 LNK → -58` |
| **[↱]** `dBc` | **Phase noise dBc** | Y − 10·log10(X); level less noise-bandwidth term. Result in X, stack drops. | `-80 ENTER 100 dBc → -100` |
| `Γ` | **L-match Q / Smith** | Q=√(Rhigh/Rlow−1) for Y,X real; result in X, stack drops. Complex mode: matching of load. | `50 ENTER 20 Γ → 1.2247` |
| `NF` | **Cascaded noise figure** | Friis: Z+(Y−1)/X (Z=F1,Y=F2 ratios,X=G1). Result in X, stack drops 2. | `2 ENTER 3 ENTER 10 NF → 2.2` |
| **[↰]** `XLC` | **Reactance 2π·f·L** | 2π·Y·X (X_L=2πfL); result in X, stack drops. | `100 ENTER 2 XLC → 1256.64` |
| **[↱]** `EIA` | **EIA code value** | 3/4-digit EIA code (e.g. 472) to value mantissa×10^digit; else Y×10^X. | `472 EIA → 4700` |
| **[↱]** `COX` | **Coax loss scaling** | Y×√X (loss scales with √frequency); result in X, stack drops. | `0.5 ENTER 100 COX → 5` |
| `dBm` | **Power to dBm** | 10·log10(X); mW to dBm. Replaces X. | `100 dBm → 20` |
| **[↰]** `IP3` | **Cascaded IIP3** | Y·X÷(Y+X); result in X, stack drops. | `100 ENTER 100 IP3 → 50` |
| **[↱]** `SFDR` | **SFDR** | ⅔·(Y−X) (Y=IIP3, X=noise floor, dBm); stack drops. | `10 ENTER -80 SFDR → 60` |
| **[↱]** `Z₀` | **Reference Z₀** | Pushes the reference impedance Z₀ (50 Ω). | `Z₀ → 50` |
| **[↱]** `C/B` | **Shannon capacity** | Y·log2(1+X); Y=bandwidth, X=linear SNR. Result in X, stack drops. | `3000 ENTER 255 C/B → 24000` |
| **[↰]** `f₀` | **LC resonance** | 1÷(2π√(Y·X)) with Y=L (H), X=C (F). Result in X, stack drops. | `0.000001 ENTER 0.000000001 f₀ → 5.033 MHz` |
| **[↰]** `PAD` | **Attenuator pad** | 50·(k−1)/(k+1), k=10^(X/20), for X dB. Replaces X. | `6 PAD → 16.614 Ω` |
| **[↱]** `fc` | **RC cutoff** | 1÷(2π·Y·X), fc of an RC filter; result in X, stack drops. | `1000 ENTER 0.000001 fc → 159.15 Hz` |
| **[↰]** `RCS` | **Radar range falloff** | Y÷X⁴ (return falls with range⁴); result in X, stack drops. | `81 ENTER 3 RCS → 1` |
| **[↱]** `Δf` | **Doppler shift** | Y=freq (MHz), X=speed m/s: X=one-way shift Hz, Y=two-way (radar). | `2400 ENTER 30 Δf → 240.17 Hz (Y: 480.33)` |
| **[↱]** `Zqtr` | **Quarter-wave Z₀** | √(Y·X) for a λ/4 matching section; result in X, stack drops. | `50 ENTER 200 Zqtr → 100` |
| **[↱]** `Pₙ` | **Thermal noise floor** | −174+10·log10(X) dBm; X = bandwidth in Hz. Replaces X. | `3000 Pn → -139.23` |
| **[↰]** `λ/L` | **Wavelength** | 299.792458÷X (X in MHz) = λ in metres. Replaces X. | `146 λ/L → 2.0534 m` |
| **[↱]** `F₁` | **Fresnel radius** | 17.32·√(Y/(4X)) m; Y=distance km, X=GHz. Result in X, stack drops. | `16 ENTER 2 F₁ → 24.49 m` |

### RF / dB

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `dB` | **dB prefix** | Press before + − ÷ to combine dB levels as powers: + sums, − subtracts, ÷ averages. | `10 ENTER 10 dB + → 13.01` |
| **[↰]** `▸dB` | **Ratio to dB (20 log)** | 20·log10(X); amplitude (voltage) ratio to dB. Replaces X. | `10 ▸dB → 20` |
| **[↱]** `▸Lin` | **dB to ratio (20 log)** | 10^(X/20); dB to amplitude (voltage) ratio. Replaces X. | `20 ▸Lin → 10` |
| **[↰]** `▸dBm` | **mW to dBm** | 10·log10(X); milliwatts to dBm. Replaces X. | `100 ▸dBm → 20` |
| **[↱]** `▸mW` | **dBm to mW** | 10^(X/10); dBm to milliwatts. Replaces X. | `20 ▸mW → 100` |
| **[↰]** `▸dBW` | **W to dBW** | 10·log10(X); watts to dBW. Replaces X. | `100 ▸dBW → 20` |
| **[↱]** `▸W` | **dBW to W** | 10^(X/10); dBW to watts. Replaces X. | `30 ▸W → 1000` |

### Memory

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `STO` | **Store** | Stores X in the register/variable named next (letter or number). | `42 STO H … RCL H → 42` |
| `RCL` | **Recall** | Pushes the named register/variable onto the stack. | — |
| **[↰]** `REGS` | **Registers** | Opens the register view to browse stored values. | — |

### Solver

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `EQN` | **Equation list** | Opens the equation list/workspace. | — |
| **[↰]** `FN=` | **Function/equation** | Opens the function-equation menu. | — |
| **[↱]** `SOLVE` | **Solve** | Solves the open equation for the chosen variable. | — |

### Display

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `DISP` | **Display menu** | Sets display precision & format: FIX (n decimals), SCI (scientific), ENG (×10³ⁿ), or ALL (full precision). FIX/SCI/ENG prompt for 0–9 digits. | — |
| **[↰]** `RND` | **Round** | Rounds the stored value in X to the precision set by DISP (e.g. in FIX 2, π becomes 3.14). | — |
| **[↱]** `SHOW` | **Show** | Shows full-precision value of X while held. | — |
| **[↰]** `↑` | **Scroll up** | Scrolls the display/menu up. | — |
| **[↰]** `FDISP` | **Format display** | Opens the number-format display menu. | — |
| **[↱]** `/c` | **Fraction mode** | Toggles fraction display. | — |
| **[↰]** `↓` | **Scroll down** | Scrolls the display/menu down. | — |

### Trig

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `SIN` | **Sine** | Sine of X (angle mode); replaces X. | `30 SIN → 0.5` |
| **[↰]** `ASIN` | **Arcsine** | Inverse sine of X (−1…1), in angle mode; replaces X. | `0.5 ASIN → 30` |
| `COS` | **Cosine** | Cosine of X (angle mode); replaces X. | `60 COS → 0.5` |
| **[↰]** `ACOS` | **Arccosine** | Inverse cosine of X (−1…1), in angle mode; replaces X. | `0.5 ACOS → 60` |
| `TAN` | **Tangent** | Tangent of X (angle mode); replaces X. | `45 TAN → 1` |
| **[↰]** `ATAN` | **Arctangent** | Inverse tangent of X, in angle mode; replaces X. | `1 ATAN → 45` |

### Constants

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `π` | **Pi** | Pushes π (3.14159…) onto the stack. | `π → 3.14159` |
| **[↱]** `T₀` | **T₀ (290 K)** | Pushes the IEEE reference noise temperature 290 K. | `T₀ → 290` |
| **[↰]** `kB` | **Boltzmann k** | Pushes Boltzmann constant 1.380649×10⁻²³ J/K. | `kB → 1.380649E-23` |
| **[↱]** `c` | **Speed of light** | Pushes c = 299 792 458 m/s. | `c → 299792458` |

### Stack

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `ENTER` | **Enter** | Copies X up, separating numbers; next entry replaces X. | `5 ENTER 3 + → 8` |
| **[↰]** `LAST𝑥` | **Last X** | Recalls X as it was before the last operation. | `6 ENTER 3 ÷ LASTx → 3` |
| `𝑥⇄𝑦` | **Swap X↔Y** | Exchanges X and Y. | `2 ENTER 5 x⇄y → 2` |
| **[↰]** `R↓` | **Roll down** | Rotates stack down: Y→X, X goes to top. | `1 ENTER 2 ENTER 3 R↓ → 2` |
| **[↱]** `R↑` | **Roll up** | Rotates stack up: X→Y, top goes to X. | `1 E 2 E 3 E 4 R↑ → 1` |

### Modes

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `MODES` | **Modes menu** | Opens the MODES menu (angle mode and system options). | — |
| **[↱]** `FLAGS` | **Flags** | Opens the flags menu. | — |
| `CMPLX` | **Complex mode** | Toggles native complex RF mode (R+jX); activates its Γ/Z←Γ/jX/SWR/RL/Z₀ softkeys. | — |

### Reference

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `▦` | **Reference ledger** | Toggles the domain reference ledger (▦): Smith/Friis cascade data. | — |

### Edit

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `E` | **Enter exponent** | Starts exponent entry: digits after E are power of ten. | — |
| `<-` | **Backspace** | Deletes last typed digit; if not typing, clears X. | — |
| **[↰]** `CLEAR` | **Clear menu** | Opens the CLEAR menu (stack, registers, statistics, etc.). | — |
| `C` | **Clear / C** | Clears X or an error; clears the entry in progress. | — |
| `.` | **Decimal point** | Decimal point in number entry. | — |

### Program

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `XEQ` | **Execute** | Executes a named program/equation or solves open RF workspace for its target variable. | — |

### Conversion

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `▸km` | **Miles to km** | Converts X from miles to kilometres (×1.609344). | `10 ▸km → 16.0934` |
| **[↱]** `▸mi` | **Km to miles** | Converts X from kilometres to miles (÷1.609344). | `10 ▸mi → 6.2137` |
| **[↰]** `▸θ,r` | **Rectangular to polar** | Rectangular (Y,X) to polar: X=magnitude r, Y=angle θ. | `3 ENTER 4 ▸θ,r → 5 (Y = 36.87°)` |
| **[↱]** `▸y,x` | **Polar to rectangular** | Polar (Y=θ, X=r) to rectangular: X=x, Y=y. | `30 ENTER 10 ▸y,x → 8.660` |
| **[↰]** `▸DEG` | **Radians to degrees** | Converts X from radians to degrees (×180/π). | `π ▸DEG → 180` |
| **[↱]** `▸RAD` | **Degrees to radians** | Converts X from degrees to radians (×π/180). | `180 ▸RAD → 3.14159` |
| **[↰]** `▸cm` | **Inches to cm** | Converts X from inches to centimetres (×2.54). | `10 ▸cm → 25.4` |
| **[↱]** `▸in` | **Cm to inches** | Converts X from centimetres to inches (÷2.54). | `25.4 ▸in → 10` |

### Help

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `?` | **Quiz** | Starts the built-in quiz/help. | — |

### Power

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `OFF` | **Off** | Powers the calculator off. | — |

## Companion App, Firmware & Support

- **iOS & Apple Watch App:** [Download StackCalc on the App Store ↗](https://apps.apple.com/app/id6801788040) — same RPN engine, softkeys, and tutorials in your pocket.
- **Printable Reference Insert:** [Download SC-50 One-Sheet Insert (PDF)](../downloads/sc50_reference_sheet_letter.pdf)
- **Firmware Updates (`.uf2`):** [How to Flash New V2 Firmware](../firmware.md) · [Firmware Directory on GitHub ↗](https://github.com/abagher2/stackcalc/tree/main/firmware)
- **More Manuals & Downloads:** [Free PDF Downloads](../downloads.md)
- **Need help or replacement parts?** [Support & Contact](../support.md)
