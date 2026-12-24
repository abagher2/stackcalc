# StackCalc SC-35 — Geomatics & Navigation RPN

**Land Surveying, Civil & Aviation Nav** · *NCEES FS / PS / FAA Nav Compliant*

Welcome to the quick-start hub for your **StackCalc SC-35**. Every worked example and display value on this page is verified directly on the real `RPNCore` calculator engine.

[Try the Interactive App (iOS & Watch)](https://apps.apple.com/app/id6801788040){ .md-button .md-button--primary } [Download Printable One-Sheet (PDF)](../downloads/sc35_reference_sheet_letter.pdf){ .md-button }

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
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_pip.mp4">Download the SC-35 Print-in-Place assembly video (MP4)</a>.
</video>

### Option B: Wood Faceplate + TPU Membrane

*(Insert the TPU membrane straight into the wood faceplate **first**, then slide the combined unit into the chassis.)*

<video controls playsinline preload="metadata" poster="../assets/videos/stackcalc_assembly_wood_poster.jpg" style="width:100%;max-width:860px;border-radius:8px;border:1px solid #334155;">
  <source src="../assets/videos/stackcalc_assembly_wood.mp4" type="video/mp4">
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_wood.mp4">Download the SC-35 Wood + TPU assembly video (MP4)</a>.
</video>

## Never Used RPN? It Takes 30 Seconds

There is no **`=`** button and no parentheses. Type the numbers first, then the operation.

| Calculator | Keystrokes | Result |
|---|---|---|
| Standard | `( 2 + 3 ) × 4 =` | `20` |
| **StackCalc (RPN)** | `2` `ENTER` `3` `+` `4` `×` | **`20`** |

The **4-level stack** (`T`, `Z`, `Y`, `X`) holds your intermediate results on screen so you can see your work as you go.

## Built-in Guided Tutorials

Press **[↰]** + **[C]** (`?`) **twice** on your SC-35 to choose from **3 interactive lesson(s)**:

- SURVEY ELEVATION (RPN)
- TIME SPEED DIST
- SPIRIT LEVELING (LVL)

## Worked Examples (Engine-Verified)

Try these common SC-35 workflows right out of the box. Every **Display** value is captured from the real calculator engine.

### Slope distance to horizontal

A tape or EDM reads along a slope; the plan map needs the horizontal distance.

| Keys | Display | What happens |
|---|---|---|
| `1000` `ENTER` `5` `SD▸` | `996.19469809` | Slope 1000 in Y, 5° incline in X. SD▸: X = horizontal 996.195, Y = vertical rise 87.156. |

### Distance between two points

From the coordinate differences of two stakes, get the straight-line distance.

| Keys | Display | What happens |
|---|---|---|
| `300` `ENTER` `400` `INV` | `500` | Y = 300, X = 400 (coordinate differences). INV: X = distance 500; Y = angle (per angle mode). |

### Circular curve arc length

Laying out a road curve: arc length from radius and deflection angle.

| Keys | Display | What happens |
|---|---|---|
| `500` `ENTER` `40` `CRV` | `349.0658504` | Radius 500 in Y, deflection 40° in X. CRV: X = arc length 349.066; Y = tangent 181.985. |

### Stadia distance from three wires

A level rod read at top, middle and bottom wires gives the sight distance by stadia.

| Keys | Display | What happens |
|---|---|---|
| `5.5` `ENTER` `5` `ENTER` `4.5` **[↰]** `LVL` | `100` | Top 5.50, mid 5.00, bottom 4.50. LVL: X = 100 × (top − bottom) = 100 ft sight distance. |

### Azimuth to acute bearing angle

Deeds quote bearings as an angle off north or south; convert from a field azimuth.

| Keys | Display | What happens |
|---|---|---|
| `225` `BRG` | `45` | Azimuth 225° (from north, clockwise). BRG: X = 45° acute angle (S 45° W). |

### Road grade in percent

Check a road or pipe slope: rise over run as a percentage.

| Keys | Display | What happens |
|---|---|---|
| `3` `ENTER` `50` `SAG` | `6` | Rise 3 in Y, run 50 in X. GR%: X = 6 percent grade. |

### Prismoidal earthwork volume

Compute cut/fill volume over L = 6 m with end areas A1 = 10, Am = 20, A2 = 30 m².

| Keys | Display | What happens |
|---|---|---|
| `6` `ENTER` `10` `ENTER` `20` `ENTER` `30` | `30` | Push L=6, A1=10, Am=20, A2=30 onto stack. |
| **[↱]** `PRSM` | `120` | → PRSM: V = L/6·(A1 + 4Am + A2) = 120 m³. |

### Degrees-minutes-seconds to decimal

Theodolite angles are read in DMS; calculations need decimal degrees.

| Keys | Display | What happens |
|---|---|---|
| `40.3015` **[↰]** `▸HR` | `40.504166667` | Enter 40°30′15″ as 40.3015 (DD.MMSS). ▸HR: X = 40.504167°. |

## Complete Function Reference

Every reachable operation on the SC-35 keypad (95 functions), grouped by category.

### Surveying

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `TRV` | **Traverse (polar→N,E)** | Y=azimuth, X=distance → X=ΔN (r·cosθ), Y=ΔE (r·sinθ); quadrant bearings accepted | `30 ENTER 100 TRV → X 86.6025 (ΔN), Y 50 (ΔE)` |
| `INV` | **Inverse (N,E→dist,azimuth)** | Y=ΔN, X=ΔE → X=distance, Y=azimuth (clockwise from north) | `3 ENTER 4 INV → X 5 (dist), Y 53.1301°` |
| **[↰]** `LVL` | **Leveling / stadia** | Top, mid, bottom wire in Z,Y,X → X=stadia distance (top−bottom)×100; otherwise Y+X (HI) | `5.5 ENTER 5 ENTER 4.5 LVL → 100` |
| **[↱]** `CLS` | **Closure distance** | √(Y²+X²) of misclosure ΔN (Y), ΔE (X); with PT+ data uses the stored sums | `30 ENTER 40 CLS → 50` |
| `BRG` | **Quadrant bearing** | Azimuth in X → acute angle from the N/S meridian (0–90°) | `225 BRG → 45 (S 45° W)` |
| **[↰]** `N⇄E` | **Swap N / E** | Exchanges X and Y (northing ↔ easting) | `3 ENTER 4 N⇄E → X 3, Y 4` |
| **[↱]** `CONV` | **Meridian convergence** | Y × sin(X): Y=Δlongitude, X=latitude → convergence, stack drops | `2 ENTER 30 CONV → 1` |
| `CRV` | **Horizontal curve** | Y=radius, X=deflection Δ° → X=arc length, Y=tangent; opens HCRV workspace | `500 ENTER 40 CRV → X 349.0659 (arc), Y 181.985 (tangent)` |
| `SLP` | **Slope reduction** | Y=slope distance, X=vertical angle → X=horizontal, Y=vertical | `1000 ENTER 5 SLP → X 996.1947 (H), Y 87.156 (V)` |
| **[↰]** `VCV` | **Vertical curve** | T=PVC elev, Z=g1%, Y=g2%, X=length (sta) → X=midpoint elev; opens VCV workspace | `100 ENTER 2 ENTER 1 +/- ENTER 4 VCV → 102.5` |
| **[↱]** `GR%` | **Grade %** | Y÷X×100: rise in Y, run in X → percent grade, stack drops | `3 ENTER 50 GR% → 6` |
| **[↰]** `CSF` | **Combined scale factor** | Y=elevation (m), X=grid factor → X×R/(R+Y), R=6371 km | `1000 ENTER 0.9996 CSF → 0.999443` |
| **[↱]** `C+R` | **Curvature + refraction** | 0.0675·X² (X distance in km) → correction in metres | `2 C+R → 0.27` |
| **[↰]** `PT+` | **Point store** | Adds point (Y=N, X=E) to statistics sums; sets P=count, E, N running sums | — |
| **[↱]** `STA` | **Stationing** | X÷100 → stations (100-ft stations) | `1250 STA → 12.5` |
| **[↱]** `GCD` | **Great-circle distance** | Y=lat, X=lon (deg) from point LA,LO (default 0,0) → metres, R=6371 km | `0 ENTER 90 GCD → 10 007 543 m` |
| **[↰]** `ISC` | **Bearing-bearing intersection** | Y=azimuth 1, X=azimuth 2 with N1,E1,N2,E2 stored → X=N, Y=E of intersection | — |

### Algebra

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `𝑥²` | **Square** | X² | `12 x² → 144` |
| **[↱]** `√𝑥` | **Square root** | √X | `144 √x → 12` |
| **[↰]** `𝑦ˣ` | **Power yˣ** | Y raised to X; result in X, stack drops | `2 ENTER 10 yˣ → 1024` |
| **[↱]** `𝑥⁻¹` | **Reciprocal** | 1÷X | `8 x⁻¹ → 0.125` |

### Civil

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `FLW` | **Flow Q = A·V** | Y=area, X=velocity → Y×X (flow); opens FLW workspace | `12 ENTER 3 FLW → 36` |
| **[↱]** `CUT` | **Earthwork volume (CUT)** | Z=end area 1, Y=end area 2 (ft²), X=length (ft) → cubic yards, avg-end-area; with Z=0, Y·X÷27 | `200 ENTER 400 ENTER 90 CUT → 1000` |

### Memory

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `STO` | **Store** | STO then a variable letter (A–Z): copies X into that variable | `42 STO A, CLEAR, RCL A → 42` |
| `RCL` | **Recall** | RCL then a variable letter: pushes that variable onto the stack | `42 STO A, CLEAR, RCL A → 42` |

### Solver

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `EQN` | **Equation list** | Opens the equation list; pick a stored/domain equation to evaluate or solve | — |
| `XEQ` | **XEQ** | Runs a program/equation by label: XEQ then name or workspace | — |
| **[↰]** `FN=` | **FN=** | Opens the FN= menu to pick the equation used by SOLVE and integrals | — |
| **[↱]** `SOLVE` | **SOLVE** | Solves the chosen equation for an unknown variable (root finder) | — |

### Display

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `DISP` | **DISP menu** | Sets display precision & format: FIX (n decimals), SCI (scientific), ENG (×10³ⁿ), or ALL (full precision). FIX/SCI/ENG prompt for 0–9 digits. | — |
| **[↰]** `RND` | **Round** | Rounds the stored value in X to the precision set by DISP (e.g. in FIX 2, π becomes 3.14). | — |
| **[↱]** `SHOW` | **SHOW** | Temporarily shows X at full precision / full digits | — |
| **[↰]** `CLEAR` | **CLEAR** | Clears X (in a workspace clears that workspace's variables) | — |
| **[↰]** `↑` | **Scroll up** | Scrolls the active list/register view or equation steps up | — |
| **[↰]** `FDISP` | **FDISP** | Fraction display toggle / selects fraction format for X | — |
| **[↱]** `/c` | **a b/c** | Sets fraction display mode (mixed fractions) | — |
| **[↰]** `↓` | **Scroll down** | Scrolls the active list/register view or equation steps down | — |

### Navigation

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `TSD` | **Time-speed-distance** | Y=speed, X=time → Y×X (distance); opens TSD workspace | `120 ENTER 2.5 TSD → 300` |
| **[↰]** `DALT` | **Density altitude** | Y=pressure alt (ft), X=OAT °C → Y+118.8·(X−ISA); ISA=15−0.0019812·Y | `5000 ENTER 25 DALT → 7364.9` |
| **[↱]** `TID` | **Tide height (twelfths)** | Y + X÷12 → Y plus X twelfths | `6 ENTER 3 TID → 6.25` |
| **[↰]** `WND` | **Wind triangle** | Y=wind speed, X=wind angle° → X=crosswind, Y=headwind component; opens WND workspace | `100 ENTER 30 WND → X 50, Y 86.6` |
| **[↱]** `XWC` | **Crosswind** | Y×sin(X): Y=wind speed, X=angle → crosswind, stack drops | `100 ENTER 30 XWC → 50` |
| **[↱]** `ALT` | **Altitude correction (ALT)** | Y=pressure alt, X=OAT °C → Y+120·(X−ISA), ISA=15−2·Y/1000 above 1000 ft; opens ALT workspace | `5000 ENTER 20 ALT → 6800` |

### Trig

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `SIN` | **Sine** | Sine of X (angle mode DEG by default); X replaced | `30 SIN → 0.5` |
| **[↰]** `ASIN` | **Arcsine** | Inverse of sin; returns angle in current angle mode (DEG) | `0.5 ASIN → 30` |
| `COS` | **Cosine** | Cosine of X (angle mode DEG by default); X replaced | `60 COS → 0.5` |
| **[↰]** `ACOS` | **Arccosine** | Inverse of cos; returns angle in current angle mode (DEG) | `0.5 ACOS → 60` |
| `TAN` | **Tangent** | Tangent of X (angle mode DEG by default); X replaced | `45 TAN → 1` |
| **[↰]** `ATAN` | **Arctangent** | Inverse of tan; returns angle in current angle mode (DEG) | `1 ATAN → 45` |

### Constants

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `π` | **π** | Pushes 3.14159265… onto the stack | `π → 3.14159` |
| **[↱]** `g₀` | **g₀** | Pushes standard gravity 9.80665 m/s² | `g₀ → 9.80665` |

### Arithmetic

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `%` | **Percent** | Y×X÷100 with Y kept (e.g. 15% of Y) | `200 ENTER 15 % → 30` |
| **[↱]** `Δ%` | **Percent change** | (X−Y)÷Y×100 → percent change from Y to X | `50 ENTER 60 Δ% → 20` |
| `+/-` | **Change sign** | Negates X (or the mantissa/exponent being typed) | `5 +/- ENTER → −5` |
| `÷` | **Divide** | Y÷X; result in X, stack drops | `5 ENTER 3 ÷ → 1.6667` |
| `×` | **Multiply** | Y×X; result in X, stack drops | `6 ENTER 7 × → 42` |
| `-` | **Subtract** | Y−X; result in X, stack drops | `9 ENTER 4 − → 5` |
| `+` | **Add** | Y+X; result in X, stack drops | `2 ENTER 3 + → 5` |

### Stack

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `ENTER` | **ENTER** | Pushes X up (Z→T, Y→Z, X→Y), duplicating X; next digit overwrites X | `7 ENTER × → 49` |
| **[↰]** `LAST𝑥` | **Last X** | Recalls the value X held before the last operation | `5 ENTER 3 ÷ LASTx → 3` |
| `𝑥⇄𝑦` | **Swap X↔Y** | Exchanges X and Y | `2 ENTER 5 x⇄y → X 2` |
| **[↰]** `R↓` | **Roll down** | Rolls stack down: Y→X, Z→Y, T→Z, X→T | `1 E 2 E 3 E 4 R↓ → X 3` |
| **[↱]** `R↑` | **Roll up** | Rolls stack up: T→X, X→Y, Y→Z, Z→T | `1 E 2 E 3 E 4 R↑ → X 1` |

### Workspace

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `MODES` | **MODES menu** | Opens the MODES menu (angle mode DEG/RAD/GRD/DMS, bearing format, etc.) on the softkeys | — |
| **[↱]** `▦` | **Lookup table** | Toggles the on-screen lookup table of constants/data for this model | — |
| **[↱]** `FLAGS` | **FLAGS menu** | Opens the flags menu to view/set/clear user flags on the softkeys | — |
| **[↰]** `?` | **Help / quiz** | Opens the on-device tutorial/quiz help | — |
| **[↰]** `REGS` | **REGS** | Opens the register viewer (stack and variables); ↑/↓ scroll | — |

### Entry

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `E` | **EEX (exponent)** | Starts exponent entry: digits that follow are the power of 10 | `1 EEX 3 ENTER → 1000` |
| `<-` | **Backspace** | Deletes last typed digit; with no entry in progress clears X | — |
| `C` | **C (clear/cancel)** | Cancel key: clears pending entry, closes menus/prompts and returns to normal stack view | — |
| `.` | **Decimal point** | Enters a decimal point while typing a number | — |

### Conversion

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `▸rod` | **Feet → rods** | X÷16.5 (feet to rods) | `33 ▸rod → 2` |
| **[↰]** `▸ch` | **Feet → chains** | X÷66 (feet to Gunter chains) | `660 ▸ch → 10` |
| **[↱]** `▸ft` | **Chains → feet** | X×66 (chains to feet) | `10 ▸ft → 660` |
| **[↰]** `▸km` | **Miles → km** | X×1.609344 | `10 ▸km → 16.0934` |
| **[↱]** `▸mi` | **km → miles** | X÷1.609344 | `16.09344 ▸mi → 10` |
| **[↰]** `f-i` | **Feet-inches** | Y feet, X inches → decimal feet; with X alone converts decimal feet ↔ ft.in packed | `5 ENTER 6 f-i → 5.5` |
| **[↱]** `▸GRD` | **Degrees → gradians** | X×200/180 | `90 ▸GRD → 100` |
| **[↰]** `▸θ,r` | **Rect → polar** | Y,X coordinates → X=r, Y=θ | `3 ENTER 4 ▸θ,r → X 5` |
| **[↱]** `▸y,x` | **Polar → rect** | Y=θ, X=r → X=r·cosθ, Y=r·sinθ (same as TRV) | `30 ENTER 100 ▸y,x → X 86.6025, Y 50` |
| **[↰]** `▸DEG` | **Radians → degrees** | X×180/π | `π ▸DEG → 180` |
| **[↱]** `▸RAD` | **Degrees → radians** | X×π/180 | `180 ▸RAD → 3.14159` |
| **[↰]** `▸ch` | **Feet → chains** | X÷66 (feet to chains) | `132 ▸ch → 2` |
| **[↰]** `▸NM` | **Statute → nautical mi** | X÷1.15077945 | `115.077945 ▸NM → 100` |
| **[↱]** `▸SM` | **Nautical → statute mi** | X×1.15077945 | `100 ▸SM → 115.0779` |
| **[↰]** `▸°C` | **°F → °C** | (X−32)×5/9 | `212 ▸°C → 100` |
| **[↱]** `▸°F` | **°C → °F** | X×9/5+32 | `100 ▸°F → 212` |
| **[↰]** `▸ft` | **Miles → feet / f.in → ft** | X×5280 (miles to feet); a packed ft.in value is converted to decimal feet | `2 ▸ft → 10560` |
| **[↱]** `▸m` | **Feet → metres** | X×0.3048 | `100 ▸m → 30.48` |
| **[↱]** `▸l` | **Gallons → litres** | X×3.785411784 | `1 ▸l → 3.7854` |
| `▸HR` | **HMS/DMS → decimal** | Converts D.MMSS to decimal degrees/hours | `40.3015 ▸HR → 40.504167` |
| **[↰]** `▸HMS` | **Decimal → HMS/DMS** | Converts decimal degrees/hours to D.MMSS | `40.5 ▸HMS → 40.3` |
| **[↱]** `▸gal` | **Litres → gallons** | X÷3.785411784 | `3.785411784 ▸gal → 1` |

### System

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `OFF` | **OFF** | Powers the calculator off (continuous memory is kept) | — |

## Companion App, Firmware & Support

- **iOS & Apple Watch App:** [Download StackCalc on the App Store ↗](https://apps.apple.com/app/id6801788040) — same RPN engine, softkeys, and tutorials in your pocket.
- **Printable Reference Insert:** [Download SC-35 One-Sheet Insert (PDF)](../downloads/sc35_reference_sheet_letter.pdf)
- **Firmware Updates (`.uf2`):** [How to Flash New V2 Firmware](../firmware.md) · [Firmware Directory on GitHub ↗](https://github.com/abagher2/stackcalc/tree/main/firmware)
- **More Manuals & Downloads:** [Free PDF Downloads](../downloads.md)
- **Need help or replacement parts?** [Support & Contact](../support.md)
