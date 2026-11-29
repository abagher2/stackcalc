#!/usr/bin/env python3
"""
Bridges in Mathematics — Hands-On 3D Block & SC-6 Lab (Grades 3–5 Edition)
Complete 8-Unit / 32-Lesson Dataset (Lessons 1.1–8.4) Curated Specifically for Use with StackCalc 3D Block Studios:
  - Units 1–3 (Lessons 1.1–3.4): Place Value Studio (PLACE-01 — 6×2 Whole & Decimal Trays, Digit Blocks [0]–[9] & Gold [+1] Carry Tokens)
  - Units 4–6 (Lessons 4.1–6.4): Prime Factor Studio (PRIME-01 — Logarithmic Prime Towers [2],[3],[5],[7], Venn Tray & A1..A6/B1..B5 Ratio/Tape Lid)
  - Units 7–8 (Lessons 7.1–8.4): 84 mm Fraction Studio (FRAC-01 — Proportional 84.0 mm Fraction Towers 1 Whole to 1/12 & Twin Comparator Lid)

Every unit introduction, section story paragraph, and worked example is grounded in relatable student life
(trading cards, arcade tickets, pizza parties, smoothies, skateboards, LEGO gears, track stopwatches,
3D printing, dog-shelter drives, and campouts)—showing how students start out uncertain in a realistic
situation, discover why the math works by building it with the physical blocks, and verify on the SC-6.
"""

from __future__ import annotations

import copy
from typing import Any, Dict, List

from bridges_curriculum_compiler import compile_grade_dataset
from bridges_g3_data import G3_UNITS_SPEC
from bridges_g4_data import G4_UNITS_SPEC
from bridges_g5_data import G5_UNITS_SPEC

RAW_BY_GRADE: Dict[int, List[Dict[str, Any]]] = {
    3: G3_UNITS_SPEC,
    4: G4_UNITS_SPEC,
    5: G5_UNITS_SPEC,
}


def _find_raw_module(grade: int, sec_num: str) -> Dict[str, Any]:
    for u in RAW_BY_GRADE[grade]:
        for m in u["modules"]:
            if m["sec_num"] == sec_num:
                return copy.deepcopy(m)
    raise KeyError(f"Module {sec_num} not found in Grade {grade}")


