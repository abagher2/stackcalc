# StackCalc SC-14 — Electrical, HVAC & Pipefitting RPN

**Industrial Trades & NEC Field Math** · *NEC Journeyman / Master / Pipefitter*

Welcome to the quick-start hub for your **StackCalc SC-14**. Every worked example and display value on this page is verified directly on the real `RPNCore` calculator engine.

[Try the Interactive App (iOS & Watch)](https://apps.apple.com/app/id6801788040){ .md-button .md-button--primary } [Download Printable One-Sheet (PDF)](../downloads/sc14_reference_sheet_letter.pdf){ .md-button }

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
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_pip.mp4">Download the SC-14 Print-in-Place assembly video (MP4)</a>.
</video>

### Option B: Wood Faceplate + TPU Membrane

*(Insert the TPU membrane straight into the wood faceplate **first**, then slide the combined unit into the chassis.)*

<video controls playsinline preload="metadata" poster="../assets/videos/stackcalc_assembly_wood_poster.jpg" style="width:100%;max-width:860px;border-radius:8px;border:1px solid #334155;">
  <source src="../assets/videos/stackcalc_assembly_wood.mp4" type="video/mp4">
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_wood.mp4">Download the SC-14 Wood + TPU assembly video (MP4)</a>.
</video>

## Never Used RPN? It Takes 30 Seconds

There is no **`=`** button and no parentheses. Type the numbers first, then the operation.

| Calculator | Keystrokes | Result |
|---|---|---|
| Standard | `( 2 + 3 ) × 4 =` | `20` |
| **StackCalc (RPN)** | `2` `ENTER` `3` `+` `4` `×` | **`20`** |

The **4-level stack** (`T`, `Z`, `Y`, `X`) holds your intermediate results on screen so you can see your work as you go.

## Built-in Guided Tutorials

Press **[↰]** + **[C]** (`?`) **twice** on your SC-14 to choose from **3 interactive lesson(s)**:

- ELECTRICAL POWER (RPN)
- OHM'S LAW POWER
- NEC VOLTAGE DROP (AWG)

## Worked Examples (Engine-Verified)

Try these common SC-14 workflows right out of the box. Every **Display** value is captured from the real calculator engine.

### Full-load amps of a 10 HP, 460 V motor

Size the conductors and overloads from the nameplate horsepower, voltage and efficiency.

| Keys | Display | What happens |
|---|---|---|
| **[↱]** `FLA` | `0` | Open the FLA workspace. Softkeys: I (amps), P (HP), V (volts), E (efficiency). |
| `10` **[P]** `460` **[V]** | `460` | P = 10 HP, V = 460 V. |
| `0.9` **[E]** | `0.9` | E = 0.90 efficiency, entered as a fraction. |
| **[I]** | `10.403766554` | I: full-load current is 10.40 A. |

### Real power of a 480 V, 25 A load at 0.85 PF

Real watts drawn, to check a feeder or generator against the load.

| Keys | Display | What happens |
|---|---|---|
| `PF` | `0` | Open the PF workspace. Softkeys: P (watts), V, I, F (power factor). |
| `480` **[V]** `25` **[I]** `0.85` **[F]** | `0.85` | V = 480 V, I = 25 A, F = 0.85. |
| **[P]** | `10,200` | P: 10,200 W of real power. |

### 3-phase motor slip & sync RPM

Find slip (%) and synchronous speed for a 60 Hz, 4-pole motor running at 1,710 RPM.

| Keys | Display | What happens |
|---|---|---|
| `60` `ENTER` `4` `ENTER` `1710` | `1,710` | Push 60 Hz, 4 poles, 1710 actual RPM. |
| **[↱]** `SLIP` | `5` | ← SLIP gives 5.0 % slip (1800 sync RPM in Y). |

### Conduit offset: 10 in rise at 30 degrees

Find the center-to-center travel between the two bends of an offset.

| Keys | Display | What happens |
|---|---|---|
| `OFS` | `0` | Open the BEND workspace. Softkeys: T (travel), O (offset), A (angle). |
| `10` **[O]** `30` **[*A]** | `30` | O = 10 in rise, A = 30 degrees (DEG mode). |
| **[T]** | `20` | T: mark the bends 20.00 in apart. |

### Travel of a 24 in run with a 10 in offset

Cut length of a pipe set between two fittings that are offset from each other.

| Keys | Display | What happens |
|---|---|---|
| `HEAD` | `0` | Open the FIT workspace. Softkeys: T (travel), R (run), O (offset). |
| `24` **[R]** `10` **[O]** | `10` | R = 24 in run, O = 10 in offset. |
| **[T]** | `26` | T: square root of 24 squared + 10 squared = 26.00 in. |

### Steel weldability (IIW CEq)

Check carbon equivalent for steel with 0.12% C, 1.20% Mn, 0.50% CrMoV, 0.15% NiCu.

| Keys | Display | What happens |
|---|---|---|
| `0.12` `ENTER` `1.2` `ENTER` `0.5` `ENTER` `0.15` | `0.15` | Push C, Mn, Cr+Mo+V, Ni+Cu percentages. |
| **[↱]** `CEq` | `0.43` | ← CEq gives 0.43 (low-hydrogen preheat check). |

### Flow through a Cv = 30 valve at 9 psi drop

Check whether a control valve passes the required gpm of water.

| Keys | Display | What happens |
|---|---|---|
| **[↱]** `Cᵥ` | `0` | Open the CV workspace. Softkeys: Q (gpm), C (Cv), P (psi drop), G (specific gravity). |
| `30` **[C]** `9` **[P]** `1` **[G]** | `1` | C = 30, P = 9 psi, G = 1.0 (water). |
| **[Q]** | `90` | Q: 90.0 gpm. |

## Complete Function Reference

Every reachable operation on the SC-14 keypad (94 functions), grouped by category.

### Arithmetic

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `√x` | **Square root** | Replace X with its square root. | `√144 = 12.` |
| **[↰]** `x²` | **Square** | Replace X with X squared. | `12² = 144.` |
| **[↰]** `yˣ` | **Power** | Y raised to the X power; result in X, stack drops. | `2¹⁰ = 1024.` |
| **[↱]** `x⁻¹` | **Reciprocal** | Replace X with 1/X. | `1/8 = 0.125.` |
| **[↱]** `%` | **Percent** | X percent of Y; Y is kept, result in X. | `200 × 15/100 = 30.` |
| **[↱]** `Δ%` | **Percent change** | Percent change from Y to X: (X−Y)/Y×100. | `(60−50)/50 = +20%.` |
| `+/-` | **Change sign** | Negate X (or the exponent while typing). | `5 → −5.` |
| `+` | **Add** | Y+X; result in X, stack drops. | `12 + 8 = 20.` |
| `-` | **Subtract** | Y−X; result in X, stack drops. | `12 − 8 = 4.` |
| `×` | **Multiply** | Y×X; result in X, stack drops. | `12 × 8 = 96.` |
| `÷` | **Divide** | Y÷X; result in X, stack drops. | `5 ÷ 3 → 1.6667.` |
| **[↰]** `RND` | **Round** | Rounds the stored value in X to the precision set by DISP (e.g. in FIX 2, π becomes 3.14). | — |

### Constants

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `π` | **Pi** | Push π (3.14159265…) into X, lifting the stack. | `π lifts into X.` |
| `√3` | **Root 3** | Push √3 = 1.7320508 (three-phase factor). | `√3 → 1.7320508.` |
| **[↰]** `ρCu` | **Copper resistivity** | Push copper resistivity, 10.371 Ω·cmil/ft. | `ρCu → 10.371.` |
| **[↱]** `g₀` | **Gravity** | Push standard gravity, 9.80665 m/s². | `g₀ → 9.80665.` |
| **[↱]** `ρw` | **Water density** | Push water density, 1000 kg/m³. | `ρw → 1000.` |

### Trig

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `SIN` | **Sine** | Sine of X (angle in current mode, default degrees). | `sin 30° = 0.5.` |
| `COS` | **Cosine** | Cosine of X. | `cos 60° = 0.5.` |
| `TAN` | **Tangent** | Tangent of X. | `tan 45° = 1.` |
| **[↰]** `ASIN` | **Arc sine** | Angle whose sine is X. | `asin 0.5 = 30°.` |
| **[↰]** `ACOS` | **Arc cosine** | Angle whose cosine is X. | `acos 0.5 = 60°.` |
| **[↰]** `ATAN` | **Arc tangent** | Angle whose tangent is X. | `atan 1 = 45°.` |

### Stack

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `ENTER` | **Enter** | Copy X into Y and lift the stack; next digits overwrite X. | `7 ENTER ENTER + → 14.` |
| **[↰]** `LASTx` | **Last X** | Recall X as it was before the last operation; lifts the stack. | `After 3+4, LASTx returns 4.` |
| `x⇄y` | **Swap X and Y** | Exchange X and Y. | `X becomes 2, Y is 5.` |
| **[↰]** `R↓` | **Roll down** | Rotate the stack down: X goes to the top, Y to X. | `Stack 1,2,3,4 → X=3.` |
| **[↱]** `R↑` | **Roll up** | Rotate the stack up: top register comes into X. | `Stack 1,2,3,4 → X=1.` |
| `E` | **Enter exponent** | EEX: while typing, the following digits are the power of ten. | `1.5 E 3 → 1500.` |
| `<-` | **Backspace** | Delete the last typed digit; with no entry in progress, clears X. | `123 ← → 12.` |
| **[↰]** `CLEAR` | **Clear X** | Clear X to zero (in a solver workspace, clears its variables). | — |
| `C` | **Clear** | Cancel an entry/prompt or menu and reset temporary state. | — |

### Electrical

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `x∥y` | **Parallel** | Y·X/(Y+X): parallel combination of two resistances; stack drops. | `100 ∥ 100 = 50.` |
| `AWG` | **Wire voltage drop** | Z=run ft, Y=amps, X=AWG: drop V=2·R·L·I/1000 (NEC Table 8 R). Empty stack opens AWG workspace. | `450 ENTER 100 ENTER 2 AWG → 17.46 V.` |
| **[↰]** `VDRP` | **AC voltage drop** | Z=run ft, Y=amps, X=Ω/kft: drop V=2·Z·Y·X/1000; stack drops. | `450 ENTER 100 ENTER 0.194 VDRP → 17.46 V.` |
| **[↱]** `FLA` | **Motor full-load amps** | Z=HP, Y=volts, X=efficiency: I=HP×746/(√3·V·η). Empty stack opens FLA workspace. | `10 E 460 E 0.9 FLA → 10.40 A.` |
| `PF` | **Real power (PF)** | Z=V, Y=A, X=PF: P=V·I·PF (Y·X if only two). Empty stack opens workspace. | `120 E 10 E 0.8 PF → 960 W.` |
| `XL` | **Inductive reactance** | Y=Hz, X=henries: XL=2π·f·L; stack drops. | `60 ENTER 0.1 XL → 37.70 Ω.` |
| **[↰]** `XC` | **Capacitive reactance** | Y=Hz, X=farads: XC=1/(2π·f·C); stack drops. | `60 ENTER 0.0001 XC → 26.53 Ω.` |
| **[↱]** `S` | **Apparent power** | Y=P, X=Q: S=√(P²+Q²) (vector sum); stack drops. | `3 ENTER 4 S → 5.` |
| **[↱]** `kVA` | **3-phase kVA to amps** | Y=kVA, X=line volts: I=kVA×1000/(√3·V); stack drops. | `75 ENTER 480 kVA → 90.21 A.` |
| **[↰]** `Isc` | **Short-circuit current** | Y=full-load amps, X=%Z: Isc=Y/(X/100); stack drops. | `100 ENTER 5 Isc → 2000 A.` |
| **[↰]** `Ω` | **Ohm's law power** | Y×X (V·I = watts); stack drops. Empty stack opens workspace. | `120 ENTER 5 Ω → 600 W.` |
| `mA` | **4-20 mA loop** | X=% of span: mA = 4+16·X/100. | `50 mA → 12.00 mA.` |
| **[↰]** `RTD` | **Pt100 RTD** | X=°C: R=100·(1+0.00385·T) Ω. | `100 RTD → 138.5 Ω.` |

### Memory

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `STO` | **Store** | Store X into a named register (then press the register letter). | `42 STO A, 0, RCL A → 42.` |
| `RCL` | **Recall** | Recall a named register into X, lifting the stack. | — |

### Workspace/Menu

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `DISP` | **Display menu** | Sets display precision & format: FIX (n decimals), SCI (scientific), ENG (×10³ⁿ), or ALL (full precision). FIX/SCI/ENG prompt for 0–9 digits. | — |
| **[↱]** `SHOW` | **Show** | Display X at full precision while the key is held / until the next key. | — |
| **[↱]** `EQN` | **Equation list** | Open the equation library/editor; its softkeys list, edit and run stored equations. | — |
| `XEQ` | **Execute** | Run the current equation/solver workspace (solve for the unbound variable) or a named routine. | — |
| **[↰]** `MODES` | **Modes menu** | Open the MODES menu (angle units and other mode settings) on softkeys. | — |
| **[↰]** `FDISP` | **Fraction display** | Switch X to fraction display format. | — |
| **[↰]** `REGS` | **Registers view** | Show the stored register contents. | — |
| **[↱]** `FLAGS` | **Flags menu** | Open the FLAGS menu to set, clear or test user flags. | — |
| **[↱]** `▦` | **Lookup table** | Toggle the live reference-table view (e.g. NEC data); ↑/↓ scroll it. | — |
| **[↰]** `↑` | **Scroll up** | Scroll the display/list/menu up one line. | — |
| **[↰]** `↓` | **Scroll down** | Scroll the display/list/menu down one line. | — |
| **[↰]** `?` | **Quiz key** | Practice-quiz mode key (primarily an SC-6 function); no computation on SC-14. | — |
| **[↱]** `/c` | **Fraction mode** | Turn on fraction display (flag 7) so results show as fractions. | — |
| **[↱]** `OFF` | **Off** | Power the calculator off. | — |

### Conversion

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `▸kW` | **HP to kW** | Convert X from horsepower to kilowatts (×0.7457). | `10 ▸kW → 7.457.` |
| **[↱]** `▸HP` | **kW to HP** | Convert X from kilowatts to horsepower (÷0.7457). | `10 ▸HP → 13.410.` |
| **[↰]** `f-i` | **Feet-inches** | Y feet + X inches → decimal feet; with X alone, decimal feet ↔ ft.inch packed form. | `5 ENTER 6 f-i → 5.5 ft.` |
| **[↱]** `▸mm` | **in to mm** | Convert X from inches to millimetres (×25.4). | `2 ▸mm → 50.8.` |
| **[↰]** `▸PSI` | **bar to PSI** | Convert X to PSI (×14.5038, i.e. bar→psi). | `2 ▸PSI → 29.008.` |
| **[↱]** `▸kPa` | **atm to kPa** | Convert X to kPa (×101.325, i.e. atm→kPa; X must be ≥0). | `2 ▸kPa → 202.65.` |
| **[↰]** `▸Nm` | **ft·lb to N·m** | Convert X from foot-pounds to newton-metres (×1.35582). | `100 ▸Nm → 135.58.` |
| **[↱]** `▸lbf` | **N·m to ft·lb** | Convert X from newton-metres to foot-pounds (÷1.35582). | `100 ▸lbf → 73.756.` |
| **[↰]** `▸GPM` | **L/s to GPM** | Convert X to US gal/min (×15.8503, i.e. L/s→gpm; X≥0). | `2 ▸GPM → 31.70.` |
| **[↱]** `▸MGD` | **GPM to MGD** | Convert X from GPM to million gallons/day (÷694.44; X≥0). | `1000 ▸MGD → 1.44.` |
| **[↰]** `▸kg` | **lb to kg** | Convert X from pounds to kilograms. | `10 ▸kg → 4.5359.` |
| **[↱]** `▸lb` | **kg to lb** | Convert X from kilograms to pounds. | `10 ▸lb → 22.046.` |
| **[↰]** `▸°C` | **°F to °C** | Convert X from Fahrenheit to Celsius. | `212 ▸°C → 100.` |
| **[↱]** `▸°F` | **°C to °F** | Convert X from Celsius to Fahrenheit. | `100 ▸°F → 212.` |
| **[↰]** `▸cm` | **in to cm** | Convert X from inches to centimetres (×2.54). | `10 ▸cm → 25.4.` |
| **[↱]** `▸in` | **cm to in** | Convert X from centimetres to inches (÷2.54). | `25.4 ▸in → 10.` |
| **[↱]** `▸l` | **gal to L** | Convert X from US gallons to litres. | `2 ▸l → 7.5708.` |
| **[↱]** `▸gal` | **L to gal** | Convert X from litres to US gallons. | `10 ▸gal → 2.6417.` |

### Mechanical

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `OFS` | **Conduit offset** | Y=obstruction offset, X=bend angle°: travel = Y/sin(X). Empty stack opens workspace. | `6 ENTER 30 OFS → 12.` |
| **[↰]** `MIT` | **Miter / hypotenuse** | Hypotenuse √(Y²+X²) of two legs; stack drops. | `3 ENTER 4 MIT → 5.` |
| **[↱]** `FIT` | **Pipe fitting travel** | Rolling-offset travel √(Y²+X²) from two offsets; stack drops. | `6 ENTER 8 FIT → 10.` |
| **[↱]** `Cᵥ` | **Valve flow** | Y=Cv, X=ΔP: flow=Y·√X (G=1). Empty stack opens Cv workspace. | `10 ENTER 25 Cv → 50.` |
| **[↰]** `TAP` | **Tap drill** | Y=major dia, X=TPI (≥4): drill=Y−1/X; if X<4 pitch, Y−X. | `0.5 ENTER 13 TAP → 0.4231 in.` |
| **[↱]** `RPM` | **Speed ratio** | Y÷X (speed or size ratio, e.g. RPM÷ratio); stack drops. | `1750 ENTER 2 RPM → 875.` |
| **[↱]** `STM` | **Steam temperature** | X=pressure: T≈100+28·ln(X) (simple approximation). | `10 STM → 164.47.` |
| **[↰]** `SLNG` | **Sling tension** | Y=load, X=sling angle° (0–90): T=Y/(2·sin X). | `1000 ENTER 60 SLNG → 577.35.` |
| **[↱]** `CFM` | **Sensible heat** | Y×X×1.08 (CFM × ΔT × 1.08 = Btu/h); stack drops. | `1000 ENTER 20 CFM → 21600.` |
| **[↱]** `NPH` | **NPSH (ratio)** | Engine computes Y÷X; stack drops (NPSH workspace opens on empty stack). | `30 ENTER 5 NPH → 6.` |
| **[↰]** `FLG` | **Flange (ratio)** | Engine computes Y÷X; stack drops. | `300 ENTER 6 FLG → 50.` |
| **[↱]** `SAE` | **SAE (ratio)** | Engine computes Y÷X; stack drops. | `8 ENTER 2 SAE → 4.` |
| **[↱]** `BC` | **Bolt-circle chord** | Y=circle dia, X=hole count (int ≥3): chord=Y·sin(π/X). | `10 ENTER 6 BC → 5.` |
| **[↰]** `SFM` | **Spindle speed** | Y=SFM, X=tool dia (in): RPM=3.8197·Y/X; stack drops. | `100 ENTER 0.5 SFM → 763.94 RPM.` |
| **[↱]** `WLD` | **Weld heat input** | Y=V·I (volt-amps), X=travel in/min: kJ/in=Y·60/(1000·X). | `5000 ENTER 10 WLD → 30 kJ/in.` |

## Companion App, Firmware & Support

- **iOS & Apple Watch App:** [Download StackCalc on the App Store ↗](https://apps.apple.com/app/id6801788040) — same RPN engine, softkeys, and tutorials in your pocket.
- **Printable Reference Insert:** [Download SC-14 One-Sheet Insert (PDF)](../downloads/sc14_reference_sheet_letter.pdf)
- **Firmware Updates (`.uf2`):** [How to Flash New V2 Firmware](../firmware.md) · [Firmware Directory on GitHub ↗](https://github.com/abagher2/stackcalc/tree/main/firmware)
- **More Manuals & Downloads:** [Free PDF Downloads](../downloads.md)
- **Need help or replacement parts?** [Support & Contact](../support.md)
