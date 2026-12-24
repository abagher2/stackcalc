---
title: Firmware & UF2 Updates
description: How to download StackCalc V2 firmware binaries (.uf2) and flash your calculator over USB-C.
---

# StackCalc Firmware & UF2 Updates

A single unified firmware binary (**`WatchCalcFirmware_RP2350.uf2`**) supports **all StackCalc Hardware V2 models** (`SC-32`, `SC-6`, and the 9 domain models) — switch models anytime with **`↰` + `MODES`**.

> **Note:** Legacy V1 firmware is deprecated. Only V2 firmware is actively published and supported.

---

## 1. Download the Firmware Binary (`.uf2`)

Prebuilt `.uf2` binaries are published in the `firmware/` directory of our GitHub repository:

- **Firmware Directory on GitHub:** [`github.com/abagher2/stackcalc/tree/main/firmware` ↗](https://github.com/abagher2/stackcalc/tree/main/firmware)
- **Direct `.uf2` Download:** [`WatchCalcFirmware_RP2350.uf2` ↗](https://github.com/abagher2/stackcalc/raw/main/firmware/WatchCalcFirmware_RP2350.uf2)

---

## 2. Put Your Calculator into UF2 Bootloader Mode (`RP2350`)

Use **either** method below to mount the **`RP2350`** USB drive on your computer:

### Option A: USB Bridge Command *(No Disassembly Required)*

1. Turn the calculator **ON** by pressing **`C`**.
2. Press and hold **`C` + `F1`** *(the leftmost top softkey directly under the LCD)* to activate USB Bridge mode (15-second host attach window).
3. Plug a **USB-C data cable** *(not a charge-only cable)* between the calculator and your computer.
4. Trigger the UF2 bootloader over USB serial:
   - **macOS:** `echo BOOTSEL > /dev/cu.usbmodem*`
   - **Linux:** `echo BOOTSEL > /dev/ttyACM0`
   - **Any OS with `picotool`:** `picotool reboot -f -u`

### Option B: Physical `BOOT` Button *(Works Even If Firmware Won't Boot)*

1. Place the calculator **face down** on a soft cloth. Slide off the top cap and gently slide out the PCB **face down**.
   > **Important:** **Never mash or press down on the front keys** to pull or seat the PCB — pressing keys dents the tactile domes.
2. Remove the CR2032 coin cell if preferred.
3. **Hold down the rear `BOOT` tactile button** on the PCB while plugging in a **USB-C data cable** to your computer, then release the button.

---

## 3. Flash the `.uf2` File

1. Confirm a USB drive named **`RP2350`** appears on your computer (Finder, File Explorer, or `/media`).
2. **Drag and drop** (or copy) `WatchCalcFirmware_RP2350.uf2` onto the **`RP2350`** drive:
   - **macOS:** `cp -X WatchCalcFirmware_RP2350.uf2 /Volumes/RP2350/`
   - **Linux:** `cp WatchCalcFirmware_RP2350.uf2 /media/$USER/RP2350/`
   - **Windows:** Drag `WatchCalcFirmware_RP2350.uf2` onto the `RP2350` drive in File Explorer.
3. As soon as the copy finishes, the **`RP2350`** drive unmounts and your calculator automatically reboots into the new firmware.
4. Unplug the USB-C cable, re-insert the CR2032 coin cell (**flat `+` side up**) if removed, slide the PCB back into the chassis **face down**, and snap on the top cap.

> **Continuous Memory:** Standard `.uf2` updates preserve your saved stack, registers, and equations. To factory-reset memory at any time, press **`↰` + `C` (`CLEAR`)** → **`CLALL`**.