# Detailed lesson-by-lesson 3D Block Studio instructions, Bridges citations, diagram keys,
# motivating student story paragraphs, and relatable block-first worked examples for all 32 lessons (1.1–8.4).
LESSON_BLOCK_BLUEPRINTS: Dict[str, Dict[str, Any]] = {
    # =========================================================================
    # UNIT 1: PLACE VALUE STUDIO (PLACE-01) — MAKE-TEN, OPEN LINES, GIVE & TAKE & REGROUPING
    # =========================================================================
    "1.1": {
        "source": (3, "1.1"),
        "bridges_ref": "Bridges G3 U1 M1–M2 • PLACE-01 Tray",
        "diagram_key": "1.1",
        "kit_id": "PLACE-01",
        "kit_name": "Place Value Studio",
        "asset_png": "place_value_regrouping.png",
        "block_setup": "1. Setup: Place the 6×2 Whole-Number Tray on your desk. Put Digit Block [8] in Row A Ones and [7] in Row B Ones.",
        "block_action": "2. Block Action -> Make-Ten: Split [7] into 2 + 5 so 8 + 2 completes a full 10; snap a Gold [+1] Carry Token into Tens and place [5] in Ones -> [1][5] = 15!",
        "methods": ("PLACE-01 Tray Make-Ten & Gold [+1] Token", "Doubles & Near-Doubles (7 + 7 + 1)", "Addition Table Even/Odd Pairing"),
        "ex1_prob": "Leo has 8 monster trading cards in his top binder page and 7 cards in his bottom page (each full page holds 10 cards). How many cards does he have in all?",
        "ex1_w1": "Make-Ten Tray Build (8 + 7): Place [8] in Row A and [7] in Row B. Slide 2 cards from 7 into the top page so 8 + 2 fills a 10-page -> snap a Gold [+1] Carry Token into Tens and leave [5] in Ones -> [1][5] = 15 cards!",
        "ex1_keys": ["▦", "8", "ENTER", "7", "+"],
        "check_a": "SC-6 Check: Press [▦] (10-Frame Mode) 8 [ENTER] 7 [+] to see Make-Ten (10 + 5 = 15) on the 10-frames, or 7 [ENTER] [+] 1 [+] for Double 7 + 1!",
        "ex2_prob": "Priya places 9 tomato seedlings in the top ten-slot seedling tray and 7 seedlings in the bottom tray. How many seedlings does she have in all?",
        "ex2_w1": "Make-Ten Tray Build (9 + 7): Place [9] in Row A and [7] in Row B. Move 1 seedling from 7 to 9 to complete a full 10-tray -> snap a Gold [+1] Carry Token into Tens with [6] left in Ones -> [1][6] = 16 seedlings!",
        "ex2_keys": ["▦", "9", "ENTER", "7", "+"],
        "check_b": "SC-6 Check: Press [▦] (10-Frame Mode) 9 [ENTER] 7 [+] to watch 1 counter complete a full 10-frame (10 + 6 = 16)!",
        "story_para": (
            "Picking up his binder from the living-room rug, Leo looked at the next pair of pages—9 cards in the top 10-pocket "
            "sheet and 7 cards in the bottom sheet—and saw 1 empty pocket staring right at him in the top sheet. As soon as he slid "
            "1 card from the bottom sheet of 7 into that empty pocket and modeled it on the Place Value tray by snapping a Gold [+1] "
            "Carry Token into the Tens column with [6] left in Ones, he didn't have to count on his fingers at all: 9 + 7 was just "
            "10 + 6 = 16, verified on the SC-6!"
        ),
    },
    "1.2": {
        "source": (3, "1.3"),
        "bridges_ref": "Bridges G3 U1 M3 • PLACE-01 Tray",
        "diagram_key": "1.2",
        "kit_id": "PLACE-01",
        "kit_name": "Place Value Studio",
        "asset_png": "place_value_regrouping.png",
        "block_setup": "1. Setup: Place [4][8] (4 Tens, 8 Ones) in Top Row A and [3][5] (3 Tens, 5 Ones) in Bottom Row B of the Whole-Number Tray.",
        "block_action": "2. Block Action -> Open Number Line: Combine Tens (4 + 3 = 7 Tens = 70) and Ones (8 + 5 = 13 Ones); snap a Gold [+1] Token onto Tens -> [8][3] = 83!",
        "methods": ("PLACE-01 Tray Tens/Ones Split & Gold [+1] Token", "Bridges Open Number Line Jumps (+30, +2, +3)", "Adding-Up Subtraction Jumps"),
        "ex1_prob": "At the pizza arcade, Sam won 48 prize tickets on skee-ball and 35 tickets on air hockey. Does he have enough tickets for an 80-ticket mini-skateboard, and how many tickets does he have in all?",
        "ex1_w1": "Tray Build (48 + 35): Place [4][8] in Row A and [3][5] in Row B. Tens sum to 40 + 30 = 70; Ones sum to 8 + 5 = 13 -> place [3] in Ones and snap a Gold [+1] Token onto Tens (7 + 1 = 8 Tens) -> [8][3] = 83 tickets!",
        "ex1_keys": ["f", "LINE", "48", "ENTER", "30", "+", "2", "+", "3", "+"],
        "check_a": "SC-6 Check: Press [f][LINE] (Open Number Line Mode), then 48 [ENTER] 30 [+] 2 [+] 3 [+] to animate jumps right to 83!",
        "ex2_prob": "On a weekend bike-trail ride, Leo starts at Milepost 38 and rides to Milepost 83. How many miles did he ride between the two mileposts?",
        "ex2_w1": "Adding-Up Tray Build (83 - 38): Place [3][8] in Row A. Add +2 Ones to click into [4][0], add +4 Tens (+40) to reach [8][0], plus +3 Ones to reach [8][3] -> total jump = 2 + 40 + 3 = 45 miles!",
        "ex2_keys": ["f", "LINE", "38", "ENTER", "2", "+", "40", "+", "3", "+"],
        "check_b": "SC-6 Check: In [f][LINE] Open Number Line Mode, press 38 [ENTER] 2 [+] 40 [+] 3 [+] -> 83 (and 83 [ENTER] 38 [-] -> 45)!",
        "story_para": (
            "Back at the arcade prize counter with his 48 skee-ball tickets and 35 air-hockey tickets, Sam stopped trying to juggle "
            "the numbers in midair and built [4][8] and [3][5] on the Place Value tray. Seeing 4 tens plus 3 tens make 70 while 8 ones "
            "plus 5 ones made 13—snapping a Gold [+1] Carry Token onto the 7 tens to make [8][3] = 83 tickets—proved he had 3 tickets to "
            "spare for the mini-skateboard! And when Leo used the same tray to hop forward from Milepost 38 to 83 (+2 to 40, +40 to 80, "
            "+3 to 83 = 45 miles), both boys saw why jumping to friendly tens beats counting by ones."
        ),
    },
    "1.3": {
        "source": (3, "3.1"),
        "bridges_ref": "Bridges G3 U3 M1 • PLACE-01 Tray",
        "diagram_key": "1.3",
        "kit_id": "PLACE-01",
        "kit_name": "Place Value Studio",
        "asset_png": "place_value_regrouping.png",
        "block_setup": "1. Setup: Place [1][9][8] in Top Row A and [1][4][7] in Bottom Row B of the 6×2 Whole-Number Tray.",
        "block_action": "2. Block Action -> Give & Take: Transfer +2 Ones from Row B ([1][4][7] -> [1][4][5]) to Row A ([1][9][8] -> [2][0][0]). No blocks left the tray -> 200 + 145 = 345!",
        "methods": ("PLACE-01 Tray Give & Take Transfer (+2 / -2)", "Bridges Open Number Line Compensation", "Landmark Rounding Check (10s & 100s)"),
        "ex1_prob": "For the animal shelter pet-food drive, third graders brought 198 cans and fourth graders brought 147 cans. Estimate the total by rounding, then find the exact number of cans.",
        "ex1_w1": "Give & Take Tray Build (198 + 147): Place [1][9][8] in Row A and [1][4][7] in Row B. Slide +2 cans from Row B's Ones into Row A so Row A clicks into [2][0][0] and Row B becomes [1][4][5] -> add 200 + 145 = [3][4][5] cans!",
        "ex1_keys": ["198", "ENTER", "147", "+", "200", "ENTER", "145", "+", "≠"],
        "check_a": "SC-6 Check: Press 198 [ENTER] 147 [+] (345) and 200 [ENTER] 145 [+] [≠] — flashes NO (0) to prove Give & Take kept the sum equal!",
        "ex2_prob": "At the harvest market, Truck A carries 289 apples and Truck B carries 145 apples. Move apples from Truck B to Truck A to make a friendly 300, then find the total apples.",
        "ex2_w1": "Give & Take Tray Build (289 + 145): Place [2][8][9] in Row A and [1][4][5] in Row B. Transfer +11 (1 Ten + 1 One) from Row B to Row A so Row A clicks into [3][0][0] and Row B becomes [1][3][4] -> 300 + 134 = [4][3][4] apples!",
        "ex2_keys": ["289", "ENTER", "145", "+", "300", "ENTER", "134", "+", "≠"],
        "check_b": "SC-6 Check: Press 289 [ENTER] 145 [+] (434) and 300 [ENTER] 134 [+] [≠] (flashes NO = equal!) to verify your Give & Take transfer!",
        "story_para": (
            "Returning to the two crates of donated dog food—198 cans from third grade and 147 cans from fourth grade—Maya finally "
            "settled her confusion over whether to add 2 or subtract 2 from 147. She physically lifted 2 cans out of the 147-crate "
            "and set them into the 198-crate, then modeled the move on the Place Value tray ([1][9][8] + [1][4][7] -> [2][0][0] + [1][4][5]). "
            "Because no cans ever left the table, she saw immediately why giving +2 to one crate meant taking -2 from the other—"
            "turning a double-carry headache into 200 + 145 = 345 cans!"
        ),
    },
    "1.4": {
        "source": (3, "3.3"),
        "bridges_ref": "Bridges G3 U3 M3 • PLACE-01 Tray",
        "diagram_key": "5.5",
        "kit_id": "PLACE-01",
        "kit_name": "Place Value Studio",
        "asset_png": "place_value_regrouping.png",
        "block_setup": "1. Setup: Place [2][4][6] in Top Row A and [1][7][8] in Bottom Row B across the Hundreds, Tens, and Ones columns.",
        "block_action": "2. Block Action -> Double Carry: 6+8=14 Ones snaps a Gold [+1] Token to Tens (leaving [4]); 4+7+1=12 Tens snaps a 2nd Gold [+1] Token to Hundreds (leaving [2]) -> [4][2][4]!",
        "methods": ("PLACE-01 Tray Double-Carry Gold [+1] Tokens", "Bridges Place-Value Splitting (200+100, 40+70, 6+8)", "Open Number Line Jumps (+100, +70, +8)"),
        "ex1_prob": "The school talent show sold 246 tickets on Friday night and 178 tickets on Saturday night. How many tickets were sold across both nights?",
        "ex1_w1": "Double-Carry Tray Build (246 + 178): On the tray, 6 + 8 = 14 Ones -> place [4] in Ones and snap a Gold [+1] Token onto Tens. Next, 4 + 7 + 1 = 12 Tens -> place [2] in Tens and snap a Gold [+1] Token onto Hundreds (2 + 1 + 1 = [4]) -> [4][2][4] tickets!",
        "ex1_keys": ["f", "LINE", "246", "ENTER", "100", "+", "70", "+", "8", "+"],
        "check_a": "SC-6 Check: In [f][LINE] Open Number Line Mode, press 246 [ENTER] 100 [+] 70 [+] 8 [+] -> 424 (or check in [g][COUNT] Number Rack Mode)!",
        "ex2_w1": "Unbundling Tray Build (524 - 168): Unbundle 1 Ten from [2] Tens into 10 Ones (14 - 8 = [6] Ones); unbundle 1 Hundred from [5] Hundreds into 10 Tens (11 - 6 = [5] Tens, 4 - 1 = [3] Hundreds) -> [3][5][6] cm!",
        "ex2_keys": ["f", "LINE", "524", "ENTER", "100", "-", "60", "-", "8", "-"],
        "check_b": "SC-6 Check: In [f][LINE] Open Number Line Mode, hop back 524 [ENTER] 100 [-] 60 [-] 8 [-] -> 356 (or 524 [ENTER] 168 [-])!",
        "story_para": (
            "Looking back at the scratch paper where he had added 246 Friday talent-show tickets and 178 Saturday tickets to get 314, "
            "Sam built [2][4][6] and [1][7][8] on the Place Value tray to see where the missing 110 tickets had gone. As soon as 6 + 8 "
            "reached 14 Ones, he snapped a bright Gold [+1] Carry Token onto the Tens column; when 4 + 7 + 1 reached 12 Tens, he snapped "
            "a second Gold [+1] Carry Token onto the Hundreds column to get [4][2][4] = 424 tickets—making every carry impossible to overlook!"
        ),
    },
    # =========================================================================
    # UNIT 2: PLACE VALUE STUDIO (PLACE-01) — 10x SHIFTS, CONSTANT DIFFERENCE & MULTIPLES OF 10
    # =========================================================================
    "2.1": {
        "source": (4, "4.1"),
        "bridges_ref": "Bridges G4 U4 M1 • PLACE-01 6-Col Tray",
        "diagram_key": "5.5",
        "kit_id": "PLACE-01",
        "kit_name": "Place Value Studio",
        "asset_png": "place_value_regrouping.png",
        "block_setup": "1. Setup: Use all 6 sockets of the Whole-Number Tray (Hundred-Thousands down to Ones). Place [3][9][9][6] in Row A and [2][4][5][8] in Row B.",
        "block_action": "2. Block Action -> Give & Take + 10× Shift: Slide +4 from Row B to Row A so [3][9][9][6] clicks into [4][0][0][0] + [2][4][5][4] = [6][4][5][4]! Sliding any digit 1 socket left multiplies by 10!",
        "methods": ("PLACE-01 Tray Give & Take (+4 / -4) & Gold [+1] Tokens", "Standard Column Addition with Carry Tokens", "Midpoint Digit Test & Gold [+1] Rounding Token"),
        "ex1_prob": "A comic-book convention had 3,996 visitors on Morning Pass A and 2,458 on Afternoon Pass B. Find the morning-plus-afternoon total, and round the two-day attendance of 64,839 visitors to the nearest 1,000 and 10,000.",
        "ex1_w1": "Tray Build (3,996 + 2,458 & Rounding 64,839): Transfer +4 from [2][4][5][8] to [3][9][9][6] on the tray -> [4][0][0][0] + [2][4][5][4] = [6][4][5][4]! To round [6][4][8][3][9] to thousands, Hundreds is [8] (≥5) -> snap a Gold [+1] Token onto Thousands -> [6][5][0][0][0]!",
        "ex1_keys": ["NUM", "3996", "ENTER", "2458", "+", "4000", "ENTER", "2454", "+", "≠"],
        "check_a": "SC-6 Check: In [NUM] (Whole-Number Mode), press 3996 [ENTER] 2458 [+] (6,454) and 4000 [ENTER] 2454 [+] [≠] -> NO (equal)!",
        "ex2_w1": "Multi-Column Carry Build (38,475 + 42,860): Place [3][8][4][7][5] in Row A and [4][2][8][6][0] in Row B. Snap Gold [+1] Carry Tokens left from Tens (7+6=13), Hundreds (4+8+1=13), and Thousands (8+2+1=11) -> [8][1][3][3][5] fans!",
        "ex2_keys": ["NUM", "38475", "ENTER", "42860", "+"],
        "check_b": "SC-6 Check: In [NUM] (Whole-Number Mode), press 38475 [ENTER] 42860 [+] -> 81,335 (and check 10× shifts with 4 [f][10ˣ] -> 10,000)!",
        "story_para": (
            "Looking back at the stadium scoreboard that flashed 64,839 soccer fans, Marcus placed [6][4][8][3][9] across the five "
            "right sockets of the 6-column Place Value tray to settle which digit decides when rounding. On the tray, the rule was "
            "visual: whatever socket you are rounding to, you look one socket to its right! For Thousands ([4]), the neighbor to the "
            "right is [8] (≥5), which snaps a Gold [+1] Token onto [4] to make 65,000; for Ten-Thousands ([6]), the neighbor to the "
            "right is [4] (<5), so it stays 60,000!"
        ),
    },
    "2.2": {
        "source": (4, "4.2"),
        "bridges_ref": "Bridges G4 U4 M2 & G3 U3 M2 • PLACE-01",
        "diagram_key": "1.5",
        "kit_id": "PLACE-01",
        "kit_name": "Place Value Studio",
        "asset_png": "place_value_regrouping.png",
        "block_setup": "1. Setup: Place [5][0][0][0] in Top Row A and [2][6][4][7] in Bottom Row B of the 6×2 Whole-Number Tray.",
        "block_action": "2. Block Action -> Constant Difference vs. Unbundling: Shift BOTH rows down by -1 on the tray to [4][9][9][9] - [2][6][4][6] — every top digit is [9], so subtract with ZERO borrows -> [2][3][5][3]!",
        "methods": ("PLACE-01 Constant Difference (-1 Shift to All [9]s)", "PLACE-01 Tray Unbundling Across Zeros", "Open Number Line Adding-Up Check"),
        "ex1_prob": "Sam has 5,000 points on his arcade swipe card and spends 2,647 points on a wireless gaming headset. How many points are left on his card, and how many more fans attended a 14,255-seat arena than a 9,780-seat gym?",
        "ex1_w1": "Constant Difference Tray Build (5,000 - 2,647): Decrease BOTH Row A and Row B by 1 on the tray -> Row A becomes [4][9][9][9] and Row B becomes [2][6][4][6]. Subtract column-by-column with zero borrows: 9-6=3, 9-4=5, 9-6=3, 4-2=2 -> [2][3][5][3] points left!",
        "ex1_keys": ["5000", "ENTER", "2647", "-", "4999", "ENTER", "2646", "-", "≠"],
        "check_a": "SC-6 Check: Press 5000 [ENTER] 2647 [-] (2,353) and 4999 [ENTER] 2646 [-] [≠] — flashes NO (0) to prove Constant Difference!",
        "ex2_w1": "Constant Difference Tray Build (10,000 - 6,385): Shift both numbers by -1 on the tray to [9][9][9][9] - [6][3][8][4] = [3][6][1][5] cans (or add up on the tray: 6,385 + 15 = 6,400; + 600 = 7,000; + 3,000 = 10,000 -> 3,615 cans)!",
        "ex2_keys": ["f", "LINE", "6385", "ENTER", "15", "+", "600", "+", "3000", "+"],
        "check_b": "SC-6 Check: In [f][LINE] Open Number Line Mode, add up 6385 [ENTER] 15 [+] 600 [+] 3000 [+] -> 10,000 (or 9999 [ENTER] 6384 [-] -> 3,615)!",
        "story_para": (
            "Returning to his 5,000-point arcade card and the 2,647-point gaming headset, Sam put away his smudged scratch paper "
            "and built [5][0][0][0] and [2][6][4][7] on the Place Value tray. Maya showed him that if you take 1 point away from "
            "BOTH numbers (5,000 -> 4,999 and 2,647 -> 2,646), the gap between them doesn't change at all—and every zero on top turns "
            "into a [9]! Sam subtracted [4][9][9][9] - [2][6][4][6] = 2,353 in five seconds without a single borrow!"
        ),
    },
    "2.3": {
        "source": (3, "7.1"),
        "bridges_ref": "Bridges G3 U7 M1 • PLACE-01 Tray",
        "diagram_key": "2.5",
        "kit_id": "PLACE-01",
        "kit_name": "Place Value Studio",
        "asset_png": "place_value_regrouping.png",
        "block_setup": "1. Setup: Place Digit Block [6] in the Tens socket and [0] in the Ones socket ([6][0] = 6 Tens) of the Whole-Number Tray.",
        "block_action": "2. Block Action -> Multiples of 10: Multiply 4 × 6 Tens = 24 Tens. Place [4] in the Tens socket and snap 2 Gold [+1] Carry Tokens into Hundreds -> [2][4][0] = 240!",
        "methods": ("PLACE-01 Tens-Socket Regrouping (24 Tens = 240)", "Associative Factoring: 4 × (6 × 10) = (4 × 6) × 10", "Two-Step Associative Grouping"),
        "ex1_prob": "For the tournament tables, Leo unpacks collector tins that hold 60 trading cards each and jumbo decks that hold 50 cards each. How many cards are in 4 collector tins (4 × 60) and in 6 jumbo decks (6 × 50)?",
        "ex1_w1": "Tens-Socket Build (4 × 60 and 6 × 50): For 4 × 60, multiply 4 × 6 Tens = 24 Tens -> place [4] in Tens and snap 2 Gold [+1] Tokens into Hundreds -> [2][4][0] = 240. For 6 × 50, 6 × 5 Tens = 30 Tens -> snap 3 Gold [+1] Tokens into Hundreds -> [3][0][0] = 300!",
        "ex1_keys": ["4", "ENTER", "6", "×", "1", "f", "10ˣ", "×"],
        "check_a": "SC-6 Check: Press 4 [ENTER] 6 [×] (24 Tens) 1 [f][10ˣ] [×] -> 240 (and 6 [ENTER] 5 [×] 1 [f][10ˣ] [×] -> 300)!",
        "ex2_w1": "Tens-Socket Build (8 × 40): Place [4][0] (4 Tens) on the PLACE-01 tray. Multiply 8 × 4 Tens = 32 Tens -> place [2] in Tens, [0] in Ones, and snap 3 Gold [+1] Carry Tokens into Hundreds -> [3][2][0] jellyfish!",
        "ex2_keys": ["8", "ENTER", "4", "×", "1", "f", "10ˣ", "×"],
        "check_b": "SC-6 Check: Press 8 [ENTER] 4 [×] (32 Tens) 1 [f][10ˣ] [×] -> 320!",
        "story_para": (
            "To settle whether 6 jumbo decks of 50 cards (6 × 50) was 30 or 300, Leo placed [5] in the Tens socket and [0] in the "
            "Ones socket ([5][0] = 5 Tens) on the Place Value tray. Multiplying 6 groups of 5 Tens gave 30 Tens—which snapped 3 Gold "
            "[+1] Carry Tokens into the Hundreds socket and left [0] in Tens and [0] in Ones ([3][0][0] = 300 cards)!"
        ),
    },
    "2.4": {
        "source": (4, "2.1"),
        "bridges_ref": "Bridges G4 U2 M1 • PLACE-01 Tray",
        "diagram_key": "2.5",
        "kit_id": "PLACE-01",
        "kit_name": "Place Value Studio",
        "asset_png": "place_value_regrouping.png",
        "block_setup": "1. Setup: Multiply non-zero digits first (3 × 4 = 12), then shift left 2 sockets on the PLACE-01 tray for Tens × Tens = Hundreds ([1][2][0][0] = 1,200).",
        "block_action": "2. Block Action -> Partial-Product Regrouping: For 6 × 145, place partial products 600 ([6][0][0]), 240 ([2][4][0]), and 30 ([3][0]) on the tray and sum columns to [8][7][0] = 870!",
        "methods": ("PLACE-01 Socket Shift (×100) & Partial-Product Sum", "Bridges 3-Part Open Array (100 + 40 + 5)", "Associative Factoring ((3×4) × (10×10))"),
        "ex1_prob": "Setting up the gym for the science fair, Priya arranges folding chairs in (a) 30 rows of 40 and (b) 50 rows of 60, then counts LEDs in (c) 6 electronics kits with 145 LEDs per kit. Find all three totals.",
        "ex1_w1": "Socket-Shift & Partial-Product Build (30 × 40, 50 × 60, and 6 × 145): On the tray, 30 × 40 shifts 3 × 4 = 12 two sockets left -> [1][2][0][0]; 50 × 60 shifts 5 × 6 = 30 two sockets left -> [3][0][0][0]. For 6 × 145, sum [6][0][0] + [2][4][0] + [3][0] = [8][7][0]!",
        "ex1_keys": ["30", "ENTER", "40", "f", "RECT", "6", "ENTER", "145", "×"],
        "check_a": "SC-6 Check: Press 30 [ENTER] 40 [f][RECT] (Open Array Rectangle Mode -> Area X: 1,200, Perim Y: 140), and 6 [ENTER] 145 [×] -> 870!",
        "ex2_prob": "The city library installs 8 new bookcases in the youth room, and each bookcase holds 236 books. How many books do the 8 bookcases hold in all?",
        "ex2_w1": "Tray Partial-Product Build (8 × 236): Split [2][3][6] into 200 + 30 + 6. Build 8 × 2 Hundreds = [1][6][0][0], 8 × 3 Tens = [2][4][0], and 8 × 6 Ones = [4][8]. Sum on the PLACE-01 tray -> [1][8][8][8] books!",
        "ex2_keys": ["8", "ENTER", "236", "f", "RECT"],
        "check_b": "SC-6 Check: Press 8 [ENTER] 236 [f][RECT] (Rectangle Area Mode -> Area X = 1,888), or sum 1600 [ENTER] 240 [+] 48 [+] -> 1,888!",
        "story_para": (
            "Back on the gym floor with the folding chairs, Priya built 30 × 40 and 50 × 60 on the Place Value tray to see why "
            "1,200 had two zeros while 3,000 had three zeros. On the tray, Tens × Tens always shifts the product two sockets left into "
            "Hundreds (× 100): 3 × 4 = 12 hundreds ([1][2][0][0]) and 5 × 6 = 30 hundreds ([3][0][0][0])—so that third zero in 3,000 "
            "came straight from 5 × 6 = 30!"
        ),
    },
    # =========================================================================
    # UNIT 3: PLACE VALUE STUDIO (PLACE-01) — DOCKED DECIMAL TRAY (TENTHS TO THOUSANDTHS)
    # =========================================================================
    "3.1": {
        "source": (4, "3.3"),
        "bridges_ref": "Bridges G4 U3 M3 • PLACE-01 Decimal Tray",
        "diagram_key": "5.4",
        "kit_id": "PLACE-01",
        "kit_name": "Place Value Studio",
        "asset_png": "place_value_regrouping.png",
        "block_setup": "1. Setup: Dock the 6×2 Decimal Tray to the right of the Whole-Number Tray at the raised decimal point (•). Socket 1 right of (•) is Tenths; Socket 2 is Hundredths.",
        "block_action": "2. Block Action -> Tenths vs. Hundredths: Place [0].[4][0] for 4/10 (40/100), [0].[0][4] for 4/100 (with a placeholder [0] in Tenths!), and [2].[0][7] for 2 7/100!",
        "methods": ("PLACE-01 Docked Decimal Tray (Tenths & Hundredths)", "10×10 Hundredths Grid & Dime/Penny Model", "Coin Benchmarks (1/4 = 0.25, 1/2 = 0.50, 3/4 = 0.75)"),
        "ex1_prob": "Marcus is sorting dimes (1/10 of a dollar) and pennies (1/100 of a dollar) from his bike-repair jar. Write 4/10, 4/100, 38/100, and 2 7/100 as decimals, and write 1/4, 1/2, and 3/4 of a dollar in hundredths.",
        "ex1_w1": "Decimal Tray Build (4/10, 4/100, 38/100, 2 7/100): Dock the Decimal Tray at (•). Place 4/10 (4 dimes) as [0].[4] (= [0].[4][0]); 4/100 (4 pennies) as [0].[0][4] (placeholder [0] in Tenths!); 38/100 as [0].[3][8]; and 2 7/100 as [2].[0][7]!",
        "ex1_keys": [".", "3", ".", "4", "ENTER", "100", "g", "/c", "FDISP"],
        "check_a": "SC-6 Check: Press [.] 3 [.] 4 [ENTER] 100 [g][/c] -> 75/100, then press [FDISP] to toggle 3/4 <-> 0.75 (and [f][$] for $0.75)!",
        "ex2_w1": "Decimal Tray Money Build (3 Dollars, 5 Dimes, 8 Pennies): Place [3] in Ones (left of •), [5] in Tenths (5 dimes = 50/100), and [8] in Hundredths (8 pennies = 8/100) -> [3].[5][8] = 3 58/100 dollars ($3.58)!",
        "ex2_keys": ["3", ".", "58", ".", "100", "ENTER", "FDISP", "f", "IP"],
        "check_b": "SC-6 Check: Enter 3 [.] 58 [.] 100 [ENTER] [FDISP] -> 3.58, then test [f][IP] (3) and [g][FP] (0.58) to split dollars and cents!",
        "story_para": (
            "Looking at the 2 dollar bills and 7 pennies from his bike-repair coin jar where he had written $2.7, Marcus docked the "
            "Decimal Tray to the right of the Whole-Number Tray at the raised decimal point (•). Immediately he saw why that empty "
            "socket mattered: Tenths is the Dimes socket and Hundredths is the Pennies socket! With 0 dimes and 7 pennies, he had to "
            "snap a placeholder [0] block into Tenths to build [2].[0][7] ($2.07)."
        ),
    },
    "3.2": {
        "source": (4, "3.4"),
        "bridges_ref": "Bridges G4 U3 M4 & U7 M2 • PLACE-01",
        "diagram_key": "5.4",
        "kit_id": "PLACE-01",
        "kit_name": "Place Value Studio",
        "asset_png": "place_value_regrouping.png",
        "block_setup": "1. Setup: On the docked Decimal Tray, place [0].[5][0] in Top Row A and [0].[2][8] in Bottom Row B (or [0].[6][0] vs. [0].[5][4] to compare).",
        "block_action": "2. Block Action -> Equalize Decimal Places: Snap a [0] block into any empty Hundredths socket (0.5 -> [0].[5][0] and 0.6 -> [0].[6][0]) so both rows have 2 decimal places!",
        "methods": ("PLACE-01 Decimal Tray Trailing-Zero Build", "Adding Tenths & Hundredths (50/100 + 28/100)", "Money Dimes & Pennies Model ($1.00 = 100¢)"),
        "ex1_prob": "On the robotics track, Rover A rolls 5/10 meter and then 28/100 meter. Find the total distance Rover A travels, and compare RC car lap times of 0.6 minutes vs. 0.54 minutes.",
        "ex1_w1": "Decimal Tray Build (5/10 + 28/100 and 0.6 vs. 0.54): Place 5/10 as [0].[5][0] in Row A and 28/100 as [0].[2][8] in Row B -> sum to [0].[7][8] m (78/100). To compare 0.6 and 0.54, snap [0] into 0.6's Hundredths socket -> [0].[6][0] > [0].[5][4]!",
        "ex1_keys": [".", "5", ".", "10", "ENTER", "100", "g", "/c", "0.6", "ENTER", "0.54", "f", ">"],
        "check_a": "SC-6 Check: Convert 5/10 to hundredths with [.] 5 [.] 10 [ENTER] 100 [g][/c] (50/100), and test 0.6 [ENTER] 0.54 [f][>] -> YES (1)!",
        "ex2_w1": "Decimal Carry Build (6/10 + 54/100): Place [0].[6][0] in Row A and [0].[5][4] in Row B. Hundredths: 0 + 4 = [4]. Tenths: 6 + 5 = 11 Tenths -> place [1] in Tenths and snap a Gold [+1] Carry Token across (•) into Ones -> [1].[1][4] inches!",
        "ex2_keys": [".", "6", ".", "10", "ENTER", ".", "54", ".", "100", "+", "FDISP"],
        "check_b": "SC-6 Check: Press [.] 6 [.] 10 [ENTER] [.] 54 [.] 100 [+] -> 1_14/100 (1_7/50), then press [FDISP] to confirm 1.14!",
        "story_para": (
            "To test Sam's claim that 0.54 minutes was longer than 0.6 minutes on the RC car timer because '54 beats 6,' Elena built "
            "[0].[6] in Row A and [0].[5][4] in Row B of the docked Decimal Tray. Seeing the empty Hundredths socket next to [6], Sam "
            "snapped a [0] block into it to make [0].[6][0] (60 hundredths) above [0].[5][4] (54 hundredths)—and laughed as he saw that "
            "0.60 was actually 6 hundredths larger!"
        ),
    },
    "3.3": {
        "source": (5, "3.1"),
        "bridges_ref": "Bridges G5 U3 M1 • PLACE-01 Thousandths",
        "diagram_key": "9.1",
        "kit_id": "PLACE-01",
        "kit_name": "Place Value Studio",
        "asset_png": "place_value_regrouping.png",
        "block_setup": "1. Setup: On the docked Decimal Tray, use the first 3 sockets right of the decimal point (•): Tenths (0.1), Hundredths (0.01), and Thousandths (0.001).",
        "block_action": "2. Block Action -> Thousandths Comparison & Rounding: Annex [0] blocks so all numbers fill 3 decimal sockets (0.450, 0.405, 0.500); round 3.748 with a Gold [+1] Token!",
        "methods": ("PLACE-01 3-Socket Thousandths Tray & Annexed Zeros", "Expanded Fractional Form (1/10 + 1/100 + 1/1,000)", "Midpoint Rounding with Gold [+1] Token"),
        "ex1_prob": "In the maker lab, Marcus measures a 3D-printed gear axle at 5 + 3/10 + 0/100 + 8/1,000 mm, orders three spacer shims (0.45, 0.405, and 0.5 mm), and rounds a 3.748-gram part to the nearest tenth and hundredth.",
        "ex1_w1": "Thousandths Tray Build (5.308, Ordering & Rounding 3.748): Place [5].[3][0][8] across Ones to Thousandths. Equalize 0.45, 0.405, 0.5 to 3 sockets ([0].[4][0][5] < [0].[4][5][0] < [0].[5][0][0]). For [3].[7][4][8], Thousandths [8] ≥ 5 snaps a Gold [+1] Token onto Hundredths -> 3.75!",
        "ex1_keys": ["0.405", "ENTER", "0.45", "g", "<", "3.748", "g", "FIX", "2", "g", "RND"],
        "check_a": "SC-6 Check: Test 0.405 [ENTER] 0.45 [g][<] -> YES (1)! Round 3.748 to hundredths with 3.748 [g][FIX] 2 [g][RND] -> 3.75!",
        "ex2_prob": "A precision bearing weighs 6.444 grams. Compare the value of the middle 4 (in the hundredths place) to the 4 on its left (tenths) and the 4 on its right (thousandths).",
        "ex2_w1": "Adjacent-Socket Shift Build (6.444): Place [6].[4][4][4] on the docked tray. The middle [4] in Hundredths (0.04) is 1 socket right of Tenths (1/10 of 0.4) and 1 socket left of Thousandths (10 times as great as 0.004)!",
        "ex2_keys": ["6.444", "ENTER", "f", "IP", "f", "LASTX", "g", "FP"],
        "check_b": "SC-6 Check: Split 6.444 with [f][IP] (6) and [g][FP] (0.444), then check 0.04 [ENTER] 0.004 [÷] -> 10 (10× place shift)!",
        "story_para": (
            "After track tryouts, Devon and Marcus placed Devon's 14.585-second sprint time and his friend's 14.6-second time on the "
            "3-socket Decimal Tray, right alongside Marcus's 3D-printed skateboard spacers (0.45 in., 0.405 in., and 0.5 in.). Snapping "
            "trailing [0] blocks into the empty hundredths and thousandths sockets turned 14.6 into [1][4].[6][0][0] (600 thousandths "
            "vs. Devon's faster 585 thousandths) and made ordering 0.405 < 0.450 < 0.500 effortless!"
        ),
    },
    "3.4": {
        "source": (5, "3.2"),
        "bridges_ref": "Bridges G5 U3 M2–M3 • PLACE-01 Decimal",
        "diagram_key": "9.1",
        "kit_id": "PLACE-01",
        "kit_name": "Place Value Studio",
        "asset_png": "place_value_regrouping.png",
        "block_setup": "1. Setup: Align the raised decimal point (•) on the docked trays. Place [4].[9][8] in Row A and [3].[6][5] in Row B (or [8].[5][0] and [3].[4][6] for subtraction).",
        "block_action": "2. Block Action -> Decimal Give & Take + Trailing Zero: Transfer +0.02 from Row B to Row A so [4].[9][8] clicks into [5].[0][0] + [3].[6][3] = [8].[6][3]! Snap [0] into 8.5 -> [8].[5][0]!",
        "methods": ("PLACE-01 Decimal Give & Take (+0.02 / -0.02)", "PLACE-01 Trailing-Zero Unbundling (8.50 - 3.46)", "Inverse Addition & Power-of-10 Socket Checks"),
        "ex1_prob": "At the school book fair, Maya buys a $4.98 sketchbook and a $3.65 gel-pen set. Back in the maker room, Leo cuts 3.46 meters of LED light strip from an 8.5-meter roll. Find Maya's total cost and the LED strip Leo has left.",
        "ex1_w1": "Decimal Tray Build (4.98 + 3.65 and 8.5 - 3.46): For $4.98 + $3.65, transfer 2 cents (0.02) from [3].[6][5] to [4].[9][8] to make [5].[0][0] + [3].[6][3] = $8.63! For 8.5 - 3.46, snap a trailing [0] into Hundredths ([8].[5][0] - [3].[4][6]) and unbundle 1 Tenth -> 5.04 m!",
        "ex1_keys": ["4.98", "ENTER", "3.65", "+", "5", "ENTER", "3.63", "+", "≠"],
        "check_a": "SC-6 Check: Press 4.98 [ENTER] 3.65 [+] (8.63) and 5 [ENTER] 3.63 [+] [≠] (flashes NO = equal!), and 8.5 [ENTER] 3.46 [-] -> 5.04!",
        "ex2_prob": "During a chemistry lab, Priya mixes 3.4 liters of water with 2.085 liters of saline solution, then pours 1.65 liters into a beaker (3.4 + 2.085 - 1.65). How many liters remain in the flask?",
        "ex2_w1": "Thousandths Tray Build (3.4 + 2.085 - 1.65): Fill empty thousandths sockets with [0] blocks -> [3].[4][0][0] + [2].[0][8][5] = [5].[4][8][5], then subtract [1].[6][5][0] on the tray -> [3].[8][3][5] liters!",
        "ex2_keys": ["f", "LINE", "3.4", "ENTER", "2.085", "+", "1.65", "-"],
        "check_b": "SC-6 Check: In [f][LINE] Open Number Line Mode, press 3.4 [ENTER] 2.085 [+] (5.485) 1.65 [-] to confirm 3.835 L!",
        "story_para": (
            "To see why dropping the 6 straight down in 8.5 - 3.46 had given him the wrong length of LED light strip, Leo placed "
            "[8].[5] in Row A and [3].[4][6] in Row B of the docked Decimal Tray. Seeing the empty Hundredths socket above the [6] "
            "showed him the fix immediately: he snapped a trailing [0] block into 8.5 to make [8].[5][0], unbundled 1 tenth into 10 "
            "hundredths, and subtracted 8.50 - 3.46 = 5.04 meters!"
        ),
    },
    # =========================================================================
    # UNIT 4: PRIME FACTOR STUDIO (PRIME-01) — LOOPS & GROUPS, TOWERS & DIVISION
    # =========================================================================
    "4.1": {
        "source": (3, "2.1"),
        "bridges_ref": "Bridges G3 U2 M1 • PRIME-01 Socket Lid",
        "diagram_key": "2.1",
        "kit_id": "PRIME-01",
        "kit_name": "Prime Factor Studio",
        "asset_png": "prime_studio_commutativity.png",
        "block_setup": "1. Setup: Place the 11-Socket PRIME-01 Lid on your desk. Build four identical factor towers of 6 ([2][3] = 18.09 mm each) and set them into sockets A1, A2, A3, and A4.",
        "block_action": "2. Block Action -> Loops & Groups to Single Tower: Sockets A1..A4 show 4 equal groups of 6 (6+6+6+6). Combine with 4 = [2][2] to form [2][2][2][3] = 24!",
        "methods": ("PRIME-01 Lid Sockets (Equal Groups in A1..A4)", "Bridges Loops & Groups Drawing (g × s)", "Skip-Counting Jumps on the Number Line"),
        "ex1_prob": "In the school garden club, Priya places 6 helpful ladybugs on each of 4 pepper plants. How many ladybugs does she place in all?",
        "ex1_w1": "Socket-Lid Build (4 × 6 = 24): Place one [2][3] (= 6) tower into each of the 4 sockets A1, A2, A3, A4 on the PRIME-01 lid. That models 4 plants with 6 ladybugs each (6 + 6 + 6 + 6 = 24), which combines into the single prime tower [2][2][2][3] = 24!",
        "ex1_keys": ["6", "ENTER", "g", "REP", "g", "REP", "g", "REP"],
        "check_a": "SC-6 Check: Press 6 [ENTER] then [g][REP] 3 times to watch 4 groups of 6 step 6 -> 12 -> 18 -> 24 (or use [g][COUNT] / 4 [ENTER] 6 [×])!",
        "ex2_w1": "Socket-Lid Build (7 × 6 = 42): Place [2][3] (= 6) across 7 sockets on the PRIME-01 lid (6, 12, 18, 24, 30, 36, 42), or stack the [7] prime block onto [2][3] (= 6) to build the single prime tower [2][3][7] = 42 ladybugs!",
        "ex2_keys": ["6", "ENTER", "g", "COUNT", "7", "ENTER", "6", "×", "g", "FACT"],
        "check_b": "SC-6 Check: Step through 6s in [g][COUNT] mode, press 7 [ENTER] 6 [×] -> 42, and press [g][FACT] to verify 2¹ × 3¹ × 7¹!",
        "story_para": (
            "Back in the greenhouse with her 7 fern fronds and 6 ladybugs per frond, Maya stopped losing her place in mid-count "
            "by setting a [2][3] (= 6) prime factor tower into sockets on the PRIME-01 lid. Touching each tower as she skip-counted "
            "(6, 12, 18, 24, 30, 36, 42)—and then stacking the [7] block directly onto [2][3] to form the single tower [2][3][7] = 42—"
            "showed her how equal groups snap together into a single multiplication product!"
        ),
    },
    "4.2": {
        "source": (3, "2.2"),
        "bridges_ref": "Bridges G3 U2 M2 & G4 U1 M1 • PRIME-01",
        "diagram_key": "2.2",
        "kit_id": "PRIME-01",
        "kit_name": "Prime Factor Studio",
        "asset_png": "prime_studio_commutativity.png",
        "block_setup": "1. Setup: Because block heights are logarithmic ([2]=7.00 mm, [3]=11.09 mm, [5]=16.25 mm, [7]=19.65 mm), stacking blocks adds their heights to multiply!",
        "block_action": "2. Block Action -> Commutative Height Proof: Build 3 × 6 as [3] + [2][3] (29.18 mm) in Socket A1 and 6 × 3 as [2][3] + [3] (29.18 mm) in Socket B1 — both stand dead-flush at 29.18 mm!",
        "methods": ("PRIME-01 Equal-Height Commutative Prime Towers", "Bridges 90°-Rotated Array (3×6 vs. 6×3)", "Number-Line Jumps (3 Jumps of 6 vs. 6 Jumps of 3)"),
        "ex1_prob": "Elena's blueberry muffin pan has 3 rows with 6 muffin cups in each row (3 × 6), and she rotates the pan 90° on the counter so it has 6 rows of 3 cups (6 × 3). How many muffins does the pan hold in each orientation?",
        "ex1_w1": "Commutative Tower Build (3 × 6 = 6 × 3 = 18): In Socket A1, stack [3] under [2][3] (total height = 11.09 + 7.00 + 11.09 = 29.18 mm). In Socket B1, stack [2][3] under [3] (29.18 mm). Running your finger across the tops proves 3 × 6 = 6 × 3 = 18 muffins!",
        "ex1_keys": ["3", "ENTER", "6", "f", "RECT", "6", "ENTER", "3", "f", "RECT"],
        "check_a": "SC-6 Check: Press 3 [ENTER] 6 [f][RECT] and 6 [ENTER] 3 [f][RECT] — both give Rectangle Area X = 18 (or hop in [f][LINE] mode)!",
        "ex2_w1": "Commutative Tower Build (4 × 8 = 8 × 4 = 32): Stack 4 = [2][2] (14.00 mm) and 8 = [2][2][2] (21.00 mm) in either order: both combine five [2] blocks ([2][2][2][2][2]) standing dead-flush at 35.00 mm (= 32 drummers)!",
        "ex2_keys": ["f", "LINE", "4", "ENTER", "8", "f", "RECT", "g", "FACT"],
        "check_b": "SC-6 Check: Press 4 [ENTER] 8 [f][RECT] (Area X = 32), hop 4 jumps of 8 in [f][LINE] mode, and check 32 [g][FACT] -> 2⁵!",
        "story_para": (
            "When Elena rotated her 3-by-6 muffin tin 90 degrees into 6 rows of 3, Sam watched Leo stack the logarithmic prime blocks "
            "for 3 × 6 ([3] under [2][3]) right beside 6 × 3 ([2][3] under [3]) on the PRIME-01 lid. Running his finger across the tops "
            "of both towers and feeling them stand dead-flush at 29.18 mm (= 18 muffins), Sam realized that swapping the order of "
            "factors never changes the product—cutting the entire multiplication chart in half!"
        ),
    },
    "4.3": {
        "source": (3, "2.4"),
        "bridges_ref": "Bridges G3 U2 M4 • PRIME-01 Doubling",
        "diagram_key": "2.2",
        "kit_id": "PRIME-01",
        "kit_name": "Prime Factor Studio",
        "asset_png": "prime_studio_commutativity.png",
        "block_setup": "1. Setup: Start with the [7] prime block (19.65 mm) in Socket A1. Place [2] blocks (7.00 mm each) next to it ready to stack.",
        "block_action": "2. Block Action -> Double & Double-Double: Snap one [2] onto [7] for 2 × 7 = 14 ([2][7]); snap a second [2] on top for 4 × 7 = 28 ([2][2][7]). Each [2] block doubles the product!",
        "methods": ("PRIME-01 Tower Doubling (+[2] for ×2, +[2][2] for ×4)", "Bridges Double-plus-One-Set (3 × n = 2n + n)", "Distributive Split Array ((4 + 3) × 9 = 7 × 9)"),
        "ex1_prob": "Building a LEGO robot frame, Leo uses 3 beams with 7 studs each for the base (3 × 7) and 4 beams with 7 studs each for the arm (4 × 7). Find the total studs in each section.",
        "ex1_w1": "Double & Double-Double Build (3 × 7 and 4 × 7): Start with [7]. Snap one [2] on top to double: [2][7] = 14. Add one more 7 (14 + 7 = 21 = [3][7]) for 3 × 7! Snap a second [2] onto [2][7] to double-double: [2][2][7] = 28 studs for 4 × 7!",
        "ex1_keys": ["7", "ENTER", "2", "×", "2", "×", "g", "FACT"],
        "check_a": "SC-6 Check: Double 7 twice with 7 [ENTER] 2 [×] 2 [×] -> 28, then press [g][FACT] to see the two [2] doubling blocks (2² × 7¹)!",
        "ex2_w1": "Double-Double & Split Build (4 × 9 + 3 × 9 = 7 × 9): Build 9 = [3][3]. Snap two [2] blocks on top for the roof (4 × 9 = [2][2][3][3] = 36) and one [3] block on top for the awning (3 × 9 = [3][3][3] = 27) -> 36 + 27 = 63 panels ([3][3][7])!",
        "ex2_keys": ["4", "ENTER", "9", "f", "RECT", "3", "ENTER", "9", "f", "RECT", "+"],
        "check_b": "SC-6 Check: Compute both sub-arrays with 4 [ENTER] 9 [f][RECT] (36) and 3 [ENTER] 9 [f][RECT] (27), then press [+] -> 63!",
        "story_para": (
            "To conquer the 4-times and 7-times facts on his LEGO robot frame and the 7-by-9 conservatory solar roof, Leo started with "
            "a single [7] block (and then [3][3] = 9) on the PRIME-01 lid. Maya showed him that snapping one [2] block on top doubles "
            "a number, and snapping a second [2] block on top doubles it again (7 -> 14 -> 28, and 9 -> 18 -> 36)! Adding the 4 × 9 roof "
            "tower (36) to the 3 × 9 awning tower (27) turned 7 × 9 into 36 + 27 = 63 without any memorization panic."
        ),
    },
    "4.4": {
        "source": (3, "5.1"),
        "bridges_ref": "Bridges G3 U5 M1–M2 • PRIME-01 Division",
        "diagram_key": "2.4",
        "kit_id": "PRIME-01",
        "kit_name": "Prime Factor Studio",
        "asset_png": "prime_studio_commutativity.png",
        "block_setup": "1. Setup: Build the dividend 28 as a single prime factor tower [2][2][7] (height 33.65 mm) in the center of your desk.",
        "block_action": "2. Block Action -> Missing-Factor Tower Split: To divide 28 ÷ 4, lift off the known factor 4 = [2][2] (14.00 mm). The block left standing on your desk is [7] (28 ÷ 4 = 7)!",
        "methods": ("PRIME-01 Missing-Factor Tower Split ([2][2][7] ÷ [2][2] = [7])", "Partitive Fair-Sharing into Sockets A1..A4", "Quotative Grouping & 4-Equation Fact Family"),
        "ex1_prob": "Four friends open a 28-card collector box and deal the cards out equally (28 ÷ 4). Find how many cards each friend gets, and write all 4 equations in the 4, 7, 28 fact family.",
        "ex1_w1": "Tower-Split Build (28 ÷ 4 = 7): Stack the prime blocks of 28 = [2][2][7]. Hold the known divisor 4 = [2][2] next to it and remove [2][2] from the tower. The remaining block is [7] (7 cards each), proving 4×7=28, 7×4=28, 28÷4=7, and 28÷7=4!",
        "ex1_keys": ["28", "ENTER", "4", "g", "÷R", "g", "FACT"],
        "check_a": "SC-6 Check: Press 28 [ENTER] 4 [g][÷R] -> Y: 0 (Remainder), X: 7 (Quotient), and 28 [g][FACT] to see 2² × 7¹!",
        "ex2_w1": "Tower-Split Build (45 ÷ 5 = 9): Build 45 as the three-block prime tower [3][3][5]. Remove the known factor [5] (5 apples per bag) -> the remaining two-block tower [3][3] = 9 gives 9 bags!",
        "ex2_keys": ["45", "ENTER", "5", "g", "÷R", "5", "×"],
        "check_b": "SC-6 Check: Press 45 [ENTER] 5 [g][÷R] -> Y: 0, X: 9 bags, then press 5 [×] -> 45 to verify the inverse fact family!",
        "story_para": (
            "When Priya packed 45 orchard apples into 5-apple bags (45 ÷ 5) and Sam shared the 28-card box among 4 friends (28 ÷ 4), "
            "they built 45 as [3][3][5] and 28 as [2][2][7] with Prime Factor blocks. Lifting the [5] block off [3][3][5] left [3][3] = 9 "
            "bags, and lifting [2][2] (= 4) off [2][2][7] left [7] cards—showing them that every division problem is just a multiplication "
            "tower with one factor lifted off!"
        ),
    },
    # =========================================================================
    # UNIT 5: PRIME FACTOR STUDIO (PRIME-01) — PRIMES, TAPE DIAGRAMS, DOUBLING/HALVING & GCF/LCM
    # =========================================================================
    "5.1": {
        "source": (4, "1.2"),
        "bridges_ref": "Bridges G4 U1 M2 • PRIME-01 Factor Pairs",
        "diagram_key": "4.1",
        "kit_id": "PRIME-01",
        "kit_name": "Prime Factor Studio",
        "asset_png": "prime_lcm_gcd_venn.png",
        "block_setup": "1. Setup: Build 24 as the 4-block prime tower [2][2][2][3] and test whether 19 can be built from smaller prime factor blocks.",
        "block_action": "2. Block Action -> Partition into Factor Pairs: Split [2][2][2][3] into two sub-towers in every possible way: [2] × [2][2][3] (2×12), [3] × [2][2][2] (3×8), and [2][2] × [2][3] (4×6)!",
        "methods": ("PRIME-01 Tower Partitioning into All Factor Pairs", "Prime (Single Indivisible Factor) vs. Composite Test", "Even-Exponent Square Number Towers ([2][2][3][3] = 36)"),
        "ex1_prob": "Setting up glass display cases for the nature fair, Maya has 24 fossil shells and 19 fossilized shark teeth. List all rectangular row-by-column layouts for 24 and 19, and tell whether each number is prime or composite.",
        "ex1_w1": "Factor-Pair Tower Build (24 and 19): Build 24 = [2][2][2][3]. Splitting the 4 blocks into two piles gives 1×24, [2]×[2][2][3] = 2×12, [3]×[2][2][2] = 3×8, and [2][2]×[2][3] = 4×6 (8 factors -> composite!). Because 19 cannot split into smaller prime blocks, 19 is prime!",
        "ex1_keys": ["24", "g", "FACT", "f", "C.FAC", "19", "PRIME"],
        "check_a": "SC-6 Check: Press 24 [g][FACT] (2³ × 3¹) and [f][C.FAC] to step through all factor pairs of 24; press 19 [PRIME] -> YES (1)!",
        "ex2_prob": "A school marching band has 36 musicians. List all rectangular row-by-column formations the band can march in, and state how many factors 36 has.",
        "ex2_w1": "Square-Tower Build (36 = 6²): Build 36 = [2][2][3][3]. Because every prime factor comes in a matching pair ([2][3] and [2][3]), 36 forms 1×36, 2×18, 3×12, 4×9, and two identical [2][3] = 6 towers (6×6 square -> 9 factors)!",
        "ex2_keys": ["6", "x²", "f", "√x", "36", "g", "FACT"],
        "check_b": "SC-6 Check: Press 6 [x²] -> 36, [f][√x] -> 6 (6×6 square array), and 36 [g][FACT] to see the paired prime tower 2² × 3²!",
        "story_para": (
            "Back at the nature museum table with her 24 fossil shells and 19 shark teeth, Maya built 24 as the four-block prime "
            "tower [2][2][2][3] on the PRIME-01 tray. Immediately she saw why 24 formed four different rectangular trays (1×24, 2×12, "
            "3×8, and 4×6): each rectangle was just a different way of splitting those four prime blocks into two groups, whereas 19 "
            "was a single prime block that couldn't be split at all!"
        ),
    },
    "5.2": {
        "source": (4, "1.3"),
        "bridges_ref": "Bridges G4 U1 M3 • PRIME-01 Tape Lid",
        "diagram_key": "4.2",
        "kit_id": "PRIME-01",
        "kit_name": "Prime Factor Studio",
        "asset_png": "prime_lcm_gcd_venn.png",
        "block_setup": "1. Setup: Use the two horizontal rows of the PRIME-01 Lid as a physical Tape Diagram: Front Row B1 is the 1-part baseline; Back Row A1..A4 is the '4 times as many' bar.",
        "block_action": "2. Block Action -> Equal-Tower Tape Sockets: Place one [3][3] (= 9) tower in B1 and four identical [3][3] (= 9) towers in A1..A4 -> 4 × 9 = 36, Total = 5 × 9 = 45, Diff = 3 × 9 = 27!",
        "methods": ("PRIME-01 Lid Tape Diagram (Back Row A1..Ak vs. Front Row B1)", "Combined Total Parts ((k + 1) Sockets) & Difference ((k - 1) Sockets)", "Inverse Division Check for Unknown Baseline (d = 240 ÷ 6)"),
        "ex1_prob": "On the weekend fossil hunt, Leo found 9 fossils and Maya found 4 times as many fossils as Leo. Find how many fossils Maya found, how many they found altogether, and how many more Maya found than Leo.",
        "ex1_w1": "Tape-Lid Build (4 Times as Many as 9): Place one [3][3] (= 9) tower in Front Row socket B1 (Leo = 1 box). Place four identical [3][3] (= 9) towers in Back Row sockets A1..A4 (Maya = 4 boxes = 36). All 5 occupied sockets hold 5 × 9 = 45; the 3 extra back-row sockets hold 3 × 9 = 27!",
        "ex1_keys": ["36", "ENTER", "9", "g", "a:b", "5", "ENTER", "9", "×"],
        "check_a": "SC-6 Check: Press 36 [ENTER] 9 [g][a:b] (Ratio Mode) to confirm the 4:1 tape ratio ('4 times as many'), then 5 [ENTER] 9 [×] -> 45!",
        "ex2_w1": "Tape-Lid Division Build (240 ft = 6 Times Dogwood d): Occupy 6 sockets A1..A6 on the PRIME-01 lid for the 240-ft sequoia (6 × d = 240) and 1 socket B1 for the dogwood. Divide 240 equally across the 6 sockets: d = 240 ÷ 6 = 40 ft ([2][2][2][5] per socket)!",
        "ex2_keys": ["240", "ENTER", "6", "÷", "240", "ENTER", "40", "g", "a:b"],
        "check_b": "SC-6 Check: Press 240 [ENTER] 6 [÷] -> 40 ft, then test 240 [ENTER] 40 [g][a:b] to confirm the 6:1 tape diagram ratio!",
        "story_para": (
            "To see why dividing 45 by 4 hadn't worked for their combined 45-fossil haul when Maya had 4 times as many fossils as Leo, "
            "Leo used the two rows of the PRIME-01 lid as a physical Tape Diagram. He placed 1 tower in Front Row socket B1 for his own "
            "share and 4 identical towers in Back Row sockets A1..A4 for Maya's share. Counting all 4 + 1 = 5 occupied sockets on the lid "
            "showed him immediately that each socket held 45 ÷ 5 = 9 fossils!"
        ),
    },
    "5.3": {
        "source": (5, "1.3"),
        "bridges_ref": "Bridges G5 U1 M3 & U4 M1 • PRIME-01",
        "diagram_key": "7.3",
        "kit_id": "PRIME-01",
        "kit_name": "Prime Factor Studio",
        "asset_png": "prime_lcm_gcd_venn.png",
        "block_setup": "1. Setup: Build 35 × 16 as two separate prime factor towers side-by-side: Left Tower = [5][7] (35) and Right Tower = [2][2][2][2] (16).",
        "block_action": "2. Block Action -> Factor-2 Transfer (Doubling & Halving): Physically lift one [2] block off the top of 16 (leaving [2][2][2] = 8) and snap it onto 35 (making [2][5][7] = 70) -> 70 × 8 = 560!",
        "methods": ("PRIME-01 Factor-2 Transfer (Doubling & Halving)", "Bridges Over Strategy (99 × 42 = 100×42 - 1×42)", "Five-is-Half-of-Ten & Quarter-of-100 Strategies"),
        "ex1_prob": "The community theater has 16 rows with 35 seats in each row (35 × 16), and a youth soccer league orders 99 warm-up jackets at $42 each (99 × 42). Find the total theater seats and the total cost of the jackets.",
        "ex1_w1": "Factor-Transfer Build (35 × 16 and 99 × 42): Build Left Tower [5][7] (= 35) and Right Tower [2][2][2][2] (= 16). Move one [2] block from Right to Left -> [2][5][7] = 70 × [2][2][2] = 8 = 560 seats! For 99 × 42, take 100 groups of 42 (4,200) minus 1 group of 42 = $4,158!",
        "ex1_keys": ["35", "ENTER", "16", "×", "70", "ENTER", "8", "×", "≠"],
        "check_a": "SC-6 Check: Press 35 [ENTER] 16 [×] (560) and 70 [ENTER] 8 [×] [≠] — flashes NO (0) to prove Doubling & Halving kept the product equal!",
        "ex2_w1": "Factor-Transfer Build (15 × 48 and 25 × 36): For 15 × 48, transfer one [2] from 48 to 15 ([3][5] -> [2][3][5] = 30) so 15 × 48 = 30 × 24 = 720! For 25 × 36, transfer two [2] blocks ([2][2] = 4) from 36 = [2][2][3][3] onto 25 = [5][5] to make [2][2][5][5] = 100 × [3][3] = 900!",
        "ex2_keys": ["25", "ENTER", "36", "×", "100", "ENTER", "9", "×", "≠"],
        "check_b": "SC-6 Check: Press 25 [ENTER] 36 [×] (900) and 100 [ENTER] 9 [×] [≠] (flashes NO = equal!) to verify the ×4 / ÷4 factor transfer!",
        "story_para": (
            "In the community theater, Maya showed Sam why doubling BOTH numbers in 35 × 16 to 70 × 32 had made his seat count four "
            "times too big. She built 35 = [5][7] and 16 = [2][2][2][2] as two prime towers on the desk and told Sam: 'You can't grab "
            "extra [2] blocks from the box!' When Sam lifted an existing [2] block off the top of 16 (leaving 8) and snapped it onto 35 "
            "(making 70), he saw with his own eyes why one factor must halve when the other doubles: 35 × 16 = 70 × 8 = 560 seats!"
        ),
    },
    "5.4": {
        "source": (5, "2.4"),
        "bridges_ref": "Bridges G5 U2 M4 • PRIME-01 Venn Tray",
        "diagram_key": "8.2",
        "kit_id": "PRIME-01",
        "kit_name": "Prime Factor Studio",
        "asset_png": "prime_lcm_gcd_venn.png",
        "block_setup": "1. Setup: Build prime towers for denominators 12 = [2][2][3] and 18 = [2][3][3], and place the PRIME-01 Two-Circle Venn Tray on your desk.",
        "block_action": "2. Block Action -> Venn Overlap (GCF) & Union (LCM): Place the shared prime blocks [2][3] (= 6 = GCF) in the center overlap, left-only [2] in 12's circle, and right-only [3] in 18's circle -> Union = [2][2][3][3] = 36 (LCM = LCD)!",
        "methods": ("PRIME-01 Venn Tray Overlap (GCF) & Union (LCM = LCD)", "Prime-Power Highest-Exponent Rule for LCM", "Converting & Adding/Subtracting Fractions with LCD"),
        "ex1_prob": "Planning a park bike ride, Zoe connects a 5/12-mile wooded trail loop with a 7/18-mile creek loop, and simplifies a 12/18-mile connector. Find GCF(12, 18), LCM(12, 18), simplify 12/18, and find the total distance 5/12 + 7/18.",
        "ex1_w1": "Venn Tray Build (12 and 18): Factor 12 = [2][2][3] and 18 = [2][3][3]. Place their shared blocks [2][3] in the Venn intersection -> GCF = 6 (so 12/18 = 2/3). Multiply all blocks in the Venn union ([2] × [2][3] × [3] = [2][2][3][3]) -> LCM = 36 (5/12 + 7/18 = 15/36 + 14/36 = 29/36 mi)!",
        "ex1_keys": ["12", "ENTER", "18", "GCF", "12", "ENTER", "18", "f", "LCM"],
        "check_a": "SC-6 Check: Press 12 [ENTER] 18 [GCF] -> 6 and 12 [ENTER] 18 [f][LCM] -> 36 (LCD), then [.] 5 [.] 12 [ENTER] [.] 7 [.] 18 [+] -> 29/36!",
        "ex2_w1": "Venn Tray Build (10 - (3 3/8 + 2 5/6)): Factor denominators 8 = [2][2][2] and 6 = [2][3]. Shared Venn overlap = [2] (GCF = 2); full Venn union = [2][2][2][3] = 24 (LCM = LCD). Add 3 9/24 + 2 20/24 = 6 5/24, then subtract 9 24/24 - 6 5/24 = 3 19/24 miles!",
        "ex2_keys": ["8", "ENTER", "6", "f", "LCM", "10", "ENTER", "3", ".", "3", ".", "8", "-"],
        "check_b": "SC-6 Check: Press 8 [ENTER] 6 [f][LCM] -> 24 (LCD), then 10 [ENTER] 3 [.] 3 [.] 8 [-] 2 [.] 5 [.] 6 [-] -> 3_19/24 miles!",
        "story_para": (
            "Before Devon could finish multiplying 12 × 18 = 216 to add the 5/12-mile and 7/18-mile bike trail loops, Zoe placed the "
            "prime blocks of 12 ([2][2][3]) and 18 ([2][3][3]) into the two circles of the PRIME-01 Venn Tray. Because the shared [2][3] "
            "(= 6) sat in the center overlap, they didn't need to multiply by 6 twice—the Venn union ([2] × [2][3] × [3] = 36) gave the "
            "Least Common Denominator 36 in seconds!"
        ),
    },
    # =========================================================================
    # UNIT 6: PRIME FACTOR STUDIO (PRIME-01 LID) — RATIO TABLES, CONVERSIONS & PARTIAL QUOTIENTS
    # =========================================================================
    "6.1": {
        "source": (3, "2.3"),
        "bridges_ref": "Bridges G3 U2 M3 & U8 M2 • PRIME-01 Lid",
        "diagram_key": "2.3",
        "kit_id": "PRIME-01",
        "kit_name": "Prime Factor Studio",
        "asset_png": "prime_lcm_gcd_venn.png",
        "block_setup": "1. Setup: Use the 5 aligned vertical column pairs (A1,B1)..(A5,B5) on the PRIME-01 Lid as a 5-Column Bridges Ratio Table (Row A = Groups/Packs, Row B = Total Items).",
        "block_action": "2. Block Action -> Scale Columns Together: Put the unit rate in Column 1 (A1=1, B1=[5]). Stack the same multiplier block ([2], [2][2], [2][5]) onto BOTH A_k and B_k across Columns 2–5!",
        "methods": ("PRIME-01 5-Column Ratio Table Lid ((A1,B1)..(A5,B5))", "Half-of-Ten Strategy (5 × n = (10 × n) ÷ 2)", "Combining Ratio Table Columns (12 = 10 + 2)"),
        "ex1_prob": "Every holographic trading-card booster pack holds 5 cards. How many cards are in 8 booster packs (5 × 8) and in 14 booster packs (5 × 14)?",
        "ex1_w1": "Ratio-Lid Build (5 × 8 and 5 × 14): In Column 1, place A1 = 1 pack, B1 = [5] cards. Scale Column 2 by ×4 ([2][2]): A2 = 4, B2 = 20. Scale Column 3 by ×8 ([2][2][2]): A3 = 8, B3 = 40. Scale Column 4 by ×10 ([2][5]): A4 = 10, B4 = 50. Combine Col 4 + Col 2 (10 + 4 = 14 packs) -> 50 + 20 = 70 cards!",
        "ex1_keys": ["1", "ENTER", "5", "g", "a:b", "▦", "14", "ENTER"],
        "check_a": "SC-6 Check: Enter 1 [ENTER] 5 [g][a:b] (Ratio Mode), press [▦] to open the Ratio Table, and type 14 [ENTER] to jump to 14:70!",
        "ex2_w1": "Ratio-Lid Build (1, 2, 5, 10, and 12 Packs of 5): On the PRIME-01 Ratio Table Lid, set Col 1 = (1, 5), Col 2 (×2) = (2, 10), Col 3 (×5) = (5, 25), and Col 4 (×10) = (10, 50). Add Col 4 + Col 2 (10 + 2 = 12 packs) -> 50 + 10 = 60 granola bars!",
        "ex2_keys": ["1", "ENTER", "5", "g", "a:b", "12", "ENTER", "5", "×"],
        "check_b": "SC-6 Check: Set 1 [ENTER] 5 [g][a:b] in Ratio Table Mode, then combine 10 [ENTER] 5 [×] 2 [ENTER] 5 [×] [+] -> 60!",
        "story_para": (
            "To find how many cards were in 14 booster packs of 5 (and how many granola bars were in 12 trail packs of 5) without "
            "a 14-times table, Leo used the 5 vertical column pairs (A1,B1)..(A5,B5) on the PRIME-01 lid as a physical Ratio Table. "
            "With (1 pack, 5 items) in Column 1, stacking [2][5] (= 10) gave (10 packs, 50) and stacking [2][2] (= 4) gave (4 packs, 20)—"
            "so adding those two columns together gave 10 + 4 = 14 packs = 70 items!"
        ),
    },
    "6.2": {
        "source": (4, "2.2"),
        "bridges_ref": "Bridges G4 U2 M2 & U1 M4 • PRIME-01 Lid",
        "diagram_key": "4.3",
        "kit_id": "PRIME-01",
        "kit_name": "Prime Factor Studio",
        "asset_png": "prime_lcm_gcd_venn.png",
        "block_setup": "1. Setup: Set up the PRIME-01 Ratio Table Lid with Column 1 holding the base rate (e.g., A1 = 1, B1 = 24 = [2][2][2][3] or A1 = 1, B1 = 14 = [2][7]).",
        "block_action": "2. Block Action -> Factor Transfer & Ratio Columns: Transfer [2][2] from 16 to 25 (16×25 = 4×100 = 400), or build Col 2 (×5 -> 120) and Col 3 (×10 -> 240) for 15×24 = 360!",
        "methods": ("PRIME-01 Factor-2 Transfer & Ratio Table Lid", "Ten-Plus-Five Column Addition (15 × 24 = 240 + 120)", "Over Strategy on Ratio Table (19 × 14 = 20×14 - 1×14)"),
        "ex1_prob": "For school field day, the coach orders 16 packs of 25 wristbands (16 × 25), 99 packs of 8 cones (99 × 8), and 15 cases of 24 water bottles (15 × 24). Find all three supply totals.",
        "ex1_w1": "Prime-Tower & Ratio-Lid Build (16 × 25, 99 × 8, and 15 × 24): Move two [2] blocks from 16 = [2][2][2][2] onto 25 = [5][5] -> 4 × 100 = 400 wristbands! For 99 × 8, take 100 × 8 - 8 = 792 cones. On the Ratio Table Lid with base (1, 24), add Col (10, 240) + Col (5, 120) = 360 bottles!",
        "ex1_keys": ["1", "ENTER", "24", "g", "a:b", "15", "ENTER", "24", "f", "RECT"],
        "check_a": "SC-6 Check: Scale 1:24 in [g][a:b] Ratio Table Mode (10:240 + 5:120 = 15:360), and check 15 [ENTER] 24 [f][RECT] -> Area 360!",
        "ex2_prob": "An outdoor club orders 19 cases of hiking boots with 14 pairs of boots in each case. How many pairs of hiking boots did the club order in all?",
        "ex2_w1": "Ratio-Lid Over Strategy Build (19 × 14): On the PRIME-01 lid, place A1 = 1 case, B1 = 14 pairs ([2][7]). Stack [2][2][5] (= 20) in Column 2 -> A2 = 20 cases, B2 = 280 pairs. Subtract Col 2 - Col 1 (20 - 1 = 19 cases) -> 280 - 14 = 266 pairs of boots!",
        "ex2_keys": ["1", "ENTER", "14", "g", "a:b", "20", "ENTER", "14", "×", "14", "-"],
        "check_b": "SC-6 Check: In [g][a:b] Ratio Table Mode scale 1:14 to 20:280, then press 20 [ENTER] 14 [×] 14 [-] -> 266 pairs!",
        "story_para": (
            "Instead of multiplying 19 × 14 digit-by-digit for the 19 cases of hiking boots, Priya used the PRIME-01 Ratio Table Lid: "
            "she placed (1 case, 14 pairs) in Column 1, scaled by ×20 ([2][2][5]) in Column 2 to get a landmark (20 cases, 280 pairs), "
            "and simply subtracted 1 case (Column 1) from 20 cases (Column 2) to get 280 - 14 = 266 pairs!"
        ),
    },
    "6.3": {
        "source": (5, "1.4"),
        "bridges_ref": "Bridges G5 U1 M4 & G4 U6 M1 • PRIME-01 Lid",
        "diagram_key": "7.5",
        "kit_id": "PRIME-01",
        "kit_name": "Prime Factor Studio",
        "asset_png": "prime_lcm_gcd_venn.png",
        "block_setup": "1. Setup: To divide 504 ÷ 18, place divisor 18 ([2][3][3]) in Socket B1 and 1 in Socket A1 of the PRIME-01 Ratio Table Lid.",
        "block_action": "2. Block Action -> Reverse Ratio Table Partial Quotients: Build landmark columns (A2=10, B2=180; A3=20, B3=360; A4=5, B4=90; A5=3, B5=54). Sum A-columns whose B-columns add to 504 -> 20+5+3 = 28!",
        "methods": ("PRIME-01 Lid Reverse Ratio Table Partial Quotients", "Bridges Vertical Partial-Quotients Bracket", "Over-and-Back Ratio Table Division (30×16 - 1×16)"),
        "ex1_prob": "Sam and Maya are packing 504 wooden board-game tokens into velvet pouches that hold 18 tokens each (504 ÷ 18). How many pouches do they fill?",
        "ex1_w1": "Ratio-Lid Division Build (504 ÷ 18): On the lid, set Col 1 = (1, 18), Col 2 (×10) = (10, 180), Col 3 (×20) = (20, 360), Col 4 (×5) = (5, 90), and Col 5 (×3) = (3, 54). Since B3 + B4 + B5 = 360 + 90 + 54 = 504 tokens, sum the top row A3 + A4 + A5 = 20 + 5 + 3 = 28 pouches!",
        "ex1_keys": ["504", "ENTER", "18", "g", "÷R", "504", "ENTER", "18", "g", "a:b"],
        "check_a": "SC-6 Check: Press 504 [ENTER] 18 [g][÷R] -> Y: 0 (Remainder), X: 28 (Quotient), and 504 [ENTER] 18 [g][a:b] -> 28:1!",
        "ex2_w1": "Ratio-Lid Remainder Build (475 ÷ 16): On the PRIME-01 lid, Col 1 = (1, 16), Col 2 (×10) = (10, 160), Col 3 (×30) = (30, 480). Stepping back 1 box from Col 3 gives 29 × 16 = 464 with 475 - 464 = 11 books left over (29 R11 -> 30 boxes needed)!",
        "ex2_keys": ["475", "ENTER", "16", "g", "÷R", "f", "LASTX", "×", "+"],
        "check_b": "SC-6 Check: Press 475 [ENTER] 16 [g][÷R] -> Y: 11 (R), X: 29 (Q), then [f][LASTX] [×] [+] -> 475 to verify 29 × 16 + 11!",
        "story_para": (
            "To pack the 504 game tokens into 18-token pouches and the 475 library books into 16-book boxes without guessing digits in a "
            "long-division bracket, Sam ran the PRIME-01 Ratio Table Lid in reverse! Putting (1 box, 16 books) in Column 1 and scaling "
            "to 30 boxes (480 books) showed immediately that 29 full boxes held 480 - 16 = 464 books with 11 books left over—so they needed "
            "30 boxes, verified by 475 [ENTER] 16 [g][÷R] on the SC-6!"
        ),
    },
    "6.4": {
        "source": (5, "4.4"),
        "bridges_ref": "Bridges G5 U4 M4 & U7 M2 • PRIME-01 Lid",
        "diagram_key": "7.5",
        "kit_id": "PRIME-01",
        "kit_name": "Prime Factor Studio",
        "asset_png": "prime_factor_atomic_clash.png",
        "block_setup": "1. Setup: Place the 2-digit divisor (28 = [2][2][7] or 16 = [2][2][2][2]) in Socket B1 and 1 in Socket A1 of the PRIME-01 Ratio Table Lid.",
        "block_action": "2. Block Action -> Two-Chunk Ratio Table or Halve-Both: Build Col 2 (×40 -> 1,120) and Col 3 (×8 -> 224) so 1,120 + 224 = 1,344 -> 40 + 8 = 48! Or cancel shared [2] blocks from both!",
        "methods": ("PRIME-01 Lid Two-Chunk Ratio Table (×40 + ×8)", "PRIME-01 Equivalent Division (Cancel Shared [2] Blocks)", "Expressing Remainders as R, Simplified Fraction & Decimal"),
        "ex1_prob": "The robotics club splits 1,344 LEGOtechnic pins equally across 28 robot kits (1,344 ÷ 28) and splits a $94.50 pizza-party bill equally among 18 teammates ($94.50 ÷ 18). Find the pins per kit and the cost per teammate.",
        "ex1_w1": "Ratio-Lid & Factor-Cancel Build (1,344 ÷ 28 and $94.50 ÷ 18): On the lid, set Col 1 = (1, 28), Col 2 (×40) = (40, 1,120), and Col 3 (×8) = (8, 224). Since 1,120 + 224 = 1,344, each kit gets 40 + 8 = 48 pins! For $94.50 ÷ 18, Col (5, $90.00) + Col (0.25, $4.50) = $5.25 each!",
        "ex1_keys": ["1344", "ENTER", "28", "g", "a:b", "1344", "ENTER", "28", "g", "÷R"],
        "check_a": "SC-6 Check: Press 1344 [ENTER] 28 [g][a:b] (reduces by shared [2]s to 48:1!) and 1344 [ENTER] 28 [g][÷R] -> X: 48!",
        "ex2_prob": "A trail crew divides 462 pounds of gravel equally among 16 wheelbarrows (462 ÷ 16). Write the load per wheelbarrow (a) with a whole-number remainder R, (b) as a simplified mixed number, and (c) as a decimal.",
        "ex2_w1": "Ratio-Lid Remainder Build (462 ÷ 16): On the lid, Col 1 = (1, 16), Col 2 (×20) = (20, 320), Col 3 (×8) = (8, 128). Combine Col 2 + Col 3: 320 + 128 = 448 (28) with 462 - 448 = 14 remaining -> (a) 28 R14, (b) 28 14/16 = 28 7/8, (c) 28.875!",
        "ex2_keys": ["462", "ENTER", "16", "g", "÷R", "462", ".", "16", "ENTER", "FDISP"],
        "check_b": "SC-6 Check: Press 462 [ENTER] 16 [g][÷R] -> 28 R14; then 462 [.] 16 [ENTER] -> 28_7/8 and [FDISP] -> 28.875!",
        "story_para": (
            "When Leo divided 1,344 LEGOtechnic pins across 28 robot kits, he noticed that both 1,344 and 28 were even—which meant both "
            "prime towers had [2] blocks at the base! By removing two shared [2] blocks from both numbers (1,344 ÷ 28 -> 672 ÷ 14 -> "
            "336 ÷ 7 = 48), he shrunk a 2-digit divisor into simple division by 7, matching Maya's two-column Ratio Table (40 + 8 = 48) "
            "on the PRIME-01 lid!"
        ),
    },
    # =========================================================================
    # UNIT 7: 84 MM FRACTION STUDIO (FRAC-01) — UNIT FRACTIONS, EQUIVALENCE & BENCHMARKS
    # =========================================================================
    "7.1": {
        "source": (3, "4.2"),
        "bridges_ref": "Bridges G3 U4 M2 & U6 M4 • FRAC-01 Bars",
        "diagram_key": "3.1",
        "kit_id": "FRAC-01",
        "kit_name": "84mm Fraction Studio",
        "asset_png": "fraction_studio_common_denominator.png",
        "block_setup": "1. Setup: Stand the 84.0 mm 1-Whole tower in Track A of the Comparator Lid. Lay out the unit fraction blocks: 1/2 (42 mm), 1/3 (28 mm), 1/4 (21 mm), 1/6 (14 mm), 1/8 (10.5 mm), 1/12 (7 mm).",
        "block_action": "2. Block Action -> Compare Unit Heights & Compose a/b: Stand 1/3 (28.0 mm) beside 1/6 (14.0 mm) to see 1/3 > 1/6; stack five 1/6 blocks (5 × 14 = 70.0 mm) to compose 5/6!",
        "methods": ("FRAC-01 84.0 mm Unit-Fraction Height Comparison", "Composing Non-Unit Fractions (a copies of 1/b)", "Fair-Share Table Comparison (1/4 vs. 1/8)"),
        "ex1_prob": "In Elena's kitchen, she compares a 1/3-cup measuring scoop and a 1/6-cup measuring scoop, then scoops five 1/6-cup servings of rolled oats into a mixing bowl. Which scoop is larger, and what fraction of a cup do the 5 scoops make?",
        "ex1_w1": "Comparator Build (1/3 vs. 1/6 and Composing 5/6): Place the 84.0 mm 1-Whole bar in Track A. Stand one 1/3 block (28.0 mm) beside one 1/6 block (14.0 mm) in Track B: 1/3 stands twice as tall as 1/6 (1/3 > 1/6)! Stack five 1/6 blocks in Track B to reach 5 × 14 = 70.0 mm (= 5/6 cup)!",
        "ex1_keys": [".", "1", ".", "3", "ENTER", ".", "1", ".", "6", "f", ">"],
        "check_a": "SC-6 Check: Enter [.] 1 [.] 3 [ENTER] [.] 1 [.] 6 and press [f][>] — flashes YES (1) to prove 1/3 > 1/6!",
        "ex2_w1": "Fair-Share Comparator Build (1/4 Loaf vs. 1/8 Loaf): In Track A, place one 1/4 block (84 ÷ 4 = 21.0 mm) for Table A. In Track B, place one 1/8 block (84 ÷ 8 = 10.5 mm) for Table B. Table A's 21.0 mm piece is literally twice as tall as Table B's 10.5 mm piece!",
        "ex2_keys": [".", "1", ".", "4", "ENTER", ".", "1", ".", "8", "f", ">"],
        "check_b": "SC-6 Check: Press [.] 1 [.] 4 [ENTER] [.] 1 [.] 8 [f][>] -> flashes YES (1) to confirm Table A's 1/4 > Table B's 1/8!",
        "story_para": (
            "To show Sam why sitting at the 8-player pizza table had given him half as much pizza as the 4-player table, Elena stood "
            "the 1/4 block (21.0 mm) right next to the 1/8 block (10.5 mm) inside the 84.0 mm FRAC-01 Comparator Lid. Seeing the 21.0 mm "
            "quarter-tower stand twice as tall as the 10.5 mm eighth-tower made the rule physical: cutting the same 84.0 mm whole into "
            "twice as many shares makes each share half as tall!"
        ),
    },
    "7.2": {
        "source": (3, "4.3"),
        "bridges_ref": "Bridges G3 U4 M3 & U7 M4 • FRAC-01 Track",
        "diagram_key": "3.1",
        "kit_id": "FRAC-01",
        "kit_name": "84mm Fraction Studio",
        "asset_png": "fraction_studio_twin_comparator.png",
        "block_setup": "1. Setup: Place the 12-Socket Twin Comparator Lid flat on your desk. Stand the 84.0 mm 1-Whole bar at the end as your 0-to-1 Number Line scale.",
        "block_action": "2. Block Action -> Like-Numerator Height Test & Mixed Numbers: Compare three 1/4 bars (63.0 mm) vs. three 1/8 bars (31.5 mm), and group every four 1/4 bars (84.0 mm) into 1 Whole!",
        "methods": ("FRAC-01 Twin Comparator Height Test (63 mm vs. 31.5 mm)", "Bridges Fraction Number Line Jumps Past 1 Whole", "Same-Numerator vs. Same-Denominator Rules"),
        "ex1_prob": "After soccer practice, Maya eats 3/4 of a sub sandwich while Leo eats 3/8 of an identical sub, and Zoe jogs seven 1/4-mile laps around the track (7/4 miles). Who ate more sub, and how many miles did Zoe jog as a mixed number?",
        "ex1_w1": "Comparator Build (3/4 vs. 3/8 and 7/4 = 1 3/4): Stack three 1/4 blocks (3 × 21 = 63.0 mm) in Track A and three 1/8 blocks (3 × 10.5 = 31.5 mm) in Track B -> 3/4 > 3/8! Stack seven 1/4 blocks (147.0 mm) and trade four 1/4 blocks (84.0 mm) for one 1-Whole block -> 1 3/4 miles!",
        "ex1_keys": ["f", "LINE", ".", "3", ".", "4", "ENTER", ".", "3", ".", "8", "f", ">"],
        "check_a": "SC-6 Check: In [f][LINE] Number Line Mode, test [.] 3 [.] 4 [ENTER] [.] 3 [.] 8 [f][>] -> YES (1), and [.] 7 [.] 4 [f][d/c] -> 1_3/4!",
        "ex2_w1": "Comparator Track Build (6 Laps of 1/4 Mile = 6/4 = 1 1/2): Stack six 1/4 blocks (6 × 21.0 mm = 126.0 mm). Trade four 1/4 blocks (84.0 mm) for one 1-Whole block, and match the remaining two 1/4 blocks (42.0 mm) flush against one 1/2 block (42.0 mm) -> 6/4 = 1 2/4 = 1 1/2 miles!",
        "ex2_keys": ["f", "LINE", ".", "6", ".", "4", "ENTER", "f", "d/c", "g", "SIMP"],
        "check_b": "SC-6 Check: In [f][LINE] mode, enter [.] 6 [.] 4 [ENTER] -> 1_1/2, and press [f][d/c] & [g][SIMP] to toggle 6/4 <-> 3/2 <-> 1_1/2!",
        "story_para": (
            "Looking at the 6/4 miles on his track card after 6 laps around the 1/4-mile track, Devon stacked six 21.0 mm 1/4 blocks "
            "in the FRAC-01 Comparator Track. Placing an 84.0 mm 1-Whole block beside the bottom four blocks (4/4 = 1 mile) and a "
            "42.0 mm 1/2 block beside the top two blocks (2/4 = 1/2 mile) showed him at a glance that 6/4 = 1 2/4 = 1 1/2 miles!"
        ),
    },
    "7.3": {
        "source": (3, "7.3"),
        "bridges_ref": "Bridges G3 U7 M3 & G4 U3 M1 • FRAC-01",
        "diagram_key": "3.2",
        "kit_id": "FRAC-01",
        "kit_name": "84mm Fraction Studio",
        "asset_png": "fraction_studio_common_denominator.png",
        "block_setup": "1. Setup: Slide one 1/2 block (42.0 mm) or two 1/3 blocks (2 × 28 mm = 56.0 mm) into Track A of the Comparator Lid. Gather 1/4, 1/6, 1/8, and 1/12 blocks for Track B.",
        "block_action": "2. Block Action -> Dead-Flush Equivalence & 4-Face Rotation: Stack four 1/6 blocks (56.0 mm) or eight 1/12 blocks (56.0 mm) in Track B — all stand dead-flush at 56.0 mm (2/3 = 4/6 = 8/12)!",
        "methods": ("FRAC-01 Dead-Flush Comparator Towers (42.0 mm & 56.0 mm)", "Splitting Each 1/b Block into k Smaller Pieces ((a×k)/(b×k))", "Whole-Number Fraction Stacks (2 Wholes = 6/3 = 12/6)"),
        "ex1_prob": "Elena's Saturday pancake recipe calls for 1/2 cup of milk and 2/3 cup of oats, but her 1/2-cup and 1/3-cup scoops are dirty in the dishwasher! Find equivalent fractions for 1/2 and 2/3 using her clean 1/4, 1/6, 1/8, and 1/12 scoops.",
        "ex1_w1": "Equivalence Build (1/2 = 2/4 = 3/6 = 4/8 = 6/12 and 2/3 = 4/6 = 8/12): In Track A, stand one 1/2 block (42.0 mm); in Track B, two 1/4, three 1/6, four 1/8, and six 1/12 blocks all match 42.0 mm dead-flush! Next, two 1/3 blocks (56.0 mm) match four 1/6 and eight 1/12 blocks at 56.0 mm!",
        "ex1_keys": [".", "4", ".", "6", "ENTER", "g", "SIMP", ".", "8", ".", "12", "≠"],
        "check_a": "SC-6 Check: Press [.] 4 [.] 6 [ENTER] [g][SIMP] -> 2/3, and test [.] 8 [.] 12 [≠] -> flashes NO (0) because 4/6 = 8/12 = 2/3!",
        "ex2_w1": "Two-Whole Comparator Build (2 Feet = 6/3 = 12/6): Stand two 84.0 mm 1-Whole blocks in Track A (168.0 mm total). In Track B, six 1/3 blocks (6 × 28.0 mm = 168.0 mm) and twelve 1/6 blocks (12 × 14.0 mm = 168.0 mm) both stand dead-flush at 168.0 mm!",
        "ex2_keys": [".", "6", ".", "3", "ENTER", "g", "SIMP", ".", "12", ".", "6", "≠"],
        "check_b": "SC-6 Check: Press [.] 6 [.] 3 [ENTER] [g][SIMP] -> 2 and [.] 12 [.] 6 [≠] (flashes NO = equal!) to confirm 6/3 = 12/6 = 2!",
        "story_para": (
            "With her 1/3-cup scoop in the dishwasher and 2/3 cup of pancake oats to measure, Elena slid two 1/3 blocks (2 × 28 mm = "
            "56.0 mm) into Track A of the FRAC-01 Comparator Lid and stacked 1/6 blocks (14.0 mm each) beside them in Track B. Four 1/6 "
            "blocks stood dead-flush at 56.0 mm (2/3 = 4/6), proving that 4 level scoops with the clean 1/6-cup measure was the exact "
            "same amount of oats!"
        ),
    },
    "7.4": {
        "source": (4, "7.1"),
        "bridges_ref": "Bridges G4 U7 M1 & U3 M1 • FRAC-01 Track",
        "diagram_key": "5.1",
        "kit_id": "FRAC-01",
        "kit_name": "84mm Fraction Studio",
        "asset_png": "fraction_studio_twin_comparator.png",
        "block_setup": "1. Setup: Stand the 84.0 mm 1-Whole block and the 42.0 mm 1/2 block in the Comparator Lid as physical Benchmark posts, with 1/12 blocks (7.0 mm) ready for trades!",
        "block_action": "2. Block Action -> Common-Denominator Trades & Gap-to-1-Whole (84 mm): Compare 2/3 (56.0 mm) vs. 5/8 (52.5 mm), or convert 1/2, 7/12, 2/3, 5/6 into 7.0 mm twelfths blocks!",
        "methods": ("FRAC-01 Height & Gap-to-1-Whole (84.0 mm) Comparison", "Trading Blocks into Common-Denominator Bars (24ths & 12ths)", "Multi-Fraction Ordering in the 12-Socket Comparator Lid"),
        "ex1_prob": "At basketball practice, Maya made 2/3 of her field-goal shots while Leo made 5/8, and on free throws Priya made 3/4 while Devon made 4/5. Who had the higher fraction in each contest?",
        "ex1_w1": "Comparator & Gap Build (2/3 vs. 5/8 and 3/4 vs. 4/5): In the Comparator Lid, two 1/3 blocks (56.0 mm = 16/24) stand 3.5 mm taller than five 1/8 blocks (52.5 mm = 15/24) -> 2/3 > 5/8! Against 1 Whole, 4/5 is missing 1/5 while 3/4 is missing a larger 1/4 piece -> 4/5 (16/20) > 3/4 (15/20)!",
        "ex1_keys": [".", "2", ".", "3", "ENTER", ".", "5", ".", "8", "f", ">", "24", "g", "/c"],
        "check_a": "SC-6 Check: Press [.] 2 [.] 3 [ENTER] [.] 5 [.] 8 [f][>] -> YES (1), and convert to 24ths with 24 [g][/c] (16/24 > 15/24)!",
        "ex2_prob": "Four hardware bolts measure 7/12 inch, 1/2 inch, 5/6 inch, and 2/3 inch long. Order the four bolt lengths from shortest to longest.",
        "ex2_w1": "Twelfths-Trade Build (Ordering 7/12, 1/2, 5/6, 2/3): Trade each fraction into 7.0 mm 1/12 blocks in the Comparator Lid: 1/2 = six 1/12 blocks (42.0 mm), 7/12 = seven 1/12 blocks (49.0 mm), 2/3 = eight 1/12 blocks (56.0 mm), and 5/6 = ten 1/12 blocks (70.0 mm) -> 1/2 < 7/12 < 2/3 < 5/6!",
        "ex2_keys": [".", "2", ".", "3", "ENTER", "12", "g", "/c", ".", "5", ".", "6", "g", "<"],
        "check_b": "SC-6 Check: Convert to twelfths with 12 [g][/c] (1/2=6/12, 2/3=8/12, 5/6=10/12) and test [g][<] -> YES (1)!",
        "story_para": (
            "To settle Sam's claim that Priya's 3/4 and his 5/6 on the free-throw line were a tie because both were 'just 1 piece away "
            "from a whole,' Priya stood 3/4 (63.0 mm) and 5/6 (70.0 mm) beside the 84.0 mm 1-Whole post in the FRAC-01 Comparator Lid. "
            "Pointing to the empty space at the top, she showed Sam that 3/4 was missing a 21.0 mm (1/4) gap while 5/6 was missing a "
            "smaller 14.0 mm (1/6) gap—proving 5/6 > 3/4!"
        ),
    },
    # =========================================================================
    # UNIT 8: 84 MM FRACTION STUDIO (FRAC-01) — ADD, SUBTRACT, REGROUP, MULTIPLY & DIVIDE
    # =========================================================================
    "8.1": {
        "source": (4, "3.2"),
        "bridges_ref": "Bridges G4 U3 M2 • FRAC-01 Mixed Numbers",
        "diagram_key": "5.2",
        "kit_id": "FRAC-01",
        "kit_name": "84mm Fraction Studio",
        "asset_png": "fraction_studio_common_denominator.png",
        "block_setup": "1. Setup: Gather 84.0 mm 1-Whole towers and like unit-fraction blocks (1/8 = 10.5 mm and 1/6 = 14.0 mm) next to the Comparator Lid.",
        "block_action": "2. Block Action -> Regrouping 8/8 into 1 Whole & Unbundling 1 Whole into 6/6: Whenever stacked unit blocks reach 84.0 mm, trade them for a 1-Whole block! To subtract, trade 1 Whole for b/b unit blocks!",
        "methods": ("FRAC-01 Whole-Block Trade (8/8 <-> 84 mm Whole)", "Mixed-Number Unbundling (4 1/6 -> 3 7/6 and 5 -> 4 8/8)", "Adding-Up Jumps on the Fraction Number Line"),
        "ex1_prob": "After drama club rehearsal, Table 1 has 2 5/8 cheese pizzas left and Table 2 has 1 7/8 cheese pizzas left (2 5/8 + 1 7/8). In the kitchen, Elena has 4 1/6 cups of flour and uses 1 5/6 cups for camp biscuits (4 1/6 - 1 5/6). Find the total leftover pizza and the remaining flour.",
        "ex1_w1": "Like-Fraction Build (2 5/8 + 1 7/8 and 4 1/6 - 1 5/6): Combine 2+1 = 3 Wholes and 5+7 = twelve 1/8 blocks; trade eight 1/8 blocks (84.0 mm) for 1 Whole + four 1/8 blocks (42.0 mm = 1/2) -> 4 1/2 pizzas! For 4 1/6 - 1 5/6, unbundle 1 Whole into six 1/6 blocks (3 7/6 - 1 5/6) -> 2 2/6 = 2 1/3 cups!",
        "ex1_keys": ["4", ".", "1", ".", "6", "ENTER", "f", "d/c", "1", ".", "5", ".", "6", "-"],
        "check_a": "SC-6 Check: Enter 4 [.] 1 [.] 6 [ENTER] (press [f][d/c] to see unbundled 25/6!), then 1 [.] 5 [.] 6 [-] -> 2_1/3!",
        "ex2_w1": "Unbundling Whole Build (5 - 2 3/8): Stand five 84.0 mm 1-Whole blocks on your desk. Trade the 5th Whole block for eight 10.5 mm 1/8 blocks (turning 5 into 4 8/8). Remove 2 Wholes and three 1/8 blocks -> 2 Wholes and five 1/8 blocks = 2 5/8 quarts!",
        "ex2_keys": ["f", "LINE", "5", "ENTER", "2", ".", "3", ".", "8", "-"],
        "check_b": "SC-6 Check: In [f][LINE] Number Line Mode, press 5 [ENTER] 2 [.] 3 [.] 8 [-] to hop from 2_3/8 to 5 and confirm 2_5/8!",
        "story_para": (
            "Catching herself right before she wrote 3 11/6 for 4 1/6 - 1 5/6 cups of biscuit flour, Elena stood four 84.0 mm 1-Whole "
            "blocks and one 14.0 mm 1/6 block on the counter. Trading one 84.0 mm Whole block into sixths gave six 1/6 blocks—never ten!—"
            "turning 4 1/6 into 3 7/6 so she could remove 1 Whole and five 1/6 blocks to leave 2 2/6 = 2 1/3 cups."
        ),
    },
    "8.2": {
        "source": (5, "2.2"),
        "bridges_ref": "Bridges G5 U2 M2–M3 • FRAC-01 Trades",
        "diagram_key": "8.2",
        "kit_id": "FRAC-01",
        "kit_name": "84mm Fraction Studio",
        "asset_png": "fraction_studio_common_denominator.png",
        "block_setup": "1. Setup: To subtract 4 1/4 - 1 5/6, place one 1/4 block (21.0 mm) and five 1/6 blocks (70.0 mm) in Track A of the Comparator Lid.",
        "block_action": "2. Block Action -> Common-Denominator Twelfths Trade & Unbundling: In Track B, trade 1/4 for three 1/12 blocks (3/12) and 5/6 for ten 1/12 blocks (10/12), then unbundle one 84 mm Whole into twelve 1/12 blocks!",
        "methods": ("FRAC-01 Common-Denominator Block Trade in Track B", "Mixed-Number Regrouping (4 3/12 -> 3 15/12)", "Adding-Up Jumps on the Double Number Line"),
        "ex1_prob": "Making woven lanyards for the campout, Maya has 4 1/4 yards of paracord on a spool and cuts off 1 5/6 yards (4 1/4 - 1 5/6). How many yards of paracord are left on the spool?",
        "ex1_w1": "Twelfths-Trade Build (4 1/4 - 1 5/6): Trade 1/4 (21.0 mm) into three 7.0 mm 1/12 blocks (4 3/12) and 5/6 (70.0 mm) into ten 7.0 mm 1/12 blocks (1 10/12). Unbundle one 84.0 mm Whole block into twelve 1/12 blocks (3 15/12), then remove 1 10/12 -> 2 5/12 yards!",
        "ex1_keys": ["f", "LINE", "4", ".", "1", ".", "4", "ENTER", "1", ".", "5", ".", "6", "-"],
        "check_a": "SC-6 Check: In [f][LINE] Double Number Line Mode, press 4 [.] 1 [.] 4 [ENTER] 1 [.] 5 [.] 6 [-] -> 2_5/12 (or trade with 12 [g][/c])!",
        "ex2_prob": "On a two-day backpacking trip, the trail crew hikes 2 3/5 miles before lunch and 1 3/4 miles after lunch (2 3/5 + 1 3/4). How many miles did they hike in all?",
        "ex2_w1": "Common-Denominator Build (2 3/5 + 1 3/4): Scale both fractional parts to twentieths (LCD = 20): 3/5 = 12/20 and 3/4 = 15/20. Add 2 12/20 + 1 15/20 = 3 27/20, then bundle 20/20 into 1 Whole -> 4 7/20 miles!",
        "ex2_keys": ["f", "LINE", "2", ".", "3", ".", "5", "ENTER", "1", ".", "3", ".", "4", "+"],
        "check_b": "SC-6 Check: In [f][LINE] Double Number Line Mode, press 2 [.] 3 [.] 5 [ENTER] 1 [.] 3 [.] 4 [+] -> 4_7/20 (or use 20 [g][/c])!",
        "story_para": (
            "To cut 1 5/6 yards of paracord from her 4 1/4-yard spool, Maya traded her 21.0 mm (1/4) and 70.0 mm (5/6) fraction bars "
            "into 7.0 mm twelfths inside the FRAC-01 Comparator Lid (4 3/12 - 1 10/12), then unbundled one 84.0 mm Whole into twelve "
            "1/12 blocks to get 3 15/12 - 1 10/12 = 2 5/12 yards—matching Leo's Adding-Up jumps (+1/6 to 2, then +2 1/4 to 4 1/4)!"
        ),
    },
    "8.3": {
        "source": (4, "6.4"),
        "bridges_ref": "Bridges G4 U6 M4 & G5 U5 M1 • FRAC-01",
        "diagram_key": "5.3",
        "kit_id": "FRAC-01",
        "kit_name": "84mm Fraction Studio",
        "asset_png": "fraction_studio_common_denominator.png",
        "block_setup": "1. Setup: To multiply n × (a/b) (e.g., 6 × 3/4), make 6 stacks of three 1/4 blocks (21.0 mm per block) on your desk.",
        "block_action": "2. Block Action -> Group into 84.0 mm Wholes: Combine all 6 × 3 = 18 fourth-blocks (18/4). Group every 4 fourth-blocks (4 × 21 = 84.0 mm) beside a 1-Whole block -> 4 Wholes + 2/4 = 4 1/2!",
        "methods": ("FRAC-01 Repeated Fraction-Tower Grouping (n × a/b)", "Improper-to-Mixed Conversion (18/4 = 4 1/2, 16/5 = 3 1/5)", "Remainder Interpretation: Cut into Fractions (3 3/4) vs. Round Up (4)"),
        "ex1_prob": "For the camp snack bar, Elena blends 6 berry smoothies that each use 3/4 cup of strawberries (6 × 3/4), and Devon fills 8 water bottles that each hold 2/5 liter (8 × 2/5). Find the total cups of strawberries and total liters of water.",
        "ex1_w1": "Repeated-Tower Build (6 × 3/4 and 8 × 2/5): Build 6 groups of three 21.0 mm 1/4 blocks = 18 fourth-blocks (NEVER multiply the denominator by 6!). Trade sixteen 1/4 blocks for four 84.0 mm Wholes + two 1/4 blocks (42.0 mm = 1/2) -> 4 1/2 cups! Likewise, 8 × 2/5 = 16 fifths = 3 1/5 L!",
        "ex1_keys": ["6", "ENTER", ".", "3", ".", "4", "×", "f", "d/c"],
        "check_a": "SC-6 Check: Press 6 [ENTER] [.] 3 [.] 4 [×] -> 4_1/2, and press [f][d/c] to toggle the 18/4 (9/2) improper fraction stack!",
        "ex2_w1": "Equal-Sharing Fraction Build (15 ÷ 4 = 3 3/4 vs. 4 Canoes): Give each of the 4 hikers 3 Whole bars (12 bars), then split the remaining 3 Whole bars into four 21.0 mm 1/4 blocks each -> each hiker gets three 1/4 blocks = 3 3/4 bars! For canoes, 3 R3 requires 4 canoes!",
        "ex2_keys": ["15", "ENTER", "4", "g", "÷R", "15", ".", "4", "ENTER", "FDISP"],
        "check_b": "SC-6 Check: Compare 15 [ENTER] 4 [g][÷R] -> 3 R3 (4 canoes!) with 15 [.] 4 [ENTER] -> 3_3/4 bars ([FDISP] -> 3.75)!",
        "story_para": (
            "Seeing Sam's paper where he had multiplied both top and bottom of 6 × 3/4 by 6 to get 18/24 (less than 1 cup of berries "
            "for 6 smoothies!), Elena placed 6 stacks of three 21.0 mm 1/4 blocks on the table. Grouping every 4 fourth-blocks beside "
            "an 84.0 mm 1-Whole block showed Sam why the denominator stays 4: each block is still a 1/4-cup scoop, and 18 fourths makes "
            "4 2/4 = 4 1/2 cups!"
        ),
    },
    "8.4": {
        "source": (5, "5.4"),
        "bridges_ref": "Bridges G5 U5 M4 & U7 M1 • FRAC-01 Div",
        "diagram_key": "8.5",
        "kit_id": "FRAC-01",
        "kit_name": "84mm Fraction Studio",
        "asset_png": "fraction_studio_twin_comparator.png",
        "block_setup": "1. Setup: For W ÷ (1/b), stand W 1-Whole (84.0 mm) towers in Track A. For (1/b) ÷ W, place a single 1/b block in Track A.",
        "block_action": "2. Block Action -> 'How Many Fit?' vs. 'Split One Piece': Pack 1/4 (21 mm) blocks beside three 84 mm Wholes -> 3 × 4 = 12 fit (3 ÷ 1/4 = 12)! Split one 1/4 (21 mm) block into 3 equal 1/12 (7 mm) blocks -> 1/4 ÷ 3 = 1/12!",
        "methods": ("FRAC-01 Measurement Packing (W ÷ 1/b = W × b)", "FRAC-01 Partitive Piece-Splitting (1/b ÷ W = 1/(b×W))", "Inverse Multiplication Check (Quotient × Divisor = Dividend)"),
        "ex1_prob": "At the camp picnic, (a) Elena cuts 3 whole foot-long sub sandwiches into 1/4-sandwich servings (3 ÷ 1/4: how many kids get a serving?), and (b) 3 friends share 1/4 of a pan of brownies equally (1/4 ÷ 3: what fraction of the pan does each friend get?).",
        "ex1_w1": "Two-Division Comparator Build (3 ÷ 1/4 vs. 1/4 ÷ 3): For 3 ÷ 1/4, stand three 84.0 mm 1-Whole blocks in Track A (252 mm) and pack 21.0 mm 1/4 blocks in Track B: 4 fit per Whole, so 3 × 4 = 12 kids get a serving! For 1/4 ÷ 3, place one 21.0 mm 1/4 block in Track A and match it with three 7.0 mm 1/12 blocks in Track B -> each friend gets 1/12 of the pan!",
        "ex1_keys": ["3", "ENTER", ".", "1", ".", "4", "÷", ".", "1", ".", "4", "ENTER", "3", "÷"],
        "check_a": "SC-6 Check: Contrast 3 [ENTER] [.] 1 [.] 4 [÷] -> 12 (or [.] 1 [.] 4 [f][1/x] 3 [×] = 12) with [.] 1 [.] 4 [ENTER] 3 [÷] -> 1/12!",
        "ex2_w1": "Two-Division Comparator Build (5 ÷ 1/3 vs. 1/3 ÷ 5): Pack 28.0 mm 1/3 blocks against five 84.0 mm 1-Whole blocks (3 fit per Whole -> 5 × 3 = 15 runners). For 1/3 ÷ 5, split one 28.0 mm 1/3 block into 5 equal shares -> each birdhouse gets 1/(3 × 5) = 1/15 gallon!",
        "ex2_keys": ["5", "ENTER", ".", "1", ".", "3", "÷", ".", "1", ".", "3", "ENTER", "5", "÷"],
        "check_b": "SC-6 Check: Contrast 5 [ENTER] [.] 1 [.] 3 [÷] -> 15 runners with [.] 1 [.] 3 [ENTER] 5 [÷] -> 1/15 gallon per birdhouse!",
        "story_para": (
            "To answer Sam's protest—'How can dividing 3 by 1/4 make a bigger number like 12?!'—Elena stood three 84.0 mm 1-Whole "
            "blocks in Track A of the Comparator Lid for the 3 sub sandwiches and packed 21.0 mm 1/4 blocks alongside them in Track B. "
            "Four quarter-subs fit inside each whole sub, so 3 × 4 = 12 quarter-subs fit inside 3 wholes (3 ÷ 1/4 = 12)! Right beside it, "
            "splitting a single 1/4-pan of brownies (one 21.0 mm block) among 3 friends took three 7.0 mm 1/12 blocks (1/4 ÷ 3 = 1/12)."
        ),
    },
}


