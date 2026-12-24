# StackCalc SC-16 — Systems & Cybersecurity RPN

**Embedded, Forensics & Bitwise Logic** · *SCIF Clean-Room Hardware Standard*

Welcome to the quick-start hub for your **StackCalc SC-16**. Every worked example and display value on this page is verified directly on the real `RPNCore` calculator engine.

[Try the Interactive App (iOS & Watch)](https://apps.apple.com/app/id6801788040){ .md-button .md-button--primary } [Download Printable One-Sheet (PDF)](../downloads/sc16_reference_sheet_letter.pdf){ .md-button }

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
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_pip.mp4">Download the SC-16 Print-in-Place assembly video (MP4)</a>.
</video>

### Option B: Wood Faceplate + TPU Membrane

*(Insert the TPU membrane straight into the wood faceplate **first**, then slide the combined unit into the chassis.)*

<video controls playsinline preload="metadata" poster="../assets/videos/stackcalc_assembly_wood_poster.jpg" style="width:100%;max-width:860px;border-radius:8px;border:1px solid #334155;">
  <source src="../assets/videos/stackcalc_assembly_wood.mp4" type="video/mp4">
  Your browser does not support HTML5 video. <a href="../assets/videos/stackcalc_assembly_wood.mp4">Download the SC-16 Wood + TPU assembly video (MP4)</a>.
</video>

## Never Used RPN? It Takes 30 Seconds

There is no **`=`** button and no parentheses. Type the numbers first, then the operation.

| Calculator | Keystrokes | Result |
|---|---|---|
| Standard | `( 2 + 3 ) × 4 =` | `20` |
| **StackCalc (RPN)** | `2` `ENTER` `3` `+` `4` `×` | **`20`** |

The **4-level stack** (`T`, `Z`, `Y`, `X`) holds your intermediate results on screen so you can see your work as you go.

## Built-in Guided Tutorials

Press **[↰]** + **[C]** (`?`) **twice** on your SC-16 to choose from **3 interactive lesson(s)**:

- HEX ADDRESS OFFSET (RPN)
- RC TIME CONSTANT
- HEX BITWISE AND

## Worked Examples (Engine-Verified)

Try these common SC-16 workflows right out of the box. Every **Display** value is captured from the real calculator engine.

### Mask a register with AND

Keep only the bits you care about in a value read from a register; AND with a mask clears the rest.

| Keys | Display | What happens |
|---|---|---|
| `HEX` | `0h` | Switch to HEX. Digits A-F now sit on softkeys F1-F6. |
| **[D]** **[E]** **[A]** **[D]** `ENTER` | `DEADh` | Type D E A D (softkeys), ENTER: 0xDEAD in Y. |
| **[B]** **[E]** **[E]** **[F]** `&` | `9EADh` | Type B E E F, AND: 0xDEAD AND 0xBEEF = 9EAD (hex). |

### Set a single bit

Turn on one control bit (e.g. an enable flag) without disturbing the other bits of a register image.

| Keys | Display | What happens |
|---|---|---|
| `HEX` `10` `ENTER` | `10h` | HEX mode. Value 0x10 (bit 4 set) goes in Y. |
| `3` **[↰]** `SB` | `18h` | SB sets bit 3: 0x10 becomes 18 (hex), decimal 24. |

### Clear a single bit

Turn off one flag bit (e.g. clear an interrupt-pending bit) while leaving the rest of the register alone.

| Keys | Display | What happens |
|---|---|---|
| `HEX` **[F]** **[F]** `ENTER` | `FFh` | HEX mode. Type F F (softkeys), ENTER: 0xFF in Y. |
| `0` **[↰]** `CB` | `FEh` | CB clears bit 0: FF becomes FE (hex), decimal 254. |

### Build a bitfield mask

Get the AND mask for a multi-bit register field, e.g. a 4-bit field starting at bit 8.

| Keys | Display | What happens |
|---|---|---|
| `8` `ENTER` `4` **[↰]** `MSK` | `3,840` | DEC mode. Y = shift 8, X = width 4. MSK gives 3840. |
| `HEX` | `F00h` | HEX shows the mask as F00: four 1-bits starting at bit 8. |

### Subnet size of a /26

Find how many usable hosts a /26 network holds and its netmask when planning a subnet.

| Keys | Display | What happens |
|---|---|---|
| `26` `NET` | `62` | NET: X = 62 usable hosts; Y = netmask 4294967232 (0xFFFFFFC0 = 255.255.255.192). |

### Round an address up to alignment

Align a buffer address or size up to the next multiple of a boundary such as a 16-byte cache line or DMA block.

| Keys | Display | What happens |
|---|---|---|
| `4099` `ENTER` `16` **[↱]** `ALN` | `4,112` | DEC mode. Y = address 4099 (0x1003), X = alignment 16. ALN returns 4112 (0x1010). |

### Swap endianness of a 32-bit word

Convert a word between little-endian and big-endian (network byte order) when reading a packet or register dump.

| Keys | Display | What happens |
|---|---|---|
| `HEX` `12345678` | `12345678` | HEX mode. Type 12345678 (hex). |
| **[↱]** `SWP` | `78563412h` | SWP reverses the bytes (32-bit word): 78563412 (hex), decimal 2018915346. |

### Count the set bits

Count the 1-bits in a word, e.g. a parity check, a population of enabled channels, or a Hamming weight.

| Keys | Display | What happens |
|---|---|---|
| `HEX` **[B]** **[E]** **[E]** **[F]** | `BEEF` | HEX mode. Type B E E F (softkeys): 0xBEEF. |
| **[↰]** `#B` | `Dh` | #B counts the 1-bits in 0xBEEF: 3+3+3+4 = 13, shown as D in HEX. |

### Modular exponentiation (RSA)

Compute 4¹³ mod 497 using fast square-and-multiply.

| Keys | Display | What happens |
|---|---|---|
| `4` `ENTER` `13` `ENTER` `497` | `497` | Push base 4, exponent 13, modulus 497. |
| **[↰]** `MOD^` | `445` | → MOD^ computes 4¹³ mod 497 = 445. |

## Complete Function Reference

Every reachable operation on the SC-16 keypad (95 functions), grouped by category.

### Arithmetic

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `√𝑥` | **Square root** | Square root of X; replaces X. | `144 √𝑥 → 12` |
| **[↰]** `𝑥²` | **Square** | X squared; replaces X. | `12 𝑥² → 144` |
| **[↱]** `2ˣ` | **2 to the x** | 2 raised to X; replaces X. | `10 2ˣ → 1024` |
| **[↰]** `𝑦ˣ` | **Power yˣ** | Y raised to the power X; result in X, stack drops. | `2 ENTER 10 𝑦ˣ → 1024` |
| **[↱]** `𝑥⁻¹` | **Reciprocal** | 1÷X; replaces X. | `8 𝑥⁻¹ → 0.125` |
| `log₂` | **Log base 2** | Base-2 logarithm of X; replaces X. Error if X ≤ 0. | `1024 log₂ → 10` |
| **[↰]** `RND` | **Round** | Rounds the stored value in X to the precision set by DISP (e.g. in FIX 2, π becomes 3.14). | — |
| `+/-` | **Change sign** | Negates X (or the exponent while entering). | `5 +/- → −5` |
| `÷` | **Divide** | Y÷X; result in X, stack drops. | `5 ENTER 3 ÷ → 1.6667` |
| `×` | **Multiply** | Y×X; result in X, stack drops. | `6 ENTER 7 × → 42` |
| `-` | **Subtract** | Y−X; result in X, stack drops. | `10 ENTER 4 − → 6` |
| `MOD` | **Modulo** | Y mod X (floored); result in X, stack drops. | `17 ENTER 5 MOD → 2` |
| **[↰]** `÷R` | **Integer divide** | Integer quotient and remainder of Y÷X: quotient in X, remainder in Y. | `17 ENTER 5 ÷R → X 3 (quotient), Y 2 (remainder)` |
| `+` | **Add** | Y+X; result in X, stack drops. | `5 ENTER 3 + → 8` |

### Base

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `HEX` | **HEX mode** | Switch entry and display to hexadecimal; softkeys A–F become digits. | — |
| **[↰]** `DEC` | **DEC mode** | Switch entry and display to decimal. | — |
| **[↱]** `BIN` | **BIN mode** | Switch entry and display to binary. | — |
| **[↰]** `OCT` | **OCT mode** | Switch entry and display to octal. | — |

### IEEE-754

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `FLT` | **FLT (float32 bits)** | Float in X → its 32-bit IEEE-754 bit pattern; an integer pattern (≥0x800000) → float. | `1 FLT → 1065353216 (3F800000h)` |
| **[↰]** `F16` | **F16 (half bits)** | Value in X → its 16-bit IEEE half-precision bit pattern. Error above 65504. | `1 F16 → 15360 (3C00h)` |
| **[↱]** `F64` | **F64 (double hi word)** | Value in X → upper 32 bits of its IEEE-754 double pattern. | `1 F64 → 1072693248 (3FF00000h)` |

### Bitwise

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `≪` | **Shift left** | Y shifted left by X bits; result in X, stack drops. | `1 ENTER 4 ≪ → 16` |
| `≫` | **Shift right (logical)** | Y shifted right by X bits, zero fill; result in X, stack drops. | `256 ENTER 4 ≫ → 16` |
| **[↰]** `ASR` | **Arithmetic shift right** | Y shifted right by X bits keeping the sign; result in X, stack drops. | `16 +/- ENTER 2 ASR → −4` |
| **[↱]** `ROR` | **Rotate (1 bit)** | Rotates X one bit within the word size (engine rotates toward the high bit); replaces X. | `2147483649 ROR → 3` |
| **[↰]** `MSK` | **Field mask** | Builds mask of X bits shifted left by Y; result in X, stack drops. | `8 ENTER 4 MSK → 3840 (F00h)` |
| **[↱]** `SWP` | **Byte swap** | Reverses byte order of X in the word size; replaces X. | `305419896 SWP → 2018915346` |
| `&` | **AND** | Y AND X; result in X, stack drops. | `12 ENTER 10 & → 8` |
| **[↰]** `~&` | **NAND** | NOT(Y AND X); result in X, stack drops. | `12 ENTER 10 ~& → −9` |
| **[↱]** `~` | **NOT** | One's complement of X in the word size; replaces X. | `5 ~ → −6` |
| `\|` | **OR** | Y OR X; result in X, stack drops. | `12 ENTER 10 \| → 14` |
| **[↰]** `~\|` | **NOR** | NOT(Y OR X); result in X, stack drops. | `12 ENTER 10 ~\| → −15` |
| `⊕` | **XOR** | Y XOR X; result in X, stack drops. | `12 ENTER 10 ⊕ → 6` |
| **[↰]** `NEG` | **Two's complement negate** | Negates X as a word-size integer; replaces X. | `5 NEG → −5` |
| **[↱]** `XNOR` | **XNOR** | NOT(Y XOR X); result in X, stack drops. | `12 ENTER 10 XNOR → −7` |
| **[↰]** `SB` | **Set bit** | Sets bit X of value Y; result in X, stack drops. | `16 ENTER 3 SB → 24` |
| **[↰]** `CB` | **Clear bit** | Clears bit X of value Y; result in X, stack drops. | `255 ENTER 0 CB → 254` |
| **[↱]** `B?` | **Test bit** | 1 if bit X of Y is set, else 0; result in X, stack drops. | `5 ENTER 2 B? → 1` |
| **[↰]** `#B` | **Population count** | Number of 1 bits in X (word size); replaces X. | `255 #B → 8` |
| **[↱]** `CLZ` | **Count leading zeros** | Leading zero bits of X in the word size; replaces X. | `1 CLZ → 31` |

### Number theory

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `GCD` | **GCD** | Greatest common divisor of Y and X. | `48 ENTER 36 GCD → 12` |

### Memory

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `STO` | **Store** | Opens register prompt; next letter key stores X in that register. | `42 STO A, C, RCL A → 42` |
| `RCL` | **Recall** | Opens register prompt; next letter key pushes that register onto the stack. | `RCL A → stored value` |
| **[↱]** `ALN` | **Align up** | Rounds address Y up to multiple of X; if Y=0 rounds X up to next power of two. | `4099 ENTER 16 ALN → 4112` |

### Workspace

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `EQN` | **EQN** | Opens equation list. | — |
| **[↰]** `MODES` | **MODES** | Opens the modes menu (word size, signed/unsigned, display options) via softkeys. | — |
| **[↱]** `▦` | **Lookup table** | Opens the SC-16 lookup/reference table browser. | — |
| **[↰]** `CLEAR` | **CLEAR** | Opens clear menu (stack, registers, etc.). | — |
| **[↱]** `SOLVE` | **SOLVE** | Opens the solver for the current equation. | — |
| **[↱]** `FLAGS` | **FLAGS** | Opens status flags menu. | — |
| **[↰]** `?` | **Quiz** | Opens the built-in practice quiz. | — |
| **[↰]** `REGS` | **REGS** | Opens the register viewer. | — |

### Display

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `DISP` | **DISP** | Sets display precision & format: FIX (n decimals), SCI (scientific), ENG (×10³ⁿ), or ALL (full precision). FIX/SCI/ENG prompt for 0–9 digits. | — |
| **[↱]** `SHOW` | **SHOW** | Temporarily shows X at full precision. | — |
| **[↰]** `↑` | **Scroll up** | Scrolls the display/menu up. | — |
| **[↰]** `↓` | **Scroll down** | Scrolls the display/menu down. | — |

### Embedded

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `BPS` | **UART baud divisor** | Y÷(16×X) rounded: clock Y, baud X. Empty opens BPS solver. | `16000000 ENTER 9600 BPS → 104` |
| **[↱]** `PWM` | **PWM / timer** | With Z=clock, Y=prescaler, X=period: Z÷(Y×X). With two values: Y÷X. Empty opens PWM solver. | `72000000 ENTER 72 ENTER 1000 PWM → 1000 Hz` |

### Network

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `NET` | **CIDR subnet** | Prefix length X → netmask (Y) and usable hosts (X). | `26 NET → X 62 hosts, Y 4294967232 mask` |

### Checksum

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `CRC` | **CRC-32** | CRC-32 (reflected, 0xEDB88320) of X as 4 little-endian bytes; replaces X. | `305419896 CRC → 2943190994` |

### Analog

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `Fcut` | **RC cutoff** | 1÷(2π·Y·X) in Hz (R=Y, C=X); result in X, stack drops. | `1000 ENTER 0.0001 Fcut → 1.5915 Hz` |
| **[↱]** `DAC` | **DAC voltage** | Y×X÷4095: output volts for 12-bit code X and reference Y. | `3.3 ENTER 2048 DAC → 1.6504` |
| **[↰]** `τ` | **RC time constant** | Y×X (R·C) in seconds; result in X, stack drops. With nothing entered opens the TAU solver. | `10000 ENTER 0.0001 τ → 1 s` |
| **[↰]** `ADC` | **ADC step** | Y÷2^X: LSB size for reference Y and N=X bits. Empty opens ADC solver. | `3.3 ENTER 12 ADC → 0.000806` |

### Stack

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `ENTER` | **ENTER** | Copies X into Y (stack lifts), ends number entry. | `5 ENTER 3 + → 8` |
| **[↰]** `LAST𝑥` | **Last X** | Pushes the X value used by the previous operation. | `5 ENTER 3 + LASTx → 3` |
| `𝑥⇄𝑦` | **Swap X↔Y** | Exchanges X and Y. | `2 ENTER 3 𝑥⇄𝑦 → X=2, Y=3` |
| **[↰]** `R↓` | **Roll down** | Rolls stack down: X gets Y, T gets old X. | `1 ENTER 2 ENTER 3 R↓ → X=2` |
| **[↱]** `R↑` | **Roll up** | Rolls stack up: X gets old T, Y gets old X. | `1 ENTER 2 ENTER 3 ENTER 4 R↑ → X=1` |

### Entry

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `E` | **EEX** | Enters exponent of ten while typing a number. | `1.5 E 3 → 1500` |
| `<-` | **Backspace** | Deletes last typed digit; if not typing, clears X. | `123 ← → 12` |
| `C` | **C (clear X)** | Clears X (or aborts number entry / cancels an error). | — |
| `.` | **Decimal point** | Enters a decimal point while typing. | `3 . 5 ENTER 2 × → 7` |

### Program

| Key | Function | Description | Verified Example |
|---|---|---|---|
| `XEQ` | **XEQ** | Execute a named/labelled program or function. | — |
| **[↰]** `FN=` | **FN=** | Define/edit a function equation. | — |

### Encoding

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `ASC` | **ASCII** | Low 7 bits of X (ASCII code); replaces X. | `200 ASC → 72 (H)` |
| **[↰]** `GRAY` | **Gray encode** | Binary → Gray code (X XOR X>>1); replaces X. | `5 GRAY → 7` |
| **[↱]** `BIN` | **Gray decode (BIN)** | Gray code → binary; replaces X. | `7 BIN(g) → 5` |

### Timing

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `▸ms` | **▸ms** | Seconds → milliseconds (×1000); replaces X. | `0.25 ▸ms → 250` |
| **[↱]** `▸μs` | **▸μs** | Seconds → microseconds (×10⁶); replaces X. | `0.0025 ▸μs → 2500` |
| **[↰]** `▸cyc` | **▸cyc** | Clock-cycle count passthrough (X unchanged, must be ≥ 0). | `1000 ▸cyc → 1000` |
| **[↱]** `▸ns` | **▸ns** | Frequency in Hz → period in ns (10⁹÷X); replaces X. | `16000000 ▸ns → 62.5` |
| **[↱]** `EPO` | **Unix epoch → days** | Seconds in X → days (÷86400); replaces X. | `172800 EPO → 2` |

### Data size

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `▸B` | **▸B** | Bits → bytes (÷8); replaces X. | `64 ▸B → 8` |
| **[↱]** `▸bit` | **▸bit** | Bytes → bits (×8); replaces X. | `8 ▸bit → 64` |
| **[↰]** `▸KiB` | **▸KiB** | Bytes → KiB (÷1024); replaces X. | `4096 ▸KiB → 4` |
| **[↱]** `▸MiB` | **▸MiB** | Bytes → MiB (÷1024²); replaces X. | `5242880 ▸MiB → 5` |
| **[↰]** `▸GiB` | **▸GiB** | Bytes → GiB (÷1024³); replaces X. | `3221225472 ▸GiB → 3` |
| **[↱]** `▸TiB` | **▸TiB** | Bytes → TiB (÷1024⁴); replaces X. | `549755813888 ▸TiB → 0.5` |

### System

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `OFF` | **OFF** | Powers the calculator off. | — |

### Mode

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↱]** `UNS` | **Unsigned view** | Reinterprets X as an unsigned word-size integer; replaces X. | `1 +/- UNS → 4294967295` |
| **[↱]** `WSZ` | **Word size** | Sets word size to X (8, 16, 32 or 64 bits). | — |
| **[↱]** `OVF` | **Overflow status** | 1 if X does not fit the word size, else 0; replaces X. | `3000000000 OVF → 1` |

### Fixed-point

| Key | Function | Description | Verified Example |
|---|---|---|---|
| **[↰]** `Q.n` | **Q format** | Y×2^X rounded: converts to Qn fixed point with X fraction bits; result in X. | `1.5 ENTER 8 Q.n → 384` |
| **[↱]** `FXP` | **Fixed-point scale** | Same as Q.n: round(Y×2^X); result in X, stack drops. | `1.25 ENTER 4 FXP → 20` |

## Companion App, Firmware & Support

- **iOS & Apple Watch App:** [Download StackCalc on the App Store ↗](https://apps.apple.com/app/id6801788040) — same RPN engine, softkeys, and tutorials in your pocket.
- **Printable Reference Insert:** [Download SC-16 One-Sheet Insert (PDF)](../downloads/sc16_reference_sheet_letter.pdf)
- **Firmware Updates (`.uf2`):** [How to Flash New V2 Firmware](../firmware.md) · [Firmware Directory on GitHub ↗](https://github.com/abagher2/stackcalc/tree/main/firmware)
- **More Manuals & Downloads:** [Free PDF Downloads](../downloads.md)
- **Need help or replacement parts?** [Support & Contact](../support.md)
