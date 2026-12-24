# StackCalc SC-24 — Cinema, Broadcast & Audio RPN

**Cinematography, Post & Acoustic SPL** · *SMPTE / EBU / AES Standard Timings*

Welcome to the quick-start hub for your **StackCalc SC-24**. Every worked example and display value on this page is verified directly on the real `RPNCore` calculator engine.

[Try the Interactive App (iOS & Watch)](https://apps.apple.com/app/id6801788040){ .md-button .md-button--primary } [Download Printable One-Sheet (PDF)](../downloads/sc24_reference_sheet_letter.pdf){ .md-button }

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
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_pip.mp4">Download the SC-24 Print-in-Place assembly video (MP4)</a>.
</video>

### Option B: Wood Faceplate + TPU Membrane

*(Insert the TPU membrane straight into the wood faceplate **first**, then slide the combined unit into the chassis.)*

<video controls playsinline preload="metadata" poster="../assets/videos/stackcalc_assembly_wood_poster.jpg" style="width:100%;max-width:860px;border-radius:8px;border:1px solid #334155;">
  <source src="../assets/videos/stackcalc_assembly_wood.mp4" type="video/mp4">
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_wood.mp4">Download the SC-24 Wood + TPU assembly video (MP4)</a>.
</video>

## Never Used RPN? It Takes 30 Seconds

There is no **`=`** button and no parentheses. Type the numbers first, then the operation.

| Calculator | Keystrokes | Result |
|---|---|---|
| Standard | `( 2 + 3 ) × 4 =` | `20` |
| **StackCalc (RPN)** | `2` `ENTER` `3` `+` `4` `×` | **`20`** |

The **4-level stack** (`T`, `Z`, `Y`, `X`) holds your intermediate results on screen so you can see your work as you go.

## Built-in Guided Tutorials

Press **[↰]** + **[C]** (`?`) **twice** on your SC-24 to choose from **3 interactive lesson(s)**:

- CINEMA FRAMES (RPN)
- VIDEO DATA RATE
- INVERSE-SQUARE LUX

## Worked Examples (Engine-Verified)

Try these common SC-24 workflows right out of the box. Every **Display** value is captured from the real calculator engine.

### Shutter time at 24 fps, 180° shutter

The DP wants the exposure time for a 180° shutter at 24 fps to meter and pick filters.

| Keys | Display | What happens |
|---|---|---|
| `24` `ENTER` `180` | `180` | Frame rate in Y, shutter angle in X. |
| **[↰]** `SHT` | `0.0208333333` | X = exposure time in seconds (1/48 s = 0.02083); Y holds 48. |

### Hyperfocal distance, 50 mm at f/2.8

The focus puller sets focus at the hyperfocal distance so everything from half of it to infinity is sharp.

| Keys | Display | What happens |
|---|---|---|
| `50` `ENTER` `2.8` | `2.8` | Focal length in mm in Y, f-stop in X. |
| **[↰]** `HFD` | `29.761904762` | Hyperfocal distance in metres (CoC 0.03 mm): about 29.76 m. |

### Horizontal field of view, 35 mm lens

The director asks how wide a 35 mm lens sees on a Super 35 sensor before the lens case is opened.

| Keys | Display | What happens |
|---|---|---|
| `24.89` `ENTER` `35` | `35` | Sensor width in mm in Y, focal length in mm in X. |
| **[↱]** `FOV` | `39.147866427` | Horizontal angle of view in degrees: about 39.15°. |

### Exposure value at f/5.6, 1/125 s

The DIT compares two setups by exposure value (EV, in stops) without a light meter handy.

| Keys | Display | What happens |
|---|---|---|
| `5.6` `ENTER` `0.008` | `0.008` | F-number in Y, shutter time in seconds in X (1/125 s = 0.008). |
| `EV` | `11.936637939` | EV = log2(N²/t): about 11.94 stops. |

### Speaker delay for 30 m at 20 °C

The FOH engineer delays the fill speakers so sound from the main array and fills arrive together.

| Keys | Display | What happens |
|---|---|---|
| `30` `ENTER` `20` | `20` | Distance in metres in Y, air temperature in °C in X. |
| **[↱]** `DLY` | `87.356589599` | Delay in milliseconds: about 87.36 ms (speed of sound 343.4 m/s). |

### SPL at 8 m from a 94 dB source

The sound mixer checks how loud a source rated at 1 m will be at the back of the room.

| Keys | Display | What happens |
|---|---|---|
| `94` `ENTER` `8` | `8` | SPL at 1 m in dB in Y, distance in metres in X. |
| **[↰]** `SPL` | `75.93820026` | Inverse-square loss: 94 - 20·log10(8) = 75.94 dB SPL. |

### Mired shift, 5600 K to 3200 K

The gaffer finds the gel needed to convert a 5600 K daylight source to match 3200 K tungsten.

| Keys | Display | What happens |
|---|---|---|
| `5600` `ENTER` `3200` | `3,200` | Source colour temperature in Y, target in X (kelvin). |
| **[↱]** `GEL` | `133.92857143` | Shift = 1e6/3200 - 1e6/5600 = +133.9 mireds (a full CTO gel). |

### Reverb time of a 2000 m³ hall

The acoustician estimates reverberation time (Sabine) to decide how much absorption the room needs.

| Keys | Display | What happens |
|---|---|---|
| `2000` `ENTER` `250` | `250` | Volume in m³ in Y, total absorption in m² sabins in X. |
| **[↱]** `RT60` | `1.288` | RT60 = 0.161·V/A = 1.288 seconds. |

### Sensor crop-factor equivalence

Find full-frame equivalent focal length and aperture for 50 mm f/2.0 on 1.5× APS-C.

| Keys | Display | What happens |
|---|---|---|
| `1.5` `ENTER` `50` `ENTER` `2` | `2` | Push crop 1.5×, focal 50 mm, f/2.0. |
| **[↰]** `CROP` | `75` | ← CROP gives 75 mm equiv in X (f/3.0 in Y). |

## Complete Function Reference

Every reachable operation on the SC-24 keypad (93 functions), grouped by category.

### Optics

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `FOV` | **Angle of view** | Horizontal FoV in degrees: Y = sensor width mm, X = focal length mm; drops one level | `36 ENTER 50 FOV → 39.597752709` |
| **[↱]** `a:b` | **Ratio a:b** | Y÷X shown as a:b; result in X, stack drops (one value: shows X as ratio) | `16 ENTER 9 a:b → 1.7777777778` |
| `DOF` | **Hyperfocal / depth of field** | Hyperfocal m = Y²÷(X·0.03·1000): Y = focal mm, X = f-stop; with 3 values uses CoC in X | `35 ENTER 2.8 DOF → 14.583333333` |
| **[↰]** `DESQ` | **Anamorphic de-squeeze** | Y×X: Y = sensor aspect, X = squeeze factor; stack drops | `1.33 ENTER 2 DESQ → 2.66` |
| **[↰]** `HFD` | **Hyperfocal distance** | Y²÷(X·0.03·1000) m: Y = focal mm, X = f-stop; stack drops | `50 ENTER 2.8 HFD → 29.761904762` |

### Arithmetic

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `𝑥²` | **Square** | X² | `12 𝑥² → 144` |
| **[↱]** `√𝑥` | **Square root** | √X | `144 √𝑥 → 12` |
| **[↰]** `𝑦ˣ` | **Power** | Y raised to X; result in X, stack drops | `2 ENTER 10 𝑦ˣ → 1,024` |
| **[↱]** `𝑥⁻¹` | **Reciprocal** | 1÷X | `4 𝑥⁻¹ → 0.25` |
| **[↱]** `%` | **Percent** | Y·X÷100; Y is kept | `200 ENTER 15 % → 30` |
| **[↱]** `Δ%` | **Percent change** | (X−Y)÷Y·100; Y is kept | `50 ENTER 60 Δ% → 20` |
| `+/-` | **Change sign** | Negates X (or the exponent while typing one) | `5 +/- ENTER → -5` |
| `÷` | **Divide** | Y÷X; result in X, stack drops | `10 ENTER 4 ÷ → 2.5` |
| `×` | **Multiply** | Y×X; result in X, stack drops | `6 ENTER 7 × → 42` |
| `-` | **Subtract** | Y−X; result in X, stack drops | `10 ENTER 4 − → 6` |
| `+` | **Add** | Y+X; result in X, stack drops | `10 ENTER 4 + → 14` |

### Exposure

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `EV` | **Exposure value** | EV = log2(Y²÷X): Y = f-number, X = shutter seconds; stack drops | `5.6 ENTER 0.008 EV → 11.936637939` |
| **[↰]** `SHT` | **Shutter angle / time** | Y = fps, X = angle° → X = exposure seconds, Y = 1/t; else Y×360÷X | `24 ENTER 180 SHT → 0.0208333333` |
| `FPS` | **Frame-rate ratio** | Compares two rates: X = larger÷smaller ratio, Y = difference in stops (log2) | `24 ENTER 48 FPS → 2` |
| **[↰]** `PN°` | **Max pan speed** | X·24÷Y: Y = fps, X = reference pan value; stack drops | `48 ENTER 90 PN° → 45` |

### Lighting

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `GEL` | **CTO/CTB gel** | Mired shift = 10⁶/X − 10⁶/Y: Y = source K, X = target K; stack drops | `5600 ENTER 3200 GEL → 133.92857143` |
| `LUX` | **Illuminance (inverse square)** | Lux = Y÷X²: Y = candela, X = distance m; stack drops | `1000 ENTER 4 LUX → 62.5` |
| **[↰]** `BM°` | **Beam diameter** | 2·Y·tan(X/2): Y = throw distance, X = beam angle° (<180); stack drops | `10 ENTER 40 BM° → 7.2794046853` |
| **[↱]** `FALL` | **Light falloff** | Z·(Y÷X)²: Z = lux, Y = ref distance, X = new distance; with 2 values Y÷X² | `100 ENTER 2 ENTER 4 FALL → 25` |
| **[↱]** `W/A` | **Watts to amps** | Y÷X: Y = watts, X = volts; stack drops | `2400 ENTER 120 W/A → 20` |
| **[↱]** `Ecos` | **Cosine-cubed falloff** | Y·cos³(X): Y = on-axis lux, X = off-axis angle° (<90); stack drops | `1000 ENTER 30 Ecos → 649.51905284` |

### Audio

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `dB` | **dB prefix** | Arms a pending dB operation: dB then + / − / ÷ combine levels in decibels | `90 ENTER 90 dB + → 93.010299957` |
| **[↰]** `SPL` | **SPL vs distance** | Y − 20·log10(X): Y = SPL at 1 m, X = distance m; stack drops | `94 ENTER 8 SPL → 75.93820026` |
| **[↱]** `dB` | **Gain ratio** | Y÷X; result in X, stack drops | `100 ENTER 4 dB → 25` |
| **[↱]** `λ` | **Wavelength** | 343÷X m: X = frequency Hz | `1000 λ → 0.343` |
| **[↰]** `RT60` | **Sabine RT60** | RT60 s = 0.161·Y÷X: Y = room volume m³, X = absorption sabins; stack drops | `2000 ENTER 250 RT60 → 1.288` |
| **[↱]** `BPM` | **BPM to ms** | 60000÷X ms per beat | `120 BPM → 500` |
| **[↱]** `DLY` | **Delay alignment** | Y = distance m, X = temp °C → delay ms; with one value X m at 343 m/s | `30 ENTER 20 DLY → 87.356589599` |
| **[↰]** `▸dBu` | **To dBu** | 20·log10(X÷0.7746): volts RMS to dBu | `7.7459667 ▸dBu → 20` |
| **[↱]** `▸V` | **dBu to volts** | 0.7746·10^(X÷20) volts RMS | `20 ▸V → 7.7459667` |
| **[↱]** `SYN` | **Lip-sync delay** | Y = distance m, X = temp °C → delay ms; with one value X m at 343 m/s | `34.3 SYN → 100` |
| `Hz` | **MIDI note to Hz** | 440·2^((X−69)÷12): X = MIDI note 0–127 | `60 Hz → 261.6255653` |

### Data

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `BIT` | **Stream data rate** | MB/s = Y×X÷8: Y = bytes/frame, X = fps; with a zero opens the BIT workspace | `16 ENTER 24 BIT → 48` |
| **[↰]** `TB` | **Capacity ratio** | Y÷X; result in X, stack drops | `24 ENTER 6 TB → 4` |

### Memory

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `STO` | **Store** | Stores X into the register letter you press next | `42 STO H 7 RCL H → 42` |
| `RCL` | **Recall** | Pushes the value of the register letter you press next onto the stack | `42 STO H 1 RCL H → 42` |

### Constants

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `√2` | **√2** | Pushes 1.41421356 | `√2 → 1.4142135624` |
| **[↱]** `+4u` | **+4 dBu level** | Pushes 1.22765 V RMS | `+4u → 1.22765347` |
| **[↱]** `π` | **Pi** | Pushes π | `π → 3.1415926536` |
| **[↱]** `vₛ` | **Speed of sound** | Pushes 343 m/s | `vₛ → 343` |

### Workspace

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `EQN` | **EQN** | Opens the equation list/editor with softkeys | — |
| **[↰]** `DISP` | **DISP menu** | Sets display precision & format: FIX (n decimals), SCI (scientific), ENG (×10³ⁿ), or ALL (full precision). FIX/SCI/ENG prompt for 0–9 digits. | — |
| **[↱]** `SHOW` | **SHOW** | Temporarily shows X at full precision | — |
| **[↰]** `MODES` | **MODES menu** | Opens the modes menu (angle units, number format and similar settings) with softkeys | — |
| **[↱]** `▦` | **Lookup table** | Toggles the function-lookup table view | — |
| **[↰]** `CLEAR` | **CLEAR menu** | Opens the clear menu softkeys for stack, registers and statistics | — |
| **[↱]** `FLAGS` | **FLAGS** | Opens the user flag menu | — |
| **[↰]** `↑` | **Scroll up** | Scrolls the display/list up one line | — |
| **[↰]** `?` | **Help** | Opens the key help/quiz overlay | — |
| **[↱]** `OFF` | **OFF** | Turns the calculator off | — |
| **[↰]** `REGS` | **REGS** | Opens the register viewer | — |
| **[↰]** `↓` | **Scroll down** | Scrolls the display/list down one line | — |

### Display

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `RND` | **Round** | Rounds the stored value in X to the precision set by DISP (e.g. in FIX 2, π becomes 3.14). | — |
| **[↰]** `FDISP` | **Fraction display** | Toggles fraction display of X | — |
| **[↱]** `/c` | **Fraction a b/c** | Toggles mixed-fraction (a b/c) entry/display | — |

### Trig

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `SIN` | **Sine** | Sine of X in the current angle mode | `30 SIN → 0.5` |
| **[↰]** `ASIN` | **Arcsine** | Inverse sine of X in the current angle mode | `0.5 ASIN → 30` |
| `COS` | **Cosine** | Cosine of X in the current angle mode | `60 COS → 0.5` |
| **[↰]** `ACOS` | **Arccosine** | Inverse cosine of X in the current angle mode | `0.5 ACOS → 60` |
| `TAN` | **Tangent** | Tangent of X in the current angle mode | `45 TAN → 1` |
| **[↰]** `ATAN` | **Arctangent** | Inverse tangent of X in the current angle mode | `1 ATAN → 45` |

### Stack

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `ENTER` | **ENTER** | Copies X up into Y (stack lifts) and ends number entry | `5 ENTER 3 + → 8` |
| **[↰]** `LAST𝑥` | **Last X** | Pushes the value X held before the last operation | `5 ENTER 3 + LAST𝑥 → 3` |
| `𝑥⇄𝑦` | **Swap X and Y** | Exchanges X and Y | `2 ENTER 5 x⇄y ÷ → 2.5` |
| **[↰]** `R↓` | **Roll down** | Rotates the stack down: Y comes to X, old X goes to T | `1 ENTER 2 ENTER 3 R↓ → 2` |
| **[↱]** `R↑` | **Roll up** | Rotates the stack up: X goes to Y, old T comes to X | `1 ENTER 2 ENTER 3 ENTER 4 R↑ → 1` |

### Entry

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `E` | **Enter exponent (EEX)** | Starts the power-of-ten exponent of the number being typed | `2 E 3 ENTER → 2,000` |
| `<-` | **Backspace** | Deletes the last typed digit; if not typing, clears X | `12 <- ENTER → 1` |
| `C` | **Clear X** | Clears X to zero (also cancels alpha entry) | `5 C → 0` |
| `.` | **Decimal point** | Inserts the decimal point while typing a number | — |

### Program

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `XEQ` | **Execute** | Runs a stored equation or program by label | — |

### Conversion

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `▸EV` | **To stops** | log2(X): ratio to stops/EV | `8 ▸EV → 3` |
| **[↱]** `▸ND` | **Stops to ND** | X = ND density (0.3 per stop), Y = light-reduction factor 2^stops | `3 ▸ND → 0.9` |
| **[↰]** `▸HR` | **To decimal hours** | Converts H.MMSS in X to decimal hours | `1.3 ▸HR → 1.5` |
| **[↱]** `▸HMS` | **To H.MMSS** | Converts decimal hours in X to H.MMSS | `1.5 ▸HMS → 1.3` |
| **[↰]** `▸35` | **To 35 mm film** | X × 1.5 (35 mm at 1.5 ft/s) | `10 ▸35 → 15` |
| **[↱]** `▸16` | **To 16 mm film** | X × 0.6 (16 mm at 0.6 ft/s) | `10 ▸16 → 6` |
| **[↰]** `▸fc` | **Lux to footcandles** | X ÷ 10.7639 | `107.639104 ▸fc → 10` |
| **[↱]** `▸lux` | **Footcandles to lux** | X × 10.7639 | `10 ▸lux → 107.639104` |
| **[↰]** `▸MRD` | **Kelvin to mireds** | 1,000,000 ÷ X | `5600 ▸MRD → 178.57142857` |
| **[↱]** `▸K` | **To kelvin** | X + 273.15 | `20 ▸K → 293.15` |
| **[↰]** `▸ft` | **To feet** | X × 5280 (miles to feet) — see discrepancy notes | `1 ▸ft → 5,280` |
| **[↱]** `▸m` | **Feet to metres** | X × 0.3048 | `10 ▸m → 3.048` |

### Timecode

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `▸FRM` | **To frames** | Y = fps, X = packed HH.MMSSFF timecode → frame count; stack drops | `30 ENTER 0.001015 ▸FRM → 315` |
| **[↱]** `▸TC` | **To timecode** | Y = fps, X = frame count → packed HH.MMSSFF; stack drops | `30 ENTER 315 ▸TC → 0.001015` |
| **[↱]** `-TC` | **Subtract timecode** | Y−X in 30 fps packed HH.MMSSFF (drop-frame if set); stack drops | `0.001015 ENTER 0.0001 -TC → 0.000915` |
| **[↰]** `DF` | **Drop-frame scale** | X × 1.001 (NTSC 1000/1001 rate) | `24 DF → 24.024` |
| **[↱]** `+TC` | **Add timecode** | Y+X in 30 fps packed HH.MMSSFF (drop-frame if set); stack drops | `0.0001 ENTER 0.001015 +TC → 0.001115` |

## Companion App, Firmware & Support

- **iOS & Apple Watch App:** [Download StackCalc on the App Store ↗](https://apps.apple.com/app/id6801788040) — same RPN engine, softkeys, and tutorials in your pocket.
- **Printable Reference Insert:** [Download SC-24 One-Sheet Insert (PDF)](../downloads/sc24_reference_sheet_letter.pdf)
- **Firmware Updates (`.uf2`):** [How to Flash New V2 Firmware](../firmware.md) · [Firmware Directory on GitHub ↗](https://github.com/abagher2/stackcalc/tree/main/firmware)
- **More Manuals & Downloads:** [Free PDF Downloads](../downloads.md)
- **Need help or replacement parts?** [Support & Contact](../support.md)