# Practice B upgrades: replaces any bare arithmetic drills or prompts that spoon-fed the intermediate answer
# with genuine, relatable real-life word problems where students choose and apply the Bridges strategy themselves.
PROBS_B_UPGRADES: Dict[str, Dict[int, str]] = {
    "1.1": {
        2: "Near-Double Harvest: On Monday Leo picks 7 cucumbers from the school garden, and on Tuesday he picks 8 cucumbers. Use a Doubles-Plus-One strategy to find how many cucumbers he picked in all.",
        3: "Make-Ten Berry Basket: Priya has 9 strawberries in one cup and 6 strawberries in another cup. Use the Make-Ten strategy to find how many strawberries she has in all.",
        6: "Four-Basket Apple Pick: Four orchard baskets hold 4, 8, 6, and 2 apples. Pair the numbers that make friendly tens first to find the total number of apples.",
        8: "Camp Lantern Check: The North Shelf in the gear shed holds 8 lanterns and the South Shelf holds 6 lanterns. Decompose 6 to bridge through 10 and find the total lanterns.",
    },
    "1.2": {
        1: "Trail Marker Hike: Maya starts at mile marker 46 and hikes 38 miles over a three-day weekend. Use Open Number Line jumps to find which mile marker she reaches.",
        2: "Bookmark Ribbon Leftover: Priya has an 82 cm spool of ribbon and cuts off 47 cm for a bookmark. Add up on an open number line from 47 to 82 to find how much ribbon remains.",
        4: "July Sunflower Growth: A garden sunflower is 54 cm tall in June and grows 39 cm in July. Jump by tens and ones on an open number line to find its height at the end of July.",
        10: "Error Analysis: Adding 58 + 34, a student adds 50 + 30 = 80 and 8 + 4 = 12, then writes 812. Explain how to regroup the 12 ones and find the true sum.",
    },
    "1.3": {
        1: "Landmark Bakery Muffins: A neighborhood bakery bakes 198 blueberry muffins and 147 bran muffins. Use Give & Take to make a friendly 200 and find the total muffins.",
        2: "Marble Bag Trade: Marcus has 77 red marbles and 56 green marbles. Use Give & Take to make a friendly ten and find how many marbles he has altogether.",
        3: "School Assembly Chairs: Custodians set up 297 chairs on the gym floor and 165 chairs in the bleachers. Use Give & Take to find the total number of chairs.",
        5: "Orchard Apple Trucks: Truck A carries 389 apples and Truck B carries 245 apples. Use Give & Take to make a friendly 400 and find the total number of apples.",
        6: "Trail Hike Compensation: Maya is at meter 164 on a mountain trail and hikes 99 meters farther. Use an over-jump of +100 and adjust to find her new elevation.",
        7: "Three-Book Read-a-Thon: Over the break, Leo reads a 99-page comic book, a 98-page mystery novel, and a 25-page field guide. Use Give & Take to make two friendly 100s and find the total pages read.",
    },
    "1.4": {
        1: "Mountain Ridge Climb: Base camp sits at 235 meters elevation. Climbers ascend 148 meters to a rocky ridge. Split into hundreds, tens, and ones (or jump on an open number line) to find the ridge elevation.",
    },
    "2.1": {
        1: "Scoreboard Place Value: A stadium charity drive raised $44,820. How many times as great is the value of the 4 in the ten-thousands place as the 4 in the thousands place?",
        2: "Museum Visitor Counter: The science museum recorded 308,456 visitors this year. Write 308,456 in expanded form and sum the place-value parts to verify.",
        3: "Convention Pass Sales: An anime convention sold 2,996 morning passes and 1,458 afternoon passes. Use Give & Take to make a friendly thousand and find the total passes sold.",
        5: "Two-Day Soccer Attendance: A weekend soccer tournament had 64,839 fans. Round the attendance to the nearest thousand and to the nearest ten-thousand.",
        8: "National Park Traffic: Yellowstone counted 48,995 visitors in Week 1 and 52,430 visitors in Week 2. Use Give & Take to make a friendly ten-thousand and find the two-week total.",
    },
    "2.2": {
        1: "Arcade Prize Card: Sam has 5,000 points on his arcade card and spends 2,647 points on a gaming headset. Use Constant Difference (shifting both numbers by -1) to find how many points remain with zero borrowing.",
        10: "Error Analysis: Subtracting 8,000 - 3,462, a student changes all three zeros to 10s without reducing the 8 thousands to 7 thousands, getting 5,648. Use a Constant Difference shift of -1 on both numbers to find the true difference.",
    },
    "2.4": {
        1: "Hardware Bolt Crates: A robotics warehouse orders 6 crates of steel bolts with 145 bolts in each crate. Split 145 by place value to find the total number of bolts.",
        3: "Youth Library Bookcases: The city library installs 8 new bookcases that each hold 236 books. Use partial products (200 + 30 + 6) to find how many books the 8 bookcases hold in all.",
        7: "Mountain Bike Team Order: A cycling club buys 4 mountain bikes that cost $199 each. Use the Over Strategy from $200 to find the total cost of the 4 bikes.",
    },
    "3.4": {
        1: "Book-Fair Checkout: At the school book fair, Maya buys a puzzle book for $5.95 and a marker set for $3.78. Use Give & Take to make a whole dollar amount and find her total cost.",
        2: "Robotics Wire Spool: Leo has a 6.4-meter spool of copper wire and cuts off 2.175 meters for a motor coil. Equalize the decimal places with trailing zeros to find how much wire remains.",
        7: "Relay Stopwatch Total: In a two-stage coding drone test, Stage 1 took 7.998 seconds and Stage 2 took 4.356 seconds. Use Give & Take to make 8.000 seconds and find the combined time.",
    },
    "4.3": {
        1: "Rooftop Solar Grid: A school roof has 4 rows of 7 solar panels. Use the Double-Double strategy (doubling 2 × 7) to find the total number of solar panels.",
        2: "Park Tricycle Fleet: A city park rents 3-wheeled cargo tricycles. Double 8 and add one more group of 8 to find how many wheels are on 8 tricycles.",
        5: "Quad-Rotor Camera Drones: Each mini camera drone has 4 propellers. Use Double-Double to find how many propellers are needed for 9 drones.",
        8: "Festival Pennant String: Each triangular festival pennant uses 3 feet of bias tape. Find the total tape needed for 12 pennants by combining 2 groups of 12 and 1 group of 12.",
    },
    "5.1": {
        4: "Microscope Slide Trays (40): A science supply company packs 40 glass slides into rectangular trays with equal rows. Write the prime factorization of 40 and list all 4 possible factor-pair tray layouts.",
        7: "Community Garden Beds (48): A 48-square-foot garden plot is bordered with whole-foot timbers. Break 48 into prime factors to list all 5 possible rectangular length-and-width pairs.",
    },
    "5.2": {
        1: "Beach Fossil Hunt: Leo found 6 fossil shells on the beach, and Maya found 4 times as many fossil shells as Leo. Sketch a multiplicative comparison tape diagram to find how many fossils Maya found.",
        4: "Coding Club Devices: In the after-school coding club, there are 3 times as many laptops as tablets. If the club has 7 tablets, how many total devices (laptops plus tablets) does the club have?",
        5: "Track Practice Laps: Priya ran 4 times as many laps around the track as Devon. If Devon ran 5 laps, how many MORE laps did Priya run than Devon?",
        6: "Winter Coat & Hat Set: A winter jacket costs 5 times as much as a knit hat. Together the jacket and hat cost $72. Use a tape diagram to find the cost of the hat and the cost of the jacket.",
        9: "Baseball Card Collection: Marcus has 4 times as many baseball cards as Noah. If Marcus has 27 MORE cards than Noah, how many baseball cards does each boy have?",
    },
    "5.3": {
        1: "Camp Granola Cases: The camp kitchen orders 25 boxes of granola bars with 28 bars in each box. Use Doubling & Halving twice to find the total number of granola bars mentally.",
        2: "Auditorium Bench Seating: A community hall has 49 wooden benches that each seat 34 people. Use the Over Strategy from 50 benches (50 × 34 - 1 × 34) to find the total seating capacity.",
        3: "Fifteen-Minute Reading Log: Priya reads at a steady pace of 64 words per minute. Split 15 minutes into 10 minutes + 5 minutes to find how many words she reads in 15 minutes.",
        4: "Fifth-Grade Camp Sweatshirts: All 99 fifth graders order a camp sweatshirt for $26 each. Use the Over Strategy from 100 sweatshirts to find the total cost.",
        5: "Animal Shelter Dog Food: Each bag of dry dog food weighs 45 pounds. Use Doubling & Halving to find the total weight of 16 bags donated to the shelter.",
        6: "Ticket Roll Inventory: The carnival committee buys 50 rolls of raffle tickets with 76 tickets on each roll. Use the Five-is-Half-of-Ten (50 is half of 100) strategy to find the total tickets.",
        7: "Soccer Tournament Water Packs: Coach Ortiz buys 98 cases of water bottles with 25 bottles in each case. Use the Over Strategy from 100 cases to find the total water bottles.",
        8: "School Vegetable Garden Area: The fifth-grade class fences a rectangular garden plot that is 35 feet long and 14 feet wide. Use Doubling & Halving to find the area of the garden in square feet.",
        9: "Ceramics Studio Clay Bricks: An art teacher orders 21 cartons of modeling clay with 45 bricks per carton. Split 21 into 20 + 1 to find the total number of clay bricks.",
    },
    "5.4": {
        1: "Basketball Free-Throw Simplifying: In the tournament finals, Maya made 16 out of 24 free throws (16/24). Find the Greatest Common Factor GCF(16, 24) to simplify her free-throw fraction in one step.",
        2: "Two-Loop Trail Run: On Saturday morning, Devon ran a 7/9-mile ridge loop and a 5/6-mile creek loop. Find the Least Common Denominator LCM(9, 6) and calculate his total distance.",
        3: "Cedar Plank Trim: A woodworker has a cedar board that is 4 3/8 feet long and cuts off a 1 5/6-foot brace. Use the Least Common Denominator LCM(8, 6) = 24 and regroup 1 whole to find how much board remains.",
        4: "Wildflower Seed Mix: Elena mixes 7/12 cup of clover seed with 5/18 cup of poppy seed. Use LCM(12, 18) to find the combined volume of seed mix.",
        5: "Cross-Country Split Comparison: At the 1-mile mark, Runner A has covered 7/8 mile while Runner B has covered 3/10 mile. Use LCM(8, 10) to find how much farther Runner A has run.",
        7: "Smoothie Oat Scoops: A breakfast recipe combines 5/12 cup of rolled oats and 1/4 cup of flax meal. Add the two amounts in twelfths and simplify the total using the GCF.",
    },
    "6.1": {
        1: "Coin Jar Nickels: Each nickel is worth 5 cents. Use the Half-of-Ten strategy to find the total value in cents of 14 nickels.",
        2: "Art-Room Paint Markers: One supply box holds 6 paint markers. Build a ratio table to find how many paint markers are in 2 boxes, 5 boxes, and 10 boxes.",
    },
    "6.2": {
        1: "Mosaic Courtyard Tiles: A patio mosaic uses 16 boxes of ceramic tiles with 25 tiles in each box. Use Doubling & Halving to find the total number of ceramic tiles.",
        2: "Robotics Servo Kits: Each robotics starter kit costs $99. Use the Over Strategy from $100 to find the cost of 6 starter kits.",
        3: "Bike-a-Thon Lap Donations: Sponsors pledge $5 for every mile ridden. If the team rides 36 miles in all, use Half-of-Ten (×10 ÷ 2) to find the total donation.",
        4: "Track Meet Water Cases: The athletic department orders 15 cases of sports drinks with 24 bottles per case. Combine 10 cases and 5 cases on a ratio table to find the total bottles.",
        5: "Greenhouse Seedling Bed: A rectangular greenhouse bed measures 14 meters wide by 35 meters long. Use Doubling & Halving to find the area of the bed in square meters.",
        6: "Little-Theater Seating: A school theater has 19 rows with 14 seats in each row. Use the Over Strategy from 20 rows to find the total number of seats.",
        7: "Field-Day Wristband Packs: The PE teacher buys 28 packs of wristbands with 25 wristbands in each pack. Use the Quarter-of-100 strategy (or Doubling & Halving twice) to find the total wristbands.",
        8: "Orchard Peach Crates: A farm truck loads 7 crates of peaches that weigh 98 pounds each. Use the Over Strategy from 100 pounds per crate to find the total weight.",
    },
    "6.3": {
        1: "Equipment Bag Baseballs: Coach Ortiz packs 420 baseballs into mesh bags that hold 15 baseballs each. Build a ratio table for ×15 (using 20 bags and 8 bags) to find how many bags are filled.",
        2: "Classroom Library Bins: The media specialist packs 544 paperbacks into plastic bins that hold 16 books each. Use a ratio table of partial quotients to find how many bins are needed.",
        3: "Farmstand Egg Cartons: A family farm gathers 684 eggs in one morning and packs them into 12-egg cartons. Use partial quotients (starting with 50 × 12) to find how many cartons they fill.",
        6: "Kayak Rental Halving: A summer camp spends $720 renting 16 identical kayaks for the afternoon. Halve both the total cost and the number of kayaks repeatedly to find the rental cost per kayak.",
        8: "Bake-Sale Muffin Boxes: The fifth grade baked 551 mini-muffins to pack into 19-muffin gift boxes. Since 30 boxes would hold 570 muffins, work backward one box to find 551 ÷ 19.",
    },
    "6.4": {
        1: "Science-Fair LED Packs: An electronics supplier ships 900 LED bulbs in boxes of 25 bulbs each. Use partial quotients (or 4 boxes per 100 bulbs) to find how many boxes are in the shipment.",
        2: "Solar Roof Tile Crates: A building crew unloads 1,008 solar roof tiles packed 18 tiles to a crate. Use partial quotients (starting with 50 crates) to find how many crates they unloaded.",
        7: "Timber Beam Load: A flatbed truck carries 1,296 pounds of cedar beams bundle-wrapped into 16 identical packs. Halve both numbers repeatedly to find the weight of each pack.",
        9: "Regional Spelling Bee Packets: A printing press runs 3,264 practice sheets and staples them into 32-sheet packets. Split 3,264 into 3,200 + 64 to find how many packets are made.",
    },
    "7.1": {
        2: "Sub Sandwich Share: Table A splits a giant sub sandwich equally among 3 players (1/3 each), while Table B splits an identical sub among 6 players (1/6 each). Which player gets a larger piece, and how many 1/6 pieces equal one 1/3 piece?",
        5: "Measuring Cup Lineup: Elena pulls out the 1/2-cup, 1/8-cup, and 1/4-cup measuring scoops to make granola. Order the three unit-fraction scoops from smallest to largest.",
        7: "Foot-Long Ruler Inches: An inch is 1/12 of a foot-long ruler. How many 1/12-foot inch segments does it take to build 1 whole foot?",
    },
    "7.2": {
        3: "Quarter-Mile Track Laps: Priya runs 7 laps around a 1/4-mile track (seven 1/4-mile laps). Write her distance as both an improper fraction and a mixed number of miles.",
        7: "Garden Herb Row Sixths: Maya plants basil across 2/3 of her garden row. Leo's identical row is divided into 6 equal sections (sixths). How many 1/6 sections equal 2/3 of a row?",
    },
    "7.3": {
        1: "Half-Cup Measuring Equivalents: While baking cornbread, Leo needs 1/2 cup of milk. How many 1/4-cup scoops, 1/6-cup scoops, or 1/8-cup scoops equal 1/2 cup?",
        4: "Woodshop Foot-to-Inch Trade: A shelf bracket is 1/3 of a foot long. Since a foot is divided into twelfths (inches), how many twelfths of a foot equal 1/3 of a foot?",
        5: "Trail Map Sixths to Twelfths: A nature trail checkpoint is located 5/6 of a mile from the trailhead. If the map grid is marked in twelfths of a mile, how many twelfths equal 5/6 mile?",
    },
    "7.4": {
        1: "Basketball Shooting Accuracy: During practice, Maya made 2/3 of her jump shots and Leo made 5/8 of his jump shots. Rewrite both fractions with denominator 24 to find who had the higher accuracy and by how much.",
        2: "Free-Throw Contest Gap: At the free-throw line, Priya made 7/8 of her shots and Devon made 9/10 of his shots. Compare each player's missing gap to 1 whole (1/8 vs. 1/10) to tell who won.",
        3: "Four-Trail Length Order: Four park trails measure 2/3 mi, 3/4 mi, 5/6 mi, and 7/12 mi. Rewrite all four lengths in twelfths of a mile and order them from shortest to longest.",
        5: "Smoothie Pitcher Portions: Pitcher A is 4/7 full of berry smoothie and Pitcher B is 4/9 full. Without finding a common denominator, use the Same-Numerator rule to tell which pitcher holds more smoothie.",
        6: "Drill-Bit Size Between Benchmarks: A woodworker needs a drill bit with denominator 8 that is thicker than 1/2 inch (4/8 in.) but thinner than 3/4 inch (6/8 in.). Name the fraction.",
        8: "Test Score Comparison: Sam answered 3/4 of the trivia questions correctly on Round 1 and 4/5 correctly on Round 2. Rewrite both scores as hundredths to tell which round was higher.",
        9: "Equal Team Ratios: In Game 1, a soccer team won 6/10 of its matches; in Game 2, they won 9/15 of their matches. Simplify both fractions to lowest terms to compare them.",
    },
    "8.1": {
        2: "Ribbon Scrap Combinations: A craft box needs 5/6 yard of felt trim. Show two different ways to compose 5/6 yard by combining smaller sixth-yard pieces (one way using only 1/6-yard strips).",
        4: "Biscuit Flour Canister: A kitchen canister holds 4 1/6 cups of flour. After Elena scoops out 1 5/6 cups for biscuits, regroup 1 whole cup into 6/6 to find how much flour remains.",
        5: "Paracord Spool Difference: A camp spool has 3 1/4 yards of paracord left, and a lanyard takes 1 3/4 yards. Hop forward on a fraction number line from 1 3/4 to 3 1/4 to find how much cord will be left.",
        8: "Pizza Box Count: After the fifth-grade cast party, there are 19/6 cheese pizzas left on Counter A and 3 4/5 veggie pizzas on Counter B. Write 19/6 as a mixed number and 3 4/5 as an improper fraction.",
    },
    "8.2": {
        1: "Two-Trail Backpack Hike: On Saturday the hiking club covers a 3 3/4-mile morning trail and a 2 2/3-mile afternoon trail. Rewrite both distances in twelfths to find the total miles hiked.",
        3: "Cedar Shelf Cut: A carpenter cuts a 2 5/8-foot brace from a cedar board that is 6 1/4 feet long. Trade 1/4 into eighths and regroup 1 whole foot to find how much board remains.",
    },
    "8.3": {
        9: "Two Berry Recipes: Recipe A uses 3 scoops of a 4/5-cup berry measure (3 × 4/5), while Recipe B uses 4 scoops of a 3/5-cup measure (4 × 3/5). Explain why both recipes use the exact same amount of berries (2 2/5 cups).",
    },
    "8.4": {
        1: "Apple-Wedge Snack Plates: Each whole apple is sliced into 1/6-apple wedges. How many 1/6-apple wedges can the kitchen crew make from 4 whole apples (4 ÷ 1/6)?",
    },
}

# Practice A keystroke overrides for whole-number & decimal rounding and RPN stack duplication
PROBS_A_KEY_OVERRIDES: Dict[str, Dict[int, str]] = {
    "1.1": {
        2: "6 [ENTER] 6 [+] 1 [+]; 6 [ENTER] 6 [+] 2 [+]",
    },
    "1.3": {
        1: "347 [ENTER] 345 [f][>]",
        3: "450 [ENTER] 482 [g][<]",
        9: "350 [ENTER] 50 [+]",
        10: "348 [ENTER] 350 [g][<]",
    },
    "2.1": {
        4: "64839 [ENTER] 64500 [f][>]",
    },
    "3.3": {
        2: "8.362 [g][FIX] 1 [g][RND]; 8.362 [g][FIX] 2 [g][RND]",
        5: "4.953 [g][FIX] 1 [g][RND]",
        9: "2.550 [g][FIX] 1 [g][RND]",
    },
    "4.3": {
        6: "2 [ENTER] 7 [×] 2 [ENTER] 7 [×] [+]",
        8: "24 [ENTER] 24 [+]",
    },
}


def _build_lesson_module(new_sec_num: str) -> Dict[str, Any]:
    bp = LESSON_BLOCK_BLUEPRINTS[new_sec_num]
    src_g, src_sec = bp["source"]
    m = _find_raw_module(src_g, src_sec)

    m["sec_num"] = new_sec_num
    m["bridges_ref"] = bp["bridges_ref"]
    m["diagram_key"] = bp["diagram_key"]
    m["kit_id"] = bp["kit_id"]
    m["kit_name"] = bp["kit_name"]
    m["asset_png"] = bp["asset_png"]
    m["uses_blocks"] = True
    m["block_setup"] = bp["block_setup"]
    m["block_action"] = bp["block_action"]
    m["methods"] = bp["methods"]
    if "story_para" in bp:
        m["story_para"] = bp["story_para"]

    ex1_prob, ex1_ans, ex1_keys, _old_w1, ex1_w2, ex1_w3, check_a = m["ex1"]
    ex1_prob_new = bp.get("ex1_prob", ex1_prob)
    ex1_keys_new = bp.get("ex1_keys", ex1_keys)
    check_a_new = bp.get("check_a", check_a)
    m["ex1"] = (ex1_prob_new, ex1_ans, ex1_keys_new, bp["ex1_w1"], ex1_w2, ex1_w3, check_a_new)

    ex2_title, ex2_prob, ex2_ans, ex2_keys, _old2_w1, ex2_w2, ex2_w3, check_b = m["ex2"]
    ex2_prob_new = bp.get("ex2_prob", ex2_prob)
    ex2_keys_new = bp.get("ex2_keys", ex2_keys)
    check_b_new = bp.get("check_b", check_b)
    m["ex2"] = (ex2_title, ex2_prob_new, ex2_ans, ex2_keys_new, bp["ex2_w1"], ex2_w2, ex2_w3, check_b_new)

    # Apply Practice A keystroke overrides
    if new_sec_num in PROBS_A_KEY_OVERRIDES:
        ka_map = PROBS_A_KEY_OVERRIDES[new_sec_num]
        new_pa = []
        for idx_a, (pr_a, k_a, ans_a) in enumerate(m["probs_a"], start=1):
            new_pa.append((pr_a, ka_map.get(idx_a, k_a), ans_a))
        m["probs_a"] = new_pa

    # Apply Practice B real-life prompt upgrades (removing spoon-fed intermediate answers & bare drills)
    if new_sec_num in PROBS_B_UPGRADES:
        pb_map = PROBS_B_UPGRADES[new_sec_num]
        new_pb = []
        for idx_b, (pr_b, k_b, ans_b) in enumerate(m["probs_b"], start=1):
            new_pb.append((pb_map.get(idx_b, pr_b), k_b, ans_b))
        m["probs_b"] = new_pb

    # Prefix Starter Step 1 scaffolds with flexible "Build or Sketch" classroom station cue
    s1, s2, s3, s4 = [
        st.replace("Starter Step 1: ", "Starter Step 1 (Build or Sketch): ")
        for st in m["starters"]
    ]
    m["starters"] = (s1, s2, s3, s4)
    return m


BLOCKS_UNITS_SPEC: List[Dict[str, Any]] = [
    # =========================================================================
    # UNIT 1: PLACE VALUE STUDIO (PLACE-01) — MAKE-TEN, OPEN LINES, GIVE & TAKE & REGROUPING
    # =========================================================================
    {
        "num": 1,
        "title": "Make-Ten, Give & Take & Multi-Digit Regrouping",
        "bridges_unit": "Bridges Grade 3, Units 1 & 3 (Place Value Studio PLACE-01)",
        "subtitle": "Make-Ten Fact Families, Open Number Line Jumps, Give & Take Compensation & Double-Carry Regrouping",
        "kit_summary": "Place Value Studio (PLACE-01)",
        "hero_png": "place_value_regrouping.png",
        "ccss": "CCSS 3.OA.D.9, 3.NBT.A.1–2",
        "teks": "TEKS 3.2A, 3.4A",
        "best": "FL MA.3.NSO.2.1",
        "story_title": "Trading-Card Binders, Arcade Prize Tickets & the Animal Shelter Drive",
        "story_paragraphs": [
            "On Saturday morning, Leo spread his monster trading-card binder across the living-room rug while Sam dumped out two pockets of crumpled arcade prize tickets and Maya stacked crates of donated dog-food cans for the neighborhood animal shelter. All three of them had a count that actually mattered to them—Leo wanted to know how many cards he had across two partially filled 10-pocket binder pages (8 cards on top and 7 on the bottom, then 9 on top and 7 on the bottom), Sam needed to know if his 48 skee-ball tickets and 35 air-hockey tickets were enough for an 80-ticket mini-skateboard, and Maya had to report the combined total of 198 third-grade cans and 147 fourth-grade cans before the shelter van pulled up.",
            "At first, trying to do the math in their heads made all three of them second-guess themselves. Leo secretly started counting 8 + 7 and 9 + 7 one by one on his fingers under the table and worried his friends would notice how slow it was. Standing in front of the glass prize counter, Sam tried to add 48 + 35 in midair, but the carried 1 kept slipping away and he couldn't tell if he had 73 tickets or 83 tickets.",
            "Meanwhile, bigger numbers tripped up Maya and Sam in two different ways. When Maya tried to make 198 + 147 easier by bumping 198 up to a friendly 200, she couldn't remember whether she was supposed to add 2 or subtract 2 from 147—getting 349 one way and 345 the other way and trusting neither. And when Sam added Friday's 246 talent-show tickets and Saturday's 178 tickets on scratch paper, he forgot both carried 1s and wrote 314, even though 246 + 178 clearly had to be more than 370!",
            "None of them wanted to guess when real trading cards, arcade prizes, and shelter donations were on the line. Across the four lessons in this unit, Leo, Sam, and Maya tackle one problem at a time—discovering how completing a full ten, jumping to friendly tens, moving items between crates without changing the total, and tracking every regrouped ten turn shaky mental guesses into answers they can prove.",
        ],
        "coach_misconception": "Students often add or subtract the same amount to both numbers during addition Give & Take (writing 198 + 245 = 200 + 247), or forget to include the regrouped 10 when adding multi-digit columns.",
        "coach_remediation": "Have the student build both addends on Row A and Row B of the PLACE-01 tray: to raise Row A by +2, those 2 units MUST come out of Row B (-2). When a column reaches 10+, physically snap a Gold [+1] Carry Token onto the next column left.",
        "triad": (
            "1. Concept (Bridges Models): Addition preserves total quantity when units move from one addend to the other (Give & Take: a + b = (a+k) + (b-k)), and every 10 units in one place column bundle into 1 unit in the next column left.",
            "2. 3D Block Build (PLACE-01): Place Digit Blocks [0]–[9] in Row A and Row B of the 6×2 Whole-Number Tray; transfer units between rows for Give & Take or snap Gold [+1] Carry Tokens left when a column reaches 10.",
            "3. Calculator Check (SC-6): Use [▦] (10-Frame Mode) for Make-Ten, [f][LINE] (Open Number Line Mode) to animate jumps, [≠] to prove Give & Take equivalence, and [g][COUNT] (Counters/Number Rack Mode).",
        ),
        "quiz": [
            ("1.1", "Use the Make-Ten strategy to find 8 + 7, and write all 4 equations in the 8, 7, 15 fact family.", "8 + 7 = 10 + 5 = 15 (8+7=15, 7+8=15, 15-8=7, 15-7=8)"),
            ("1.1", "Use Doubles-Plus-One to find 7 + 8, and tell whether the sum of an odd number and an even number is even or odd.", "15 (Odd + Even = Odd)"),
            ("1.2", "Use Open Number Line jumps (or Tens-and-Ones splitting) to evaluate 48 + 35.", "83 (48 + 30 = 78, + 2 = 80, + 3 = 83)"),
            ("1.2", "Use the Adding-Up jump strategy on an open number line from 47 to 82 to find 82 - 47.", "35 (+3 to 50, +30 to 80, +2 to 82)"),
            ("1.3", "Round 348 to the nearest ten and to the nearest hundred.", "Nearest ten = 350; Nearest hundred = 300"),
            ("1.3", "Use Give & Take (+3 / -3) to rewrite 297 + 168 with a friendly hundred and find the sum.", "300 + 165 = 465"),
            ("1.4", "Talent Show Tickets: The school sold 368 tickets on Friday night and 276 tickets on Saturday night. Find the two-night total.", "644 tickets (500 + 130 + 14)"),
            ("1.4", "Climbing Rope Spool: A climbing gym has a 524-foot spool of rope and cuts off 268 feet. How many feet of rope remain?", "256 feet"),
            ("1.3", "Classroom Library: Room 12 has 198 fiction books and 245 nonfiction books. Use Give & Take (+2 / -2) to find the total books.", "200 + 243 = 443 books"),
            ("1.4", "Find the missing tens digit d if 4d6 + 278 = 734 (remember to check whether 6 + 8 regroups 1 ten into the tens column!).", "d = 5 (456 + 278 = 734)"),
        ],
        "modules": [_build_lesson_module("1.1"), _build_lesson_module("1.2"), _build_lesson_module("1.3"), _build_lesson_module("1.4")],
    },
    # =========================================================================
    # UNIT 2: PLACE VALUE STUDIO (PLACE-01) — 10x SHIFTS, CONSTANT DIFFERENCE & MULTIPLES OF 10
    # =========================================================================
    {
        "num": 2,
        "title": "10× Place-Value Shifts, Constant Difference & Multiples of 10",
        "bridges_unit": "Bridges Grade 3 Unit 7 & Grade 4 Units 2 & 4 (Place Value Studio PLACE-01)",
        "subtitle": "Place Value to 1,000,000, Subtracting Across Zeros via Constant Difference & Multiplying by 10s/100s",
        "kit_summary": "Place Value Studio (PLACE-01)",
        "hero_png": "place_value_regrouping.png",
        "ccss": "CCSS 3.NBT.A.3, 4.NBT.A.1–3, 4.NBT.B.4–5",
        "teks": "TEKS 3.4G, 4.2A–B, 4.4A, 4.4D",
        "best": "FL MA.4.NSO.1.1, MA.4.NSO.2.1",
        "story_title": "Arcade Prize Cards, Stadium Scoreboards & Setting Up the Gym Floor",
        "story_paragraphs": [
            "The weekend of the school STEM & Gaming Expo brought big numbers from every direction. At the ticket booth, Marcus had to combine 3,996 morning-pass visitors with 2,458 afternoon-pass visitors and round the stadium scoreboard's two-day total of 64,839 fans to the nearest thousand and ten-thousand. Next door at the arcade counter, Sam had saved up exactly 5,000 points on his swipe card and wanted to redeem 2,647 points for a wireless gaming headset.",
            "Meanwhile, across the gym floor, Leo and Priya were setting up the tournament tables and assembly seating. Leo unpacked 4 collector tins of 60 trading cards each and 6 jumbo decks of 50 cards each, while Priya arranged folding chairs in 30 rows of 40 and 50 rows of 60 and counted LEDs across 6 science-fair kits with 145 LEDs per kit.",
            "Every time a string of zeros showed up, someone hit a wall. Marcus kept mixing up which digit was supposed to decide when rounding 64,839 to the nearest thousand versus the nearest ten-thousand. When Sam wrote 5,000 - 2,647 on scratch paper, borrowing across three zeros in a row left a smudge of crossed-out 9s, 10s, and slash marks that he didn't trust at all. And when Leo multiplied 6 × 50 and Priya multiplied 50 × 60, both of them hesitated—why did 30 × 40 have two zeros (1,200) while 50 × 60 had three zeros (3,000)?",
            "In the four lessons ahead, Marcus, Sam, Leo, and Priya take on each big-number puzzle step by step—learning how place-value shifts explain every zero, why shifting both numbers in a subtraction problem down by 1 eliminates borrowing across zeros altogether, and how to verify every multi-digit answer.",
        ],
        "coach_misconception": "When subtracting 5,000 - 2,647 across zeros, students frequently subtract top-from-bottom (0 - 7 -> 7) or forget to reduce the 5 thousands to 4 thousands after unbundling.",
        "coach_remediation": "Have the student shift BOTH rows on the PLACE-01 tray down by 1 unit (5,000 - 2,647 -> 4,999 - 2,646) so every top socket holds a [9] block and zero borrows are needed, then compare with step-by-step Gold [+1] unbundling.",
        "triad": (
            "1. Concept (Bridges Models): Moving a digit one place left multiplies its value by 10; shifting both minuend and subtrahend by the same amount ±k leaves their difference unchanged (Constant Difference: a - b = (a-1) - (b-1)).",
            "2. 3D Block Build (PLACE-01): Slide digit blocks left across the 6-column Whole-Number Tray for ×10 and ×100, and shift both rows down by -1 to turn [5][0][0][0] into [4][9][9][9] before subtracting.",
            "3. Calculator Check (SC-6): Use [NUM] (Whole-Number Mode) and [f][10ˣ] (Powers of 10), [≠] to prove Constant Difference (5000-2647 = 4999-2646), [f][LINE] for Adding-Up jumps, and [f][RECT] for Open Array area.",
        ),
        "quiz": [
            ("2.1", "In 64,839, how many times as great is a 4 in the ten-thousands place (40,000) as the 4 in the thousands place (4,000)? Round 64,839 to the nearest thousand.", "10 times as great; 65,000"),
            ("2.1", "Use Give & Take (+10 / -10) to rewrite and evaluate 34,990 + 18,450.", "35,000 + 18,440 = 53,440"),
            ("2.2", "Rewrite 5,000 - 2,647 using a Constant Difference shift of -1 on both numbers, then solve with zero borrows.", "4,999 - 2,646 = 2,353"),
            ("2.2", "Use Constant Difference (-1) or Adding Up on an open number line to evaluate 10,000 - 6,485.", "9,999 - 6,484 = 3,515"),
            ("2.3", "Evaluate 6 × 40 and 5 × 60 by multiplying the tens and regrouping every 10 tens into 1 hundred.", "6 × 40 = 24 tens = 240; 5 × 60 = 30 tens = 300"),
            ("2.4", "Find 30 × 29 by adding partial products ((30 × 20) + (30 × 9)) or using the Over Strategy ((30 × 30) - 30).", "600 + 270 = 870"),
            ("2.3", "Crayon Cartons: Each shipping carton holds 4 boxes of 6 crayons, and the art room orders 20 cartons. Find the total crayons.", "24 × 20 = 480 crayons"),
            ("2.4", "Auditorium Chairs: The school auditorium has 7 rows of 38 chairs. Split 38 = 30 + 8 and add the partial products to find the total chairs.", "(7 × 30) + (7 × 8) = 210 + 56 = 266 chairs"),
            ("2.2", "Error Analysis: Subtracting 4,000 - 1,368, a student writes 3,742 because they did not decrement the 4 thousands when unbundling. Find the true difference.", "2,632 (3,999 - 1,367 = 2,632)"),
            ("2.1", "What is the largest whole number that rounds to 50,000 when rounded to the nearest ten-thousand, and to 54,000 when rounded to the nearest thousand?", "54,499"),
        ],
        "modules": [_build_lesson_module("2.1"), _build_lesson_module("2.2"), _build_lesson_module("2.3"), _build_lesson_module("2.4")],
    },
    # =========================================================================
    # UNIT 3: PLACE VALUE STUDIO (PLACE-01) — DOCKED DECIMAL TRAY (TENTHS TO THOUSANDTHS)
    # =========================================================================
    {
        "num": 3,
        "title": "Tenths, Hundredths & Thousandths Decimals",
        "bridges_unit": "Bridges Grade 4 Units 3 & 7 and Grade 5 Unit 3 (Place Value Studio PLACE-01)",
        "subtitle": "Docking the Decimal Tray at (•), Equalizing Decimal Places with [0] Blocks, Rounding & Decimal Give/Take",
        "kit_summary": "Place Value Studio (PLACE-01)",
        "hero_png": "place_value_regrouping.png",
        "ccss": "CCSS 4.NF.C.5–7, 5.NBT.A.1–4, 5.NBT.B.7",
        "teks": "TEKS 4.2E–G, 5.2A–C, 5.3K",
        "best": "FL MA.4.FR.1.2, MA.5.NSO.1.1–5",
        "story_title": "Track-Meet Stopwatches, 3D-Printed Skateboard Spacers & Book-Fair Change",
        "story_paragraphs": [
            "Whenever a project required measurements smaller than 1 whole, Marcus, Sam, Devon, Maya, and Leo noticed how easily decimals played tricks on their eyes. Emptying his bike-repair coin jar on the workbench, Marcus counted 2 dollar bills and 7 pennies—and without thinking twice, he wrote $2.7 in his notebook. Next door on the robotics track, Sam and Elena watched Rover A roll 5/10 meter and then 28/100 meter, while two remote-control cars clocked lap times of 0.6 minutes and 0.54 minutes.",
            "Out on the school track that afternoon, fifth-grade sprint tryouts were timed to the thousandth of a second. Devon crossed the 100-meter finish line in 14.585 seconds while the runner in the next lane finished in 14.6 seconds. Meanwhile, back in the maker room and at the school book fair, Marcus measured three 3D-printed skateboard spacers at 0.45 in., 0.405 in., and 0.5 in., Maya bought a $4.98 sketchbook and a $3.65 gel-pen set, and Leo cut 3.46 meters of LED light strip from an 8.5-meter roll.",
            "Almost every one of those decimals triggered a false alarm. Marcus looked at $2.7 and realized it looked just like $2.70 (2 dollars and 7 dimes, not 7 pennies!). Sam announced that the 0.54-minute lap was longer than 0.6 minutes because '54 beats 6 every time,' and Devon's shoulders slumped when he saw 14.585 against 14.6 because he thought 585 was slower than 6. Worse yet, when Leo lined up 8.5 - 3.46 on paper and saw empty space above the 6, he dropped the 6 straight down to get 5.41 meters!",
            "Decimals only look confusing when invisible trailing zeros hide how many tenths, hundredths, or thousandths you really have. In the four lessons of Unit 3, the friends pick up each project one by one—discovering how dimes, pennies, and thousandths line up and how filling in missing zeros makes every comparison, sum, and difference crystal clear.",
        ],
        "coach_misconception": "Students often apply whole-number length rules to decimals (claiming 0.298 > 0.3 because 298 > 3) or drop down the overhanging hundredths digit when subtracting 8.5 - 3.46.",
        "coach_remediation": "Require students to fill every empty Tenths, Hundredths, or Thousandths socket on the docked PLACE-01 Decimal Tray with a physical [0] block so both Row A and Row B have identical length before comparing, adding, or subtracting.",
        "triad": (
            "1. Concept (Bridges Models): Tenths (1/10 = 10/100 = 100/1,000), hundredths (1/100 = 10/1,000), and thousandths (1/1,000) follow the same 10-to-1 bundling rule to the right of the decimal point (•).",
            "2. 3D Block Build (PLACE-01): Dock the Whole and Decimal Trays at (•), snap trailing [0] blocks into empty decimal sockets to equalize place lengths, and use Gold [+1] Carry Tokens across (•).",
            "3. Calculator Check (SC-6): Use [FDISP] and [f][$] (Currency Mode) for tenths/hundredths, [g][/c] to convert tenths to hundredths, [f][>] / [g][<] to compare decimals, [g][FIX] + [g][RND] to round, [f][IP]/[g][FP] to split, and [f][LINE].",
        ),
        "quiz": [
            ("3.1", "Write 38/100 and 7/10 as decimals, and write 0.7 as an equivalent decimal in hundredths.", "38/100 = 0.38; 7/10 = 0.7 = 0.70 (70/100)"),
            ("3.1", "Convert 3/10 to hundredths and add: 3/10 + 45/100.", "30/100 + 45/100 = 75/100 = 0.75"),
            ("3.2", "Equalize decimal places with a trailing zero to compare 0.4 and 0.38 using >, <, or =.", "0.4 (0.40) > 0.38"),
            ("3.2", "Add 6/10 + 54/100 by converting 6/10 to hundredths, and write the sum as both a mixed number and a decimal.", "114/100 = 1 14/100 = 1.14"),
            ("3.3", "Equalize 3.748 and 3.75 to thousandths to compare them, then round 3.748 to the nearest tenth and nearest hundredth.", "3.748 < 3.750; Nearest tenth = 3.7, Nearest hundredth = 3.75"),
            ("3.4", "Equalize to thousandths and evaluate: 3.4 + 2.085 - 1.65.", "3.400 + 2.085 - 1.650 = 3.835"),
            ("3.3", "Track Tryouts: Order these three 100-meter sprint times from fastest (least) to slowest (greatest): 14.6 s, 14.585 s, 14.605 s.", "14.585 s < 14.600 s < 14.605 s"),
            ("3.4", "Book-Fair Purchase: Maya buys a sketchbook for $4.98 and a gel-pen set for $3.65. Use Give & Take (+0.02 / -0.02) to find her total cost.", "$5.00 + $3.63 = $8.63"),
            ("3.4", "LED Light Strip: Leo cuts 3.46 meters of LED strip from an 8.5-meter roll. How many meters of LED strip remain on the roll?", "8.50 - 3.46 = 5.04 meters"),
            ("3.3", "Error Analysis: A student says 0.298 > 0.3 because 298 > 3. Write 0.3 in thousandths to explain why 0.3 > 0.298.", "0.3 = 0.300 (300 thousandths) > 0.298 (298 thousandths)"),
        ],
        "modules": [_build_lesson_module("3.1"), _build_lesson_module("3.2"), _build_lesson_module("3.3"), _build_lesson_module("3.4")],
    },
    # =========================================================================
    # UNIT 4: PRIME FACTOR STUDIO (PRIME-01) — LOOPS & GROUPS, TOWERS & DIVISION
    # =========================================================================
    {
        "num": 4,
        "title": "Loops & Groups, Commutative Towers & Division Fact Families",
        "bridges_unit": "Bridges Grade 3 Units 2 & 5 and Grade 4 Unit 1 (Prime Factor Studio PRIME-01)",
        "subtitle": "Equal Groups in Lid Sockets, Equal-Height Commutative Towers, Doubling Towers & Missing-Factor Division",
        "kit_summary": "Prime Factor Studio (PRIME-01)",
        "hero_png": "prime_studio_commutativity.png",
        "ccss": "CCSS 3.OA.A.1–4, 3.OA.B.5–6, 3.OA.C.7",
        "teks": "TEKS 3.4D–F, 3.4J–K, 3.5D",
        "best": "FL MA.3.AR.1.1, MA.3.NSO.2.2–4",
        "story_title": "Greenhouse Ladybugs, Bakery Muffin Tins & LEGO Robotics Beams",
        "story_paragraphs": [
            "At the beginning of the school year, Sam stared at the 10-by-10 multiplication poster on the classroom wall—100 separate facts—and felt sure he would never remember them all, especially when division showed up right afterward and felt like another 100 facts piled on top. All around him, though, his friends were running into real projects where counting one by one was way too slow.",
            "In the school greenhouse, Priya placed 6 helpful ladybugs on each of 4 pepper plants (4 × 6) while Maya released 6 ladybugs onto each of 7 fern fronds (7 × 6). In the kitchen next door, Elena filled a rectangular muffin pan that had 3 rows of 6 cups (3 × 6) and rotated it 90 degrees on the counter into 6 rows of 3 cups (6 × 3). Over at the robotics table, Leo bolted together 7-stud LEGO beams—3 beams for a robot base (3 × 7) and 4 beams for an arm (4 × 7)—and counted solar panels across a 4-row roof and a 3-row awning with 9 panels per row. Finally, four friends opened a 28-card collector box to share equally (28 ÷ 4) while Priya packed 45 apples into 5-apple bags (45 ÷ 5).",
            "At first, everyone hit a different snag. Maya lost her place halfway through skip-counting 7 groups of 6 ladybugs and couldn't tell if she was at 36 or 42. Sam thought 3 × 6 and 6 × 3 were two completely separate facts he had to memorize from scratch. Leo froze whenever 4-times or 7-times facts showed up. And Priya assumed division meant memorizing a brand-new set of 100 division answers.",
            "What none of them realized yet was that multiplication and division aren't 200 disconnected facts at all. Across the four lessons in this unit, the friends pick up each project one by one—discovering how equal groups build up, why turning an array sideways cuts the multiplication chart in half, how simple doubling unlocks 4s and 7s, and why every division problem is just a multiplication problem with one factor missing.",
        ],
        "coach_misconception": "Students often memorize multiplication facts as isolated flashcards without seeing that 4×n is just double 2×n, or that division 28 ÷ 4 is finding the missing factor in 4 × ? = 28.",
        "coach_remediation": "Have the student physically snap one [2] block onto [7] for 2×7 = 14 and a second [2] block on top for 4×7 = 28, then lift [2][2] (= 4) back off [2][2][7] (= 28) to see that division and multiplication are inverse actions on the same tower.",
        "triad": (
            "1. Concept (Bridges Models): Multiplication combines equal groups (g × s), obeys the Commutative (a×b = b×a) and Associative ((a×b)×c = a×(b×c)) laws, and reverses via missing-factor division (c ÷ a = b).",
            "2. 3D Block Build (PRIME-01): Place equal factor towers in Lid sockets A1..Ak for Loops & Groups, compare reordered prime stacks at identical millimeter heights, and remove divisor blocks to divide.",
            "3. Calculator Check (SC-6): Step through Loops & Groups with [g][REP] and [g][COUNT], check rotated arrays with [f][RECT] and [f][LINE], verify prime towers with [g][FACT], and divide with [g][÷R].",
        ),
        "quiz": [
            ("4.1", "Sketch 4 equal groups of 6 and write both the repeated-addition equation and the multiplication equation for the total.", "6 + 6 + 6 + 6 = 24; 4 × 6 = 24"),
            ("4.2", "Write the two commutative multiplication equations for a 3-by-6 rectangular array and find the product.", "3 × 6 = 18 and 6 × 3 = 18"),
            ("4.3", "Start with 1 × 7 = 7, double to find 2 × 7, and double again (Double-Double) to find 4 × 7.", "2 × 7 = 14; 4 × 7 = 28"),
            ("4.3", "Evaluate: (a) 0 × 9   (b) 1 × 8   (c) 3 × 7 (Double 7 plus one more 7)   (d) 4 × 8 (Double-Double 8).", "(a) 0   (b) 8   (c) 21   (d) 32"),
            ("4.4", "Find the quotient 28 ÷ 4 and write all 4 equations in the 4, 7, 28 multiplication and division fact family.", "7 (4×7=28, 7×4=28, 28÷4=7, 28÷7=4)"),
            ("4.4", "Solve for the missing number in each equation: (a) 6 × ? = 42   (b) ? ÷ 6 = 8.", "(a) 7   (b) 48"),
            ("4.1", "Windowsill Herb Pots: Priya places 5 pots on a windowsill with 4 basil seeds in each pot. How many basil seeds did she plant in all?", "5 × 4 = 20 seeds"),
            ("4.2", "Bakery Muffin Tin: A baking pan has 4 rows of 7 muffin cups. If you rotate the pan 90°, what is the new row-by-column array and total cups?", "7 rows of 4 cups = 28 cups"),
            ("4.4", "Orchard Apple Bags: A 35-apple basket is packed equally into 5 bags. How many apples go in each bag?", "35 ÷ 5 = 7 apples per bag"),
            ("4.3", "Error Analysis: A student says 0 × 8 = 8. Use an equal-groups story (0 bags with 8 apples per bag) to explain why 0 × 8 = 0.", "0 groups of 8 means 0 items in all -> 0"),
        ],
        "modules": [_build_lesson_module("4.1"), _build_lesson_module("4.2"), _build_lesson_module("4.3"), _build_lesson_module("4.4")],
    },
    # =========================================================================
    # UNIT 5: PRIME FACTOR STUDIO (PRIME-01) — PRIMES, TAPE DIAGRAMS, DOUBLING/HALVING & GCF/LCM
    # =========================================================================
    {
        "num": 5,
        "title": "Primes, Multiplicative Tape Diagrams, Doubling/Halving & GCF/LCM",
        "bridges_unit": "Bridges Grade 4 Units 1 & 2 and Grade 5 Units 1, 2 & 4 (Prime Factor Studio PRIME-01)",
        "subtitle": "Factor-Pair Tower Splits, Multiplicative Tape Diagrams on the A1..B5 Lid, Factor-2 Transfer & Venn GCF/LCM",
        "kit_summary": "Prime Factor Studio (PRIME-01)",
        "hero_png": "prime_lcm_gcd_venn.png",
        "ccss": "CCSS 4.OA.A.1–2, 4.OA.B.4, 5.NBT.B.5, 5.NF.A.1",
        "teks": "TEKS 4.4C–D, 5.3B, 5.3H",
        "best": "FL MA.4.AR.1.1, MA.4.AR.3.1, MA.5.FR.2.1",
        "story_title": "Fossil Display Cases, Theater Seating & Bike-Trail Checkpoints",
        "story_paragraphs": [
            "Getting ready for the school Nature & Community Showcase, Maya, Leo, Sam, Zoe, and Devon ran into four puzzles in a single afternoon. At the nature museum booth, Maya had 24 fossil shells and 19 fossilized shark teeth to arrange into rectangular glass display trays, while Leo compared their weekend fossil counts—where Leo had found 9 fossils, Maya had found 4 times as many as Leo, and a second pair of crates held 45 fossils in all.",
            "Down the hall in the community theater, Sam was trying to count the total seats in 16 rows with 35 seats per row (35 × 16) and price 99 warm-up jackets at $42 each (99 × 42). Meanwhile, out at the park trailhead, Zoe and Devon were mapping a bike route that connected a 5/12-mile wooded loop with a 7/18-mile creek loop (5/12 + 7/18).",
            "Every one of those problems tripped someone up on the first try. Maya found four neat rectangular layouts for her 24 fossil shells (1×24, 2×12, 3×8, and 4×6), but 19 shark teeth left awkward gaps in every tray except one skinny row of 19. When Leo heard that Maya had 4 times as many fossils as he did and that together they had 45, he tried dividing 45 by 4 and got stuck with a remainder. Sam tried to simplify 35 × 16 by doubling BOTH numbers to 70 × 32, getting an answer four times too big! And Devon started multiplying 12 × 18 = 216 just to find a common denominator for the two bike-trail fractions.",
            "Across the four lessons in this unit, the friends untangle each mystery one by one—discovering what makes a number prime or composite, why a '4 times as many' total actually splits into 5 equal parts, why doubling one factor requires halving the other, and how shared building blocks give you the Least Common Denominator in seconds.",
        ],
        "coach_misconception": "Students often double BOTH factors instead of doubling one and halving the other, or add the baseline out of a multiplicative comparison ('4 times as many, total 40' -> dividing 40 by 4 instead of 4 + 1 = 5 parts).",
        "coach_remediation": "Have the student physically move an existing [2] block from one tower to the other (never reaching into the box for an extra [2] block!), and occupy 1 socket in Row B1 plus k sockets in Row A1..Ak so they count all k + 1 occupied sockets before dividing.",
        "triad": (
            "1. Concept (Bridges Models): Composite numbers factor uniquely into primes; transferring a factor of 2 between two numbers preserves their product ((a×2)×(b÷2) = a×b); GCF is the prime intersection and LCM is the prime union.",
            "2. 3D Block Build (PRIME-01): Partition composite towers into factor pairs, build 'k times as many' Tape Diagrams in sockets A1..Ak vs. B1, move a [2] block between towers for Doubling/Halving, and use the Venn Tray for GCF/LCM.",
            "3. Calculator Check (SC-6): Test primality with [PRIME], factor with [g][FACT] & [f][C.FAC], check squares with [x²]/[f][√x], verify tape ratios with [g][a:b], test Doubling/Halving with [≠], and use [GCF] & [f][LCM].",
        ),
        "quiz": [
            ("5.1", "List all 4 factor pairs (8 factors) of 24 and tell whether 24 is prime or composite. What about 29?", "1×24, 2×12, 3×8, 4×6 (composite); 29 is prime (only 1×29)"),
            ("5.1", "Why does the square number 36 have an ODD number of factors (9 factors: 1, 2, 3, 4, 6, 9, 12, 18, 36)?", "Because 6 × 6 pairs the factor 6 with itself!"),
            ("5.3", "Use Doubling & Halving twice to rewrite and evaluate 35 × 16 and 25 × 36 mentally.", "35 × 16 = 70 × 8 = 140 × 4 = 560; 25 × 36 = 50 × 18 = 100 × 9 = 900"),
            ("5.3", "Use the Bridges Over Strategy (100 groups minus 1 group) to evaluate 99 × 42.", "(100 × 42) - (1 × 42) = 4,200 - 42 = 4,158"),
            ("5.4", "Find the Greatest Common Factor (GCF) and Least Common Multiple (LCM) of 12 and 18, then add 5/12 + 7/18.", "GCF = 6, LCM = 36; 15/36 + 14/36 = 29/36"),
            ("5.4", "Find the Least Common Denominator (LCM) of 8 and 12, then evaluate 7/8 - 5/12.", "LCD = 24; 21/24 - 10/24 = 11/24"),
            ("5.2", "Fossil Display Cases: Leo found 8 fossils, and Maya found 4 times as many fossils as Leo. Sketch a tape diagram to find Maya's fossils, their combined total, and the difference.", "Maya = 32; Total (5 parts) = 40; Difference (3 parts) = 24"),
            ("5.2", "Book Donation Crates: Two crates hold 54 books in all. The large crate holds 5 times as many books as the small crate. How many books are in each crate?", "6 equal parts total -> 54 ÷ 6 = 9 in small crate, 45 in large crate"),
            ("5.3", "Theater Seating: A community theater has 16 rows with 45 seats in each row. Use Doubling & Halving to find the total seats.", "16 × 45 = 8 × 90 = 720 seats"),
            ("5.3", "Error Analysis: To compute 25 × 16, Sam doubles BOTH numbers to 50 × 32 = 1,600. Explain why you must halve 16 when you double 25.", "Doubling both multiplies the product by 4; halving 16 to 8 while doubling 25 to 50 keeps the product constant at 50 × 8 = 400"),
        ],
        "modules": [_build_lesson_module("5.1"), _build_lesson_module("5.2"), _build_lesson_module("5.3"), _build_lesson_module("5.4")],
    },
    # =========================================================================
    # UNIT 6: PRIME FACTOR STUDIO (PRIME-01 LID) — RATIO TABLES, CONVERSIONS & PARTIAL QUOTIENTS
    # =========================================================================
    {
        "num": 6,
        "title": "Ratio Tables, Multi-Digit Multiplication & Partial Quotients",
        "bridges_unit": "Bridges Grade 3 Units 2 & 8, Grade 4 Units 1, 2 & 6, Grade 5 Units 1, 4 & 7 (PRIME-01 Lid)",
        "subtitle": "5-Column Ratio Tables on (A1,B1)..(A5,B5), Multi-Digit Multiplication & Reverse Ratio Table Division",
        "kit_summary": "Prime Factor Studio (PRIME-01)",
        "hero_png": "prime_lcm_gcd_venn.png",
        "ccss": "CCSS 3.OA.C.7, 4.NBT.B.5–6, 5.NBT.B.6",
        "teks": "TEKS 3.4E, 4.4D–F, 5.3C",
        "best": "FL MA.4.NSO.2.2–4, MA.5.NSO.2.2",
        "story_title": "Card Booster Packs, Hiking-Boot Orders & Library Book Boxes",
        "story_paragraphs": [
            "On club supply day, Leo, Priya, Sam, and Maya had a clipboard full of group orders and packing jobs. At the game table, Leo needed to count the cards in 8 and 14 holographic booster packs (with 5 cards per pack) and pack 5 granola bars into each of 12 and 14 trail packs. Across the room, Priya was helping order 16 packs of 25 field-day wristbands (16 × 25), 15 cases of 24 water bottles (15 × 24), and 19 cases of 14 hiking boots (19 × 14).",
            "Then the job flipped from multiplying packs to dividing big totals into containers. Sam and Maya had 504 wooden board-game tokens to bag into 18-token velvet pouches (504 ÷ 18) and 475 library paperbacks to pack into cardboard boxes that held 16 books each (475 ÷ 16). Next door, the robotics team had 1,344 LEGOtechnic pins to split equally across 28 robot kits (1,344 ÷ 28) and a $94.50 pizza bill to split among 18 teammates ($94.50 ÷ 18).",
            "At first, every one of those calculations looked like a chore. Leo didn't know a 14-times table for 14 × 5, and Priya hated multiplying 19 × 14 digit-by-digit on scratch paper when 19 cases was just 1 case short of a super-easy 20 cases. Worse, Sam stared at the long-division brackets for 504 ÷ 18, 475 ÷ 16, and 1,344 ÷ 28 with dread—and when he typed 475 ÷ 16 into a phone calculator, it read 29.6875, which didn't tell him how many leftover books were sitting on the rug or whether 29 boxes was enough!",
            "Across the four lessons in Unit 6, Leo, Priya, Sam, and Maya discover how scaling friendly landmark multiples (1, 2, 5, 10, 20, 40) lets you build up to any multiplication product in two or three quick steps—and run the exact same table in reverse to solve multi-digit division and remainders with zero long-division guesswork.",
        ],
        "coach_misconception": "Students often lose track of which partial quotients they subtracted during long division, or forget to add +1 container when a real-life division problem leaves a remainder (e.g., 29 R2 boxes).",
        "coach_remediation": "Have the student build the landmark columns (×1, ×2, ×5, ×10, ×20) of the divisor across (A1,B1)..(A5,B5) on the PRIME-01 lid so every partial product in Row B stays paired with its exact partial quotient directly above it in Row A.",
        "triad": (
            "1. Concept (Bridges Models): A Ratio Table scales both quantities by the same multiplier across columns (a:b -> ka:kb) and allows columns to be added or subtracted (Distributive Property) for both multiplication and partial-quotients division.",
            "2. 3D Block Build (PRIME-01 Lid): Put the unit rate in (A1,B1), stack identical prime multiplier blocks across (A2,B2)..(A5,B5), and sum Row A partial quotients whose Row B partial products add to the dividend.",
            "3. Calculator Check (SC-6): Step through Ratio Table columns with [g][a:b] (and press [▦] inside Ratio Mode to toggle the 4-column table), check Open Arrays with [f][RECT], and verify quotients and remainders with [g][÷R] and [FDISP].",
        ),
        "quiz": [
            ("6.1", "In a Ratio Table where 1 pack holds 5 cards, write the entries for 4, 8, and 10 packs, then combine 10 + 4 packs to find 14 × 5.", "4:20, 8:40, 10:50 -> 14 × 5 = 50 + 20 = 70 cards"),
            ("6.2", "Use a Ratio Table with base (1, 24) to evaluate: (a) 15 × 24 (10×24 + 5×24)   (b) 19 × 24 (20×24 - 1×24).", "(a) 240 + 120 = 360   (b) 480 - 24 = 456"),
            ("6.2", "Use Doubling & Halving to rewrite and evaluate 35 × 18.", "70 × 9 = 630"),
            ("6.3", "Build a Ratio Table of partial quotients for divisor 18 (×10=180, ×20=360, ×5=90, ×3=54) to divide 504 ÷ 18.", "360 + 90 + 54 = 504 -> 20 + 5 + 3 = 28"),
            ("6.4", "Divide 1,344 ÷ 48 using partial quotients (20×48 = 960, 5×48 = 240, 3×48 = 144) or by halving both numbers.", "20 + 5 + 3 = 28"),
            ("6.4", "Use equivalent division (halving both dividend and divisor repeatedly) to simplify 864 ÷ 24 down to division by 3, then solve.", "864÷24 = 432÷12 = 216÷6 = 108÷3 = 36"),
            ("6.1", "Firefly Jars: 15 glass jars hold 5 fireflies each. Combine the 10-jar total and 5-jar total to find how many fireflies there are in all.", "50 + 25 = 75 fireflies"),
            ("6.3", "Library Book Boxes: 698 library books are packed 24 per box. Find the quotient and remainder, and tell how many boxes are needed to pack every book.", "29 R2 -> 30 boxes needed"),
            ("6.4", "Field Trip Buses: 1,550 people ride charter buses that hold 36 passengers each. Find the quotient, remainder, and number of buses needed.", "43 R2 -> 44 buses needed"),
            ("6.3", "Check 410 ÷ 24 using the Division Algorithm (Divisor × Quotient + Remainder = Dividend): if Quotient = 17, what is the Remainder?", "17 × 24 = 408 -> Remainder = 2 (17 R2)"),
        ],
        "modules": [_build_lesson_module("6.1"), _build_lesson_module("6.2"), _build_lesson_module("6.3"), _build_lesson_module("6.4")],
    },
    # =========================================================================
    # UNIT 7: 84 MM FRACTION STUDIO (FRAC-01) — UNIT FRACTIONS, EQUIVALENCE & BENCHMARKS
    # =========================================================================
    {
        "num": 7,
        "title": "Unit Fractions, Equivalence & Fraction Benchmarks",
        "bridges_unit": "Bridges Grade 3 Units 4, 6 & 7 and Grade 4 Units 3 & 7 (84 mm Fraction Studio FRAC-01)",
        "subtitle": "84.0 mm Proportional Fraction Towers, Twin Comparator Equivalence & 1/2 (42 mm) / 1-Whole (84 mm) Benchmarks",
        "kit_summary": "84 mm Fraction Studio (FRAC-01)",
        "hero_png": "fraction_studio_common_denominator.png",
        "ccss": "CCSS 3.NF.A.1–3, 4.NF.A.1–2",
        "teks": "TEKS 3.3A–H, 4.3C–D",
        "best": "FL MA.3.FR.1.1–3, MA.3.FR.2.1–2, MA.4.FR.1.3–4",
        "story_title": "Soccer Pizza Parties, Kitchen Measuring Scoops & Free-Throw Contests",
        "story_paragraphs": [
            "At the end-of-season soccer pizza party, the coach set one giant cheese pizza on Table A for 4 players to share equally and an identical giant pizza on Table B for 8 players to share equally. Sam sprinted to grab a seat at Table B, grinning because '8 is twice as big as 4, so 1/8 of a pizza has to be way bigger than 1/4!' When his skinny slice arrived, Sam stared at his plate in disbelief—how had a bigger number on the bottom given him half as much pizza?",
            "All weekend, fractions kept challenging everyone's instincts. Out on the 1/4-mile school track, Devon ran 6 laps (6/4 miles) and Zoe ran 7 laps (7/4 miles), while Maya ate 3/4 of a sub sandwich and Leo ate 3/8. Back in the kitchen, Elena was halfway through making Saturday pancakes when she saw that her 1/2-cup and 1/3-cup scoops were dirty in the dishwasher—leaving only the smaller 1/4-cup, 1/6-cup, and 1/12-cup scoops clean in the drawer when she needed 1/2 cup of milk and 2/3 cup of oats!",
            "Later on the basketball court, Maya made 2/3 of her shots while Leo made 5/8, and at the free-throw line Priya made 3/4 of her shots while Sam made 5/6. Sam immediately declared that 3/4 and 5/6 were a tie because 'we are both missing just 1 shot from a whole!'—and neither of them was sure how to prove who had actually won without guessing.",
            "Across the four lessons of Unit 7, Sam, Elena, Devon, Zoe, Maya, Leo, and Priya take on each fraction dilemma—discovering why sharing one whole among more people makes each piece smaller, how fractions past 1 whole turn into mixed numbers, how smaller scoops team up to match larger scoops exactly, and why comparing the missing gap to 1 Whole settles even the closest contest.",
        ],
        "coach_misconception": "Students routinely assume that a larger denominator means a larger fraction (claiming 1/8 > 1/4 or 3/6 > 3/4 because 8 > 4 and 6 > 4), or think 5/6 and 7/8 are equal because both are 'missing 1 piece'.",
        "coach_remediation": "Have the student stand the 1/4 block (21.0 mm) next to the 1/8 block (10.5 mm) in the FRAC-01 Comparator Lid, and stand 5/6 (70.0 mm) and 7/8 (73.5 mm) next to the 84.0 mm 1-Whole block so they see that the missing 1/8 gap (10.5 mm) is smaller than the missing 1/6 gap (14.0 mm).",
        "triad": (
            "1. Concept (Bridges Models): Splitting an 84.0 mm whole into more equal parts makes each unit fraction shorter (1/8 < 1/4); multiplying numerator and denominator by k splits each block into k smaller pieces without changing total height.",
            "2. 3D Block Build (FRAC-01): Slide fraction stacks into Track A and Track B of the Twin Comparator Lid to test dead-flush equivalence, compare against the 42.0 mm (1/2) benchmark, and inspect the gap below the 84.0 mm (1 Whole) post.",
            "3. Calculator Check (SC-6): Enter exact fractions with Two-Dot notation ([.] n [.] d), compare on the number line with [f][LINE] and [f][>]/[g][<], simplify with [g][SIMP], convert denominators with [g][/c], and toggle [f][d/c] & [FDISP].",
        ),
        "quiz": [
            ("7.1", "Which unit fraction of an identical whole is greater: 1/4 or 1/8? Write five fourths (5/4) as a mixed number.", "1/4 > 1/8 (fewer equal parts = larger piece); 5/4 = 1 1/4"),
            ("7.1", "How many sixths (1/6) equal 1/2, and how many sixths equal 1 Whole?", "3/6 = 1/2; 6/6 = 1 Whole"),
            ("7.2", "Compare using >, <, or =: (a) 3/8 ___ 5/8   (b) 3/4 ___ 3/6   (c) 2/3 ___ 2/6.", "(a) 3/8 < 5/8   (b) 3/4 > 3/6   (c) 2/3 > 2/6"),
            ("7.3", "Find the equivalent fractions for 2/3 with denominator 6 and denominator 12.", "2/3 = 4/6 = 8/12"),
            ("7.3", "Write four equivalent fractions equal to the benchmark 1/2 (using denominators 4, 6, 8, and 12).", "1/2 = 2/4 = 3/6 = 4/8 = 6/12"),
            ("7.4", "Use the benchmark 1/2 and distance to 1 Whole to order 3/8, 1/2, 3/4, 4/5, and 7/8 from least to greatest.", "3/8 < 1/2 < 3/4 < 4/5 < 7/8"),
            ("7.3", "Pancake Measuring Scoops: Elena needs 3/4 cup of milk, but she only has a 1/8-cup scoop. How many 1/8-cup scoops equal 3/4 cup?", "6 scoops (3/4 = 6/8)"),
            ("7.4", "Free-Throw Contest: Priya made 5/6 of her shots, Leo made 7/8, and Maya made 11/12. Compare each player's missing gap to 1 Whole to order them from least to greatest.", "5/6 < 7/8 < 11/12 (missing gaps: 1/6 > 1/8 > 1/12)"),
            ("7.4", "Garden Plot Comparison: Bed A is 2/3 planted with strawberries and Bed B is 5/8 planted. Rewrite both with denominator 24 to tell which bed has more strawberries.", "2/3 = 16/24 > 5/8 = 15/24 (Bed A by 1/24)"),
            ("7.2", "Error Analysis: Sam says 2/6 > 2/3 because 6 > 3. Use fair-sharing or fraction bars to explain why 2/3 > 2/6.", "Splitting the same whole into 6 parts makes each part half as big as splitting into 3 parts (1/3 = 2/6, so 2/3 = 4/6 > 2/6)"),
        ],
        "modules": [_build_lesson_module("7.1"), _build_lesson_module("7.2"), _build_lesson_module("7.3"), _build_lesson_module("7.4")],
    },
    # =========================================================================
    # UNIT 8: 84 MM FRACTION STUDIO (FRAC-01) — ADD, SUBTRACT, REGROUP, MULTIPLY & DIVIDE
    # =========================================================================
    {
        "num": 8,
        "title": "Adding, Subtracting, Multiplying & Dividing Fractions",
        "bridges_unit": "Bridges Grade 4 Units 3 & 6 and Grade 5 Units 2, 5 & 7 (84 mm Fraction Studio FRAC-01)",
        "subtitle": "Unbundling 84 mm Wholes, Trading for Common Denominators, Repeated Towers (n × a/b) & Unit-Fraction Division",
        "kit_summary": "84 mm Fraction Studio (FRAC-01)",
        "hero_png": "fraction_studio_twin_comparator.png",
        "ccss": "CCSS 4.NF.B.3–4, 5.NF.A.1–2, 5.NF.B.3–4, 5.NF.B.7",
        "teks": "TEKS 4.3E–F, 5.3H–L",
        "best": "FL MA.4.FR.2.2–4, MA.5.FR.1.1, MA.5.FR.2.1–4",
        "story_title": "Campfire Apple Cider, Paracord Bracelets, Berry Smoothies & Sub Sandwiches",
        "story_paragraphs": [
            "Getting ready for the fifth-grade autumn campout and picnic, Elena, Maya, Leo, Sam, and Devon ran into four fraction problems in the kitchen and at the craft table. First, Elena combined leftover cheese pizzas from two drama-club tables (2 5/8 + 1 7/8), measured 1 5/6 cups of biscuit flour out of a canister that held 4 1/6 cups (4 1/6 - 1 5/6), and poured 2 3/8 quarts of hot apple cider from a full 5-quart pitcher (5 - 2 3/8). Next to her, Maya had 4 1/4 yards of paracord on a spool and needed to cut off 1 5/6 yards for a woven camp lanyard (4 1/4 - 1 5/6).",
            "Over at the snack counter, Elena was blending 6 berry smoothies that each needed 3/4 cup of strawberries (6 × 3/4) while Devon filled 8 water bottles that each held 2/5 liter (8 × 2/5). And out at the picnic tables, Elena sliced 3 whole foot-long sub sandwiches into 1/4-sandwich servings (3 ÷ 1/4) while 3 friends shared 1/4 of a pan of leftover brownies equally (1/4 ÷ 3).",
            "Every single one of those fraction operations triggered a classic paper trap. When Elena tried to subtract 4 1/6 - 1 5/6 and saw that 1/6 was smaller than 5/6, she almost borrowed a 10 from the 4 to write 3 11/6—as if sixths worked like base-10 ones! When Sam multiplied 6 × 3/4 for the 6 smoothies, he multiplied both the numerator and the denominator by 6 to get 18/24, and couldn't figure out why 6 smoothies would take less than 1 cup of strawberries. And when Elena wrote 3 ÷ 1/4 = 12 for the 3 sub sandwiches, Sam protested: 'How can DIVIDING 3 make the answer 12?! Dividing is supposed to make numbers smaller!'",
            "Across the four lessons of Unit 8, the friends take on each campout problem one at a time—discovering what 1 whole really unbundles into when subtracting mixed numbers, how to trade unlike fractions into matching pieces, why multiplying a fraction by a whole number only multiplies the number of pieces, and why 'how many 1/4-subs fit inside 3 wholes?' is the exact opposite of splitting 1/4 of a brownie pan among 3 friends.",
        ],
        "coach_misconception": "When subtracting 4 1/6 - 1 5/6, students often borrow 10 instead of 6/6 (writing 3 11/6) or flip the fractional parts (5/6 - 1/6 = 4/6 -> 3 4/6); when multiplying 5 × 3/4, they multiply both top and bottom by 5 (15/20).",
        "coach_remediation": "Have the student physically trade one 84.0 mm Whole block for six 14.0 mm 1/6 blocks (so 4 1/6 becomes 3 Wholes + 7 sixths = 3 7/6), and build 5 × 3/4 with fifteen 21.0 mm 1/4 blocks grouped beside three 84.0 mm Whole blocks (3 3/4).",
        "triad": (
            "1. Concept (Bridges Models): Adding/subtracting fractions requires same-size unit pieces (common denominator); n × (a/b) is n copies of a/b (= (n×a)/b); W ÷ (1/b) counts how many 1/b fit in W (= W×b), while (1/b) ÷ W splits 1/b into W equal shares (= 1/(b×W)).",
            "2. 3D Block Build (FRAC-01): Trade 84.0 mm Whole blocks into b/b unit blocks when regrouping, trade unlike bars into dead-flush 1/12 (7 mm) bars, group n × (a/b) stacks against 84 mm Wholes, and pack/split unit blocks in the Comparator Lid.",
            "3. Calculator Check (SC-6): Enter mixed numbers with Two-Dot syntax (w [.] n [.] d), unbundle improper fractions with [f][d/c], hop along Double Number Lines in [f][LINE] mode, trade denominators with [g][/c], and compare [g][÷R] vs. [FDISP].",
        ),
        "quiz": [
            ("8.1", "Add 5/8 + 6/8 and bundle 8/8 into 1 Whole to write the sum as a mixed number.", "11/8 = 1 3/8"),
            ("8.1", "Regroup 1 Whole into 6/6 (rewriting 4 1/6 as 3 7/6) to evaluate 4 1/6 - 1 5/6.", "3 7/6 - 1 5/6 = 2 2/6 = 2 1/3"),
            ("8.2", "Rewrite with common denominator 12 to evaluate: (a) 1 3/4 + 2 5/6   (b) 4 1/4 - 1 5/6.", "(a) 1 9/12 + 2 10/12 = 4 7/12   (b) 3 15/12 - 1 10/12 = 2 5/12"),
            ("8.3", "Evaluate 5 × 3/4 and write the product as both an improper fraction and a mixed number.", "15/4 = 3 3/4"),
            ("8.3", "Evaluate 6 × 2 2/3 by splitting into (6 × 2) + (6 × 2/3), and find 3/4 of 24.", "12 + 12/3 = 16; 3/4 of 24 = 18"),
            ("8.4", "Evaluate and contrast: (a) 3 ÷ 1/4 ('how many fourths fit in 3 wholes?')   (b) 1/4 ÷ 3 ('1/4 split into 3 equal shares').", "(a) 12   (b) 1/12"),
            ("8.2", "Craft Ribbon Roll: From a 5-yard roll of ribbon, Leo cuts pieces of 1 2/3 yd and 1 3/4 yd. Rewrite in twelfths to find how much ribbon is left.", "5 - 3 5/12 = 1 7/12 yards"),
            ("8.3", "Smoothie Bar: Each berry smoothie uses 3/4 cup of strawberries. How many cups of strawberries are needed to blend 7 smoothies?", "7 × 3/4 = 21/4 = 5 1/4 cups"),
            ("8.4", "Camp Trail Mix & Cider: (a) How many 1/3-cup servings are in 6 cups of cider (6 ÷ 1/3)? (b) If 4 hikers equally share 1/2 lb of trail mix (1/2 ÷ 4), how much does each get?", "(a) 18 servings   (b) 1/8 lb each"),
            ("8.3", "Error Analysis: To compute 4 × 2/3, a student multiplies both numerator and denominator by 4 and writes 8/12. Explain why the denominator stays 3 and give the true product.", "Multiplying top and bottom by 4 makes an equivalent fraction (8/12 = 2/3); 4 groups of 2 thirds is 8 thirds = 8/3 = 2 2/3"),
        ],
        "modules": [_build_lesson_module("8.1"), _build_lesson_module("8.2"), _build_lesson_module("8.3"), _build_lesson_module("8.4")],
    },
]


BLOCKS_DATASET: Dict[str, Any] = compile_grade_dataset(35, BLOCKS_UNITS_SPEC)
BLOCKS_DATASET["is_block_edition"] = True
BLOCKS_DATASET["grade_label"] = "3–5"
