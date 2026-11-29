#!/usr/bin/env python3
"""
Full-Width Bridges in Mathematics Visual Model & Hands-On Block Diagrams for all 45 Sections
(1.1–10.4) of the Bridges in Mathematics (Grades 3–6) Companion Workbook.

Each diagram is drawn in an 86 mm × 25 mm canvas box on Practice A and illustrates:
  1. The authentic Bridges in Mathematics visual model (Open Number Line Jumps, Give & Take
     Compensation, Constant Difference, Loops & Groups, Doubling Arrays, PRIME-01 Ratio Table Lid,
     4-Part Open Array, Partial Quotients, FRAC-01 84 mm Fraction Towers, $1.00 Money & 60-Min
     Clock Fraction Models, 3D Layer Prisms, Coordinate Grids, and PRIME-01 Tape Diagrams).
  2. How the physical StackCalc blocks (PLACE-01, PRIME-01, FRAC-01) and SC-6 verify the concept.
"""

from __future__ import annotations

import math
from typing import Any, Dict, List

INK = "#0F172A"
SLATE = "#334155"
MUTED = "#475569"
BORDER = "#94A3B8"
LIGHT_BORDER = "#CBD5E1"
SUBTLE_HDR = "#F8FAFC"
WHITE = "#FFFFFF"
TEAL = "#1E293B"
BLUE_FILL = "#E2E8F0"
GREEN_FILL = "#F1F5F9"
GOLD_FILL = "#CBD5E1"
RED_FILL = "#F8FAFC"
PURPLE_FILL = "#E2E8F0"
GRAY_FILL = "#E2E8F0"


def _draw_number_line_arc(p: Any, x1: float, x2: float, y_line: float, height: float, label: str) -> None:
    """Draws a Bridges-style open number line jump arc from x1 to x2 with label above."""
    mid = (x1 + x2) / 2.0
    top_y = y_line - height
    p.line(x1, y_line, x1 + (x2 - x1) * 0.25, top_y, color=TEAL, width=0.28)
    p.line(x1 + (x2 - x1) * 0.25, top_y, x1 + (x2 - x1) * 0.75, top_y, color=TEAL, width=0.28)
    p.line(x1 + (x2 - x1) * 0.75, top_y, x2, y_line, color=TEAL, width=0.28)
    p.circle(x2, y_line, 0.55, fill=TEAL, stroke=INK, line_w=0.18)
    p.text(mid, top_y - 0.9, label, size=1.48, bold=True, mono=True, color=TEAL, align="center")


def draw_section_concept_diagram(
    p: Any,
    sec_num: str,
    sec: Dict[str, Any],
    ped: Dict[str, Any],
    x: float,
    y: float,
    w: float,
    h: float,
) -> None:
    """Draws a full-width (86 mm × 25 mm) Bridges in Mathematics visual model & block diagram."""
    p.rect(x, y, w, h, fill=WHITE, stroke=LIGHT_BORDER, r=0.9, line_w=0.25)
    mid_x = x + w / 2.0

    # =========================================================================
    # UNIT 1: ADDITION & SUBTRACTION ON THE OPEN NUMBER LINE (1.1 - 1.5)
    # =========================================================================
    if sec_num == "1.1":
        # Left: Make-Ten Ten-Frame (8 + 6 = 10 + 4 = 14) | Right: Doubles & Near-Doubles (7+7=14 -> 7+8=15)
        p.text(x + 21.5, y + 3.0, "Way 1: Make-Ten (8 + 6 = 10 + 4 = 14)", size=1.62, bold=True, color=INK, align="center")
        fx, fy, cs = x + 4.5, y + 5.2, 3.2
        for r in range(2):
            for c in range(5):
                idx = r * 5 + c
                fill_c = BLUE_FILL if idx < 8 else GOLD_FILL
                p.rect(fx + c * cs, fy + r * cs, cs, cs, fill=fill_c, stroke=INK, line_w=0.22)
        fx2 = fx + 5 * cs + 2.8
        for r in range(2):
            for c in range(5):
                idx = r * 5 + c
                fill_c = GOLD_FILL if idx < 4 else WHITE
                p.rect(fx2 + c * cs, fy + r * cs, cs, cs, fill=fill_c, stroke=INK, line_w=0.2)
        p.text(x + 21.5, y + 15.2, "Slide 2 onto 8 -> Full 10-Frame + 4 = 14", size=1.48, bold=True, color=TEAL, align="center")
        p.text(x + 21.5, y + h - 1.6, "Place Value Tray: [8] + [2] = [10] + [4] = 14", size=1.45, mono=True, color=SLATE, align="center")

        p.line(mid_x, y + 1.5, mid_x, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)

        rx = mid_x + 21.5
        p.text(rx, y + 3.0, "Way 2: Doubles & Near-Doubles", size=1.65, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 3.0, y + 4.8, 37.0, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.4, "Anchor Double:  7 + 7 = 14", size=1.68, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 12.2, "Doubles + 1:   7 + 8 = 14 + 1 = 15", size=1.62, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 16.0, "Doubles - 1:   7 + 6 = 14 - 1 = 13", size=1.62, bold=True, mono=True, color=SLATE, align="center")
        p.text(rx, y + 19.8, "Even + Even = Even  |  Odd + Odd = Even", size=1.42, bold=True, color=INK, align="center")

    elif sec_num == "1.2":
        # Open Number Line Jump Strategy for 48 + 35 = 83
        p.text(mid_x, y + 3.0, "Bridges Open Number Line: Keep 48 Whole, Jump by Tens (+30) & Bridge 80 (+2, +3)", size=1.62, bold=True, color=INK, align="center")
        ny = y + 14.8
        x0, x1, x2, x3 = x + 8.0, x + 42.0, x + 58.0, x + 76.0
        p.line(x + 4.0, ny, x + w - 4.0, ny, color=INK, width=0.35)
        p.circle(x0, ny, 0.7, fill=INK, stroke=INK)
        _draw_number_line_arc(p, x0, x1, ny, 6.2, "+30 (3 Tens)")
        _draw_number_line_arc(p, x1, x2, ny, 4.5, "+2")
        _draw_number_line_arc(p, x2, x3, ny, 4.5, "+3")
        for px, lbl in [(x0, "48"), (x1, "78"), (x2, "80"), (x3, "83")]:
            p.text(px, ny + 3.4, lbl, size=1.65, bold=True, mono=True, color=INK, align="center")
        p.text(mid_x, y + h - 1.6, "Place-Value Split Check: (40 + 30) + (8 + 5) = 70 + 13 = 83   |   SC-6: 48 [ENTER] 30 [+] 5 [+]", size=1.48, bold=True, mono=True, color=TEAL, align="center")

    elif sec_num == "1.3":
        # Give & Take (Compensation): 68 + 47 = (68 + 2) + (47 - 2) = 70 + 45 = 115
        p.text(x + 22.0, y + 3.0, "Way 1: Give & Take (Compensation)", size=1.65, bold=True, color=INK, align="center")
        p.rect(x + 2.5, y + 4.8, 39.0, 17.8, fill=GREEN_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(x + 22.0, y + 8.2, "68   +   47", size=1.95, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 11.8, "(+2) <---- (-2)   [Give 2 to 68]", size=1.52, bold=True, mono=True, color=TEAL, align="center")
        p.text(x + 22.0, y + 15.6, "=  70  +  45  =  115", size=1.85, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 19.8, "Total blocks on the tray never change!", size=1.42, bold=True, color=SLATE, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Way 2: Over-Jump (+50) & Adjust (-3)", size=1.62, bold=True, color=TEAL, align="center")
        ny = y + 14.5
        jx0, jx1, jx2 = mid_x + 5.5, mid_x + 38.5, mid_x + 31.0
        p.line(mid_x + 3.0, ny, x + w - 3.0, ny, color=INK, width=0.32)
        _draw_number_line_arc(p, jx0, jx1, ny, 5.8, "+50")
        p.text(jx0, ny + 3.2, "68", size=1.6, bold=True, mono=True, color=INK, align="center")
        p.text(jx1, ny + 3.2, "118", size=1.6, bold=True, mono=True, color=SLATE, align="center")
        p.text(jx2, ny + 3.2, "115 (-3)", size=1.55, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + h - 1.6, "68 + 50 - 3 = 115", size=1.55, bold=True, mono=True, color=INK, align="center")

    elif sec_num == "1.4":
        # Subtraction as Distance (Adding Up) for 83 - 48 = 35
        p.text(mid_x, y + 3.0, "Bridges Subtraction as Distance (Adding Up): 83 - 48 = How Far from 48 to 83?", size=1.62, bold=True, color=INK, align="center")
        ny = y + 14.5
        x0, x1, x2, x3 = x + 8.0, x + 24.0, x + 60.0, x + 76.0
        p.line(x + 4.0, ny, x + w - 4.0, ny, color=INK, width=0.35)
        p.circle(x0, ny, 0.7, fill=INK, stroke=INK)
        _draw_number_line_arc(p, x0, x1, ny, 4.5, "+2")
        _draw_number_line_arc(p, x1, x2, ny, 6.2, "+30")
        _draw_number_line_arc(p, x2, x3, ny, 4.5, "+3")
        for px, lbl in [(x0, "48"), (x1, "50"), (x2, "80"), (x3, "83")]:
            p.text(px, ny + 3.4, lbl, size=1.65, bold=True, mono=True, color=INK, align="center")
        p.text(mid_x, y + h - 1.6, "Sum the Hops: 2 + 30 + 3 = 35   |   Inverse Check: 48 + 35 = 83!", size=1.55, bold=True, mono=True, color=TEAL, align="center")

    elif sec_num == "1.5":
        # Constant Difference: Shift BOTH numbers by the same amount! (300 - 164 = 299 - 163 = 136)
        p.text(x + 22.0, y + 3.0, "Way 1: Constant Difference (+k to Both)", size=1.62, bold=True, color=INK, align="center")
        p.rect(x + 2.5, y + 4.8, 39.0, 17.8, fill=BLUE_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(x + 22.0, y + 8.2, "73  -  39", size=1.9, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 11.8, "(+1)    (+1)   [Shift Both +1]", size=1.52, bold=True, mono=True, color=TEAL, align="center")
        p.text(x + 22.0, y + 15.6, "= 74  -  40  =  34", size=1.85, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 19.8, "Distance on the number line stays 34!", size=1.42, bold=True, color=SLATE, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Way 2: Zero-Borrow Shortcut (-1 to Both)", size=1.6, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 2.5, y + 4.8, 39.0, 17.8, fill=GOLD_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.4, "300 - 164   ->   299 - 163", size=1.72, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 12.4, "Hundreds: 2-1=1 | Tens: 9-6=3 | Ones: 9-3=6", size=1.4, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 16.4, "= 136  (Zero Borrowing Across 0s!)", size=1.62, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 20.0, "Check: 136 + 164 = 300", size=1.48, bold=True, mono=True, color=SLATE, align="center")

    # =========================================================================
    # UNIT 2: EQUAL GROUPS, LOOPS & ARRAYS (2.1 - 2.5)
    # =========================================================================
    elif sec_num == "2.1":
        # Left: 4 Loops of 6 = 24 | Right: 4 Equal Jumps of 6 on Number Line
        p.text(x + 21.0, y + 3.0, "Way 1: Loops & Groups (4 Groups of 6)", size=1.62, bold=True, color=INK, align="center")
        for g_i in range(4):
            cx = x + 6.5 + g_i * 9.5
            cy = y + 11.2
            p.circle(cx, cy, 4.0, fill=BLUE_FILL, stroke=INK, line_w=0.24)
            p.text(cx, cy + 0.8, "6", size=2.1, bold=True, mono=True, color=INK, align="center")
        p.text(x + 21.0, y + h - 1.6, "6 + 6 + 6 + 6 = 4 × 6 = 24", size=1.58, bold=True, mono=True, color=TEAL, align="center")

        p.line(mid_x - 0.5, y + 1.5, mid_x - 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 21.5
        p.text(rx, y + 3.0, "Way 2: Equal Number-Line Jumps", size=1.62, bold=True, color=TEAL, align="center")
        ny = y + 14.8
        p.line(mid_x + 2.5, ny, x + w - 2.5, ny, color=INK, width=0.32)
        for j_i in range(5):
            jx = mid_x + 4.5 + j_i * 8.5
            p.circle(jx, ny, 0.55, fill=INK, stroke=INK)
            p.text(jx, ny + 3.2, str(j_i * 6), size=1.52, bold=True, mono=True, color=INK, align="center")
            if j_i < 4:
                _draw_number_line_arc(p, jx, jx + 8.5, ny, 4.5, "+6")
        p.text(rx, y + h - 1.6, "Factor Lid: [2][3] in A1..A4 = 24", size=1.52, bold=True, mono=True, color=INK, align="center")

    elif sec_num == "2.2":
        # Doubling Tile Arrays: 2×7=14 -> 4×7=28 -> 8×7=56
        p.text(x + 21.5, y + 3.0, "Way 1: 4 × 7 Tile Array (2 Rows + 2 Rows)", size=1.6, bold=True, color=INK, align="center")
        gx, gy, ts, gap = x + 6.5, y + 5.2, 3.4, 0.35
        for r in range(4):
            for c in range(7):
                fill_c = BLUE_FILL if r < 2 else GOLD_FILL
                p.rect(gx + c * (ts + gap), gy + r * (ts + gap), ts, ts, fill=fill_c, stroke=INK, r=0.25, line_w=0.18)
        p.text(x + 21.5, y + h - 1.5, "(2 × 7) + (2 × 7) = 14 + 14 = 28", size=1.55, bold=True, mono=True, color=TEAL, align="center")

        p.line(mid_x, y + 1.5, mid_x, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 21.5
        p.text(rx, y + 3.0, "Way 2: Doubling Chain (2s -> 4s -> 8s)", size=1.62, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 3.0, y + 4.8, 37.0, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.2, "1 × 7 = 7", size=1.6, bold=True, mono=True, color=SLATE, align="center")
        p.text(rx, y + 11.6, "2 × 7 = 14   (Double)", size=1.62, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 15.2, "4 × 7 = 28   (Double-Double)", size=1.62, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 18.8, "8 × 7 = 56   (Double-Double-Double!)", size=1.62, bold=True, mono=True, color=INK, align="center")

    elif sec_num == "2.3":
        # Bridges Ratio Table & Helper Facts (×5 = Half of ×10; ×9 = ×10 - ×1)
        p.text(x + 22.0, y + 3.0, "5-Column Ratio Table Lid (×6)", size=1.65, bold=True, color=INK, align="center")
        tx, ty, cw, rh = x + 3.0, y + 5.2, 7.6, 5.2
        cols = [("Boxes", "1", "2", "5", "10"), ("Items", "6", "12", "30", "60")]
        for r_i, row_vals in enumerate(cols):
            for c_i, val in enumerate(row_vals):
                w_c = 9.5 if c_i == 0 else cw
                x_c = tx if c_i == 0 else tx + 9.5 + (c_i - 1) * cw
                p.rect(x_c, ty + r_i * rh, w_c, rh, fill=BLUE_FILL if c_i == 0 else WHITE, stroke=INK, line_w=0.22)
                p.text(x_c + w_c / 2.0, ty + r_i * rh + 3.4, val, size=1.55, bold=True, mono=(c_i > 0), color=INK, align="center")
        p.text(x + 22.0, y + h - 1.6, "7 Boxes = 2 Boxes (12) + 5 Boxes (30) = 42", size=1.48, bold=True, mono=True, color=TEAL, align="center")

        p.line(mid_x + 1.0, y + 1.5, mid_x + 1.0, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Helper Fact Shortcuts (5s & 9s)", size=1.65, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 3.0, y + 4.8, 38.0, 17.8, fill=GREEN_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.4, "Five is Half of Ten:", size=1.58, bold=True, color=INK, align="center")
        p.text(rx, y + 11.8, "5 × 14 = (10 × 14) ÷ 2 = 140 ÷ 2 = 70", size=1.52, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 15.8, "Nine is Ten Minus One:", size=1.58, bold=True, color=INK, align="center")
        p.text(rx, y + 19.2, "9 × 7 = (10 × 7) - 7 = 70 - 7 = 63", size=1.55, bold=True, mono=True, color=INK, align="center")

    elif sec_num == "2.4":
        # Missing-Factor Array (36 ÷ 4 = 9) + Fact Family Triangle
        p.text(x + 22.0, y + 3.0, "Missing-Factor Array: 36 ÷ 4 = ?", size=1.65, bold=True, color=INK, align="center")
        ax, ay, aw, ah = x + 8.5, y + 6.5, 26.0, 11.5
        p.rect(ax, ay, aw, ah, fill=BLUE_FILL, stroke=INK, r=0.5, line_w=0.28)
        p.text(ax - 2.0, ay + ah / 2.0 + 0.6, "4", size=1.9, bold=True, mono=True, color=INK, align="right")
        p.text(ax + aw / 2.0, ay - 1.0, "? = 9", size=1.8, bold=True, mono=True, color=TEAL, align="center")
        p.text(ax + aw / 2.0, ay + ah / 2.0 + 0.8, "Area = 36", size=1.85, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + h - 1.5, "4 × ? = 36   <->   36 ÷ 4 = 9", size=1.58, bold=True, mono=True, color=TEAL, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Sharing vs. Grouping & Fact Family", size=1.62, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 3.0, y + 4.8, 38.0, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.4, "Sharing: 36 dealt into 4 groups -> 9 each", size=1.48, bold=True, color=INK, align="center")
        p.text(rx, y + 12.0, "Grouping: 36 packed by 4s -> 9 groups", size=1.48, bold=True, color=TEAL, align="center")
        p.text(rx, y + 16.0, "4 × 9 = 36   |   9 × 4 = 36", size=1.58, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 19.6, "36 ÷ 4 = 9   |   36 ÷ 9 = 4", size=1.58, bold=True, mono=True, color=SLATE, align="center")

    elif sec_num == "2.5":
        # Splitting Open Array: 6 × 14 = (6 × 10) + (6 × 4) = 60 + 24 = 84
        p.text(mid_x, y + 3.0, "Bridges Split Open Array (Distributive Property): 6 × 14 = 6 × (10 + 4)", size=1.65, bold=True, color=INK, align="center")
        ax, ay, w1, w2, ah = x + 12.0, y + 7.2, 38.0, 20.0, 11.5
        p.rect(ax, ay, w1, ah, fill=BLUE_FILL, stroke=INK, line_w=0.28)
        p.rect(ax + w1, ay, w2, ah, fill=GOLD_FILL, stroke=INK, line_w=0.28)
        p.text(ax - 2.2, ay + ah / 2.0 + 0.8, "6", size=2.0, bold=True, mono=True, color=INK, align="right")
        p.text(ax + w1 / 2.0, ay - 1.0, "10", size=1.75, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 + w2 / 2.0, ay - 1.0, "+ 4", size=1.75, bold=True, mono=True, color=TEAL, align="center")
        p.text(ax + w1 / 2.0, ay + ah / 2.0 + 0.8, "6 × 10 = 60", size=1.85, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 + w2 / 2.0, ay + ah / 2.0 + 0.8, "6×4 = 24", size=1.75, bold=True, mono=True, color=TEAL, align="center")
        p.text(mid_x, y + h - 1.5, "Total Area = 60 + 24 = 84   |   Also works for 7 × 8 = (5 × 8) + (2 × 8) = 40 + 16 = 56!", size=1.52, bold=True, mono=True, color=TEAL, align="center")

    # =========================================================================
    # UNIT 3: UNIT FRACTIONS, ELAPSED TIME & AREA (3.1 - 3.4)
    # =========================================================================
    elif sec_num == "3.1":
        # 84 mm Fraction Bars: 1 Whole, 1/3 vs 1/6, and 3/4 vs 3/8
        p.text(mid_x, y + 3.0, "84 mm Fraction Bars (1 Whole = 84 mm): Fewer Cuts = LARGER Unit Pieces!", size=1.62, bold=True, color=INK, align="center")
        bx, bw, bh = x + 6.0, 52.0, 4.0
        for r_i, (denom, shaded, lbl) in enumerate([(3, 1, "1/3 (28 mm)"), (6, 1, "1/6 (14 mm)"), (4, 3, "3/4 (63 mm)"), (8, 3, "3/8 (31.5 mm)")]):
            ry = y + 4.8 + r_i * 4.6
            cw = bw / denom
            for c_i in range(denom):
                p.rect(bx + c_i * cw, ry, cw, bh, fill=BLUE_FILL if c_i < shaded else WHITE, stroke=INK, line_w=0.2)
            p.text(bx + bw + 2.5, ry + 2.9, lbl, size=1.55, bold=True, mono=True, color=TEAL if r_i in (0, 2) else SLATE)

    elif sec_num == "3.2":
        # Equivalent Fractions on Comparator Lid & Number Line (1/2 = 2/4 = 3/6 = 4/8)
        p.text(x + 22.0, y + 3.0, "Fraction Comparator Lid: 2/3 = 4/6", size=1.62, bold=True, color=INK, align="center")
        bx, bw = x + 4.0, 36.0
        for c_i in range(3):
            p.rect(bx + c_i * (bw / 3.0), y + 6.0, bw / 3.0, 5.0, fill=BLUE_FILL if c_i < 2 else WHITE, stroke=INK, line_w=0.24)
        for c_i in range(6):
            p.rect(bx + c_i * (bw / 6.0), y + 11.8, bw / 6.0, 5.0, fill=GOLD_FILL if c_i < 4 else WHITE, stroke=INK, line_w=0.24)
        p.text(x + 22.0, y + h - 1.6, "Two 1/3 blocks = Four 1/6 blocks (56 mm)", size=1.48, bold=True, color=TEAL, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Double Number Line: 3/4 = 6/8", size=1.62, bold=True, color=TEAL, align="center")
        ny = y + 12.8
        lx1, lx2 = mid_x + 4.5, x + w - 4.5
        p.line(lx1, ny, lx2, ny, color=INK, width=0.32)
        for i in range(9):
            tx = lx1 + i * ((lx2 - lx1) / 8.0)
            p.line(tx, ny - (1.6 if i % 2 == 0 else 0.9), tx, ny + (1.6 if i % 2 == 0 else 0.9), color=INK, width=0.24)
            if i % 2 == 0:
                p.text(tx, ny - 2.4, f"{i//2}/4", size=1.42, bold=True, mono=True, color=INK, align="center")
            p.text(tx, ny + 3.8, f"{i}/8", size=1.35, mono=True, color=TEAL if i == 6 else SLATE, align="center")
        p.text(rx, y + h - 1.6, "3/4 and 6/8 share the exact same point!", size=1.48, bold=True, color=INK, align="center")

    elif sec_num == "3.3":
        # Open Timeline Jumps across Landmark Hours: 1:40 PM -> 2:00 PM (+20m) -> 3:00 PM (+1h) -> 3:15 PM (+15m)
        p.text(mid_x, y + 3.0, "Bridges Open Timeline: Jump to the Next Whole Hour (Base-60 Clock: 1 Hr = 60 Min!)", size=1.62, bold=True, color=INK, align="center")
        ny = y + 14.5
        x0, x1, x2, x3 = x + 9.0, x + 29.0, x + 59.0, x + 76.0
        p.line(x + 4.0, ny, x + w - 4.0, ny, color=INK, width=0.35)
        _draw_number_line_arc(p, x0, x1, ny, 4.8, "+20 min")
        _draw_number_line_arc(p, x1, x2, ny, 6.2, "+1 hr (60 min)")
        _draw_number_line_arc(p, x2, x3, ny, 4.8, "+15 min")
        for px, lbl in [(x0, "1:40"), (x1, "2:00"), (x2, "3:00"), (x3, "3:15")]:
            p.text(px, ny + 3.4, lbl, size=1.62, bold=True, mono=True, color=INK, align="center")
        p.text(mid_x, y + h - 1.6, "Total Elapsed Time = 20 min + 1 hr + 15 min = 1 hr 35 min (95 min)", size=1.55, bold=True, mono=True, color=TEAL, align="center")

    elif sec_num == "3.4":
        # Left: Perimeter vs Area of 8×5 Rectangle | Right: L-Shape Rectilinear Split
        p.text(x + 21.5, y + 3.0, "Perimeter (Fence) vs. Area (Tiles)", size=1.62, bold=True, color=INK, align="center")
        rx0, ry0, rw0, rh0 = x + 9.5, y + 6.2, 24.0, 11.0
        p.rect(rx0, ry0, rw0, rh0, fill=BLUE_FILL, stroke=INK, line_w=0.32)
        p.text(rx0 + rw0 / 2.0, ry0 - 0.9, "8 m", size=1.6, bold=True, mono=True, color=INK, align="center")
        p.text(rx0 - 1.5, ry0 + rh0 / 2.0 + 0.6, "5 m", size=1.6, bold=True, mono=True, color=INK, align="right")
        p.text(rx0 + rw0 / 2.0, ry0 + rh0 / 2.0 + 0.8, "Area = 40 m²", size=1.7, bold=True, mono=True, color=TEAL, align="center")
        p.text(x + 21.5, y + h - 1.5, "P = 8+5+8+5 = 26 m  |  A = 8×5 = 40 m²", size=1.48, bold=True, mono=True, color=INK, align="center")

        p.line(mid_x, y + 1.5, mid_x, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 21.5
        p.text(rx, y + 3.0, "L-Shape Split: Add 2 Sub-Rectangles", size=1.62, bold=True, color=TEAL, align="center")
        lx, ly = mid_x + 9.0, y + 5.8
        p.rect(lx, ly, 15.0, 11.5, fill=GREEN_FILL, stroke=INK, line_w=0.26)
        p.rect(lx + 15.0, ly + 5.0, 11.0, 6.5, fill=GOLD_FILL, stroke=INK, line_w=0.26)
        p.text(lx + 7.5, ly + 6.5, "A₁ = 60", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.text(lx + 20.5, ly + 9.0, "A₂=20", size=1.48, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + h - 1.5, "Total Area = A₁ + A₂ = 60 + 20 = 80 sq ft", size=1.48, bold=True, mono=True, color=INK, align="center")

    # =========================================================================
    # UNIT 4: FACTORS, RATIO TABLES & PARTIAL PRODUCTS (4.1 - 4.5)
    # =========================================================================
    elif sec_num == "4.1":
        # Factor-Pair Rectangles of 12 (1×12, 2×6, 3×4) + PRIME-01 Tower [2][2][3]
        p.text(x + 23.0, y + 3.0, "Tile Factor Rectangles of 12 (Composite)", size=1.62, bold=True, color=INK, align="center")
        p.rect(x + 4.0, y + 5.4, 24.0, 2.2, fill=BLUE_FILL, stroke=INK, line_w=0.22)
        p.text(x + 35.0, y + 7.1, "1 × 12", size=1.5, bold=True, mono=True, color=INK)
        p.rect(x + 4.0, y + 9.0, 14.0, 4.0, fill=GREEN_FILL, stroke=INK, line_w=0.22)
        p.text(x + 24.0, y + 11.6, "2 × 6", size=1.5, bold=True, mono=True, color=INK)
        p.rect(x + 4.0, y + 14.2, 10.0, 5.4, fill=GOLD_FILL, stroke=INK, line_w=0.22)
        p.text(x + 20.0, y + 17.5, "3 × 4", size=1.5, bold=True, mono=True, color=TEAL)
        p.text(x + 23.0, y + h - 1.5, "Factors of 12: 1, 2, 3, 4, 6, 12", size=1.5, bold=True, mono=True, color=INK, align="center")

        p.line(mid_x + 2.0, y + 1.5, mid_x + 2.0, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.5
        p.text(rx, y + 3.0, "Prime Factor Tower: 12 = [2][2][3]", size=1.6, bold=True, color=TEAL, align="center")
        bx = rx - 6.0
        for idx, (lbl, col) in enumerate([("[2]", BLUE_FILL), ("[2]", BLUE_FILL), ("[3]", GOLD_FILL)]):
            by = y + 14.8 - idx * 4.4
            p.rect(bx, by, 12.0, 4.0, fill=col, stroke=INK, r=0.4, line_w=0.24)
            p.text(bx + 6.0, by + 2.7, lbl, size=1.65, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + h - 1.5, "Prime = 1 Rectangle Only (e.g., 1×13)", size=1.48, bold=True, color=SLATE, align="center")

    elif sec_num == "4.2":
        # Multiplicative Comparison Tape Model: Row A (4 sockets of 6 = 24) vs Row B (1 socket of 6)
        p.text(mid_x, y + 3.0, "Tape Diagram Lid: 'Maya Has 4 Times as Many as Leo' (4 Sockets vs. 1 Socket)", size=1.62, bold=True, color=INK, align="center")
        tx, ty, bw, bh = x + 18.0, y + 5.8, 10.5, 5.2
        p.text(tx - 2.0, ty + 3.4, "Row A (Maya):", size=1.52, bold=True, color=INK, align="right")
        for i in range(4):
            p.rect(tx + i * (bw + 0.8), ty, bw, bh, fill=BLUE_FILL, stroke=INK, r=0.4, line_w=0.25)
            p.text(tx + i * (bw + 0.8) + bw / 2.0, ty + 3.4, "[2][3]=6", size=1.45, bold=True, mono=True, color=INK, align="center")
        p.text(tx + 4 * (bw + 0.8) + 2.0, ty + 3.4, "= 24 (4 × 6)", size=1.6, bold=True, mono=True, color=TEAL)

        ty2 = ty + 6.8
        p.text(tx - 2.0, ty2 + 3.4, "Row B (Leo):", size=1.52, bold=True, color=SLATE, align="right")
        p.rect(tx, ty2, bw, bh, fill=GOLD_FILL, stroke=INK, r=0.4, line_w=0.25)
        p.text(tx + bw / 2.0, ty2 + 3.4, "[2][3]=6", size=1.45, bold=True, mono=True, color=INK, align="center")
        p.text(tx + bw + 3.0, ty2 + 3.4, "= 6 (Base Unit)   |   Total = 5 Boxes = 30", size=1.52, bold=True, mono=True, color=INK)
        p.text(mid_x, y + h - 1.5, "'4 times as many' = 4 × 6 = 24 (Multiplicative)   vs.   '4 more than' = 6 + 4 = 10 (Additive)", size=1.48, bold=True, color=TEAL, align="center")

    elif sec_num == "4.3":
        # Doubling & Halving (16 × 25 = 8 × 50 = 4 × 100 = 400) + Over Strategy (99 × 8 = 800 - 8)
        p.text(x + 22.0, y + 3.0, "Way 1: Doubling & Halving (16 × 25)", size=1.62, bold=True, color=INK, align="center")
        p.rect(x + 2.5, y + 4.8, 39.0, 17.8, fill=BLUE_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(x + 22.0, y + 8.4, "16 × 25   (Halve 16, Double 25)", size=1.58, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 12.2, "=  8 × 50   (Halve 8, Double 50)", size=1.62, bold=True, mono=True, color=TEAL, align="center")
        p.text(x + 22.0, y + 16.0, "=  4 × 100  =  400!", size=1.75, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 19.8, "Prime Towers: Move [2][2] from 16 onto 25!", size=1.42, bold=True, color=SLATE, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Way 2: Over Strategy (99 × 8)", size=1.62, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 2.5, y + 4.8, 39.0, 17.8, fill=GOLD_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.4, "99 groups of 8 = 100 groups - 1 group", size=1.48, bold=True, color=INK, align="center")
        p.text(rx, y + 12.4, "99 × 8 = (100 × 8) - (1 × 8)", size=1.62, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 16.4, "= 800 - 8 = 792", size=1.8, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 20.0, "Also: 19 × n = (20 × n) - (1 × n)", size=1.45, bold=True, mono=True, color=SLATE, align="center")

    elif sec_num == "4.4":
        # 4-Part Open Array for 26 × 14 = (20+6) × (10+4) = 200 + 80 + 60 + 24 = 364
        p.text(x + 25.0, y + 3.0, "Bridges 4-Part Open Array: 26 × 14", size=1.62, bold=True, color=INK, align="center")
        ax, ay, w1, w2, h1, h2 = x + 8.0, y + 6.8, 22.0, 13.0, 7.5, 5.5
        p.rect(ax, ay, w1, h1, fill=BLUE_FILL, stroke=INK, line_w=0.26)
        p.rect(ax + w1, ay, w2, h1, fill=GREEN_FILL, stroke=INK, line_w=0.26)
        p.rect(ax, ay + h1, w1, h2, fill=GREEN_FILL, stroke=INK, line_w=0.26)
        p.rect(ax + w1, ay + h1, w2, h2, fill=GOLD_FILL, stroke=INK, line_w=0.26)
        p.text(ax + w1 / 2.0, ay - 0.8, "20", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 + w2 / 2.0, ay - 0.8, "+ 6", size=1.55, bold=True, mono=True, color=TEAL, align="center")
        p.text(ax - 1.5, ay + h1 / 2.0 + 0.6, "10", size=1.55, bold=True, mono=True, color=INK, align="right")
        p.text(ax - 1.5, ay + h1 + h2 / 2.0 + 0.6, "+4", size=1.55, bold=True, mono=True, color=TEAL, align="right")
        p.text(ax + w1 / 2.0, ay + 4.6, "20×10 = 200", size=1.52, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 + w2 / 2.0, ay + 4.6, "6×10=60", size=1.42, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 / 2.0, ay + h1 + 3.6, "20×4 = 80", size=1.52, bold=True, mono=True, color=TEAL, align="center")
        p.text(ax + w1 + w2 / 2.0, ay + h1 + 3.6, "6×4=24", size=1.42, bold=True, mono=True, color=TEAL, align="center")
        p.text(x + 25.0, y + h - 1.4, "Never forget the 2 cross-boxes (80 & 60)!", size=1.42, bold=True, color=SLATE, align="center")

        p.line(x + 48.0, y + 1.5, x + 48.0, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = x + 67.0
        p.text(rx, y + 3.0, "4 Partial Products Sum", size=1.62, bold=True, color=TEAL, align="center")
        p.rect(x + 50.0, y + 4.8, 33.5, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.0, "20 × 10 =  200", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 11.0, "20 ×  4 =   80", size=1.55, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 14.0, " 6 × 10 =   60", size=1.55, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 17.0, "+ 6 ×  4 =   24", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.line(rx - 12.0, y + 18.0, rx + 12.0, y + 18.0, color=INK, width=0.25)
        p.text(rx, y + 21.0, "Total   =  364", size=1.7, bold=True, mono=True, color=INK, align="center")

    elif sec_num == "4.5":
        # Partial Quotients ("Hangman" Division) + Open Array for 192 ÷ 8 = 20 + 4 = 24
        p.text(x + 21.5, y + 3.0, "Way 1: Partial Quotients (192 ÷ 8)", size=1.62, bold=True, color=INK, align="center")
        lx, ly = x + 7.0, y + 6.5
        p.text(lx, ly + 2.4, "8", size=1.85, bold=True, mono=True, color=INK)
        p.line(lx + 3.0, ly - 0.4, lx + 3.0, ly + 12.5, color=INK, width=0.3)
        p.line(lx + 3.0, ly - 0.4, lx + 17.0, ly - 0.4, color=INK, width=0.3)
        p.line(lx + 17.0, ly - 0.4, lx + 17.0, ly + 12.5, color=INK, width=0.3)
        p.text(lx + 5.0, ly + 2.4, "192", size=1.85, bold=True, mono=True, color=INK)
        p.text(lx + 4.0, ly + 5.6, "-160", size=1.7, mono=True, color=SLATE)
        p.text(lx + 18.5, ly + 5.6, "20 (20×8)", size=1.55, bold=True, mono=True, color=TEAL)
        p.text(lx + 6.2, ly + 8.8, "32", size=1.7, bold=True, mono=True, color=INK)
        p.text(lx + 5.0, ly + 11.6, "-32", size=1.7, mono=True, color=SLATE)
        p.text(lx + 18.5, ly + 11.6, "+4 (4×8)", size=1.55, bold=True, mono=True, color=TEAL)
        p.text(x + 21.5, y + h - 1.5, "Quotient = 20 + 4 = 24 (Rem 0)", size=1.55, bold=True, mono=True, color=INK, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Way 2: Missing-Width Open Array", size=1.62, bold=True, color=TEAL, align="center")
        ax, ay, w1, w2, ah = mid_x + 6.5, y + 7.4, 21.0, 10.5, 10.5
        p.rect(ax, ay, w1, ah, fill=BLUE_FILL, stroke=INK, line_w=0.26)
        p.rect(ax + w1, ay, w2, ah, fill=GOLD_FILL, stroke=INK, line_w=0.26)
        p.text(ax - 1.5, ay + 6.0, "8", size=1.85, bold=True, mono=True, color=INK, align="right")
        p.text(ax + w1 / 2.0, ay - 0.9, "20", size=1.65, bold=True, mono=True, color=TEAL, align="center")
        p.text(ax + w1 + w2 / 2.0, ay - 0.9, "+ 4 = 24", size=1.65, bold=True, mono=True, color=TEAL, align="center")
        p.text(ax + w1 / 2.0, ay + 6.0, "160", size=1.75, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 + w2 / 2.0, ay + 6.0, "32", size=1.75, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + h - 1.5, "Check: (24 × 8) + 0 = 192", size=1.52, bold=True, mono=True, color=INK, align="center")

    # =========================================================================
    # UNIT 5: EQUIVALENT FRACTIONS, DECIMALS & LARGE NUMBERS (5.1 - 5.5)
    # =========================================================================
    elif sec_num == "5.1":
        # Benchmark Comparison (0, 1/2, 1): 5/8 > 1/2 > 5/12, and 7/8 > 5/6 (closer to 1)
        p.text(mid_x, y + 3.0, "Bridges Benchmark Comparison (0, 1/2, 1): Compare to 1/2 or Distance to 1 Whole!", size=1.6, bold=True, color=INK, align="center")
        ny = y + 12.2
        lx1, lx2 = x + 8.0, x + w - 8.0
        xm = (lx1 + lx2) / 2.0
        p.line(lx1, ny, lx2, ny, color=INK, width=0.35)
        for px, lbl in [(lx1, "0"), (xm, "1/2 (4/8 = 6/12)"), (lx2, "1 Whole")]:
            p.line(px, ny - 1.8, px, ny + 1.8, color=INK, width=0.3)
            p.text(px, ny - 2.6, lbl, size=1.5, bold=True, mono=True, color=INK, align="center")
        x_512 = lx1 + (lx2 - lx1) * (5.0 / 12.0)
        x_58 = lx1 + (lx2 - lx1) * (5.0 / 8.0)
        x_78 = lx1 + (lx2 - lx1) * (7.0 / 8.0)
        for px, lbl, col in [(x_512, "5/12 (<1/2)", SLATE), (x_58, "5/8 (>1/2)", TEAL), (x_78, "7/8 (1/8 to 1)", INK)]:
            p.circle(px, ny, 0.85, fill=GOLD_FILL, stroke=INK, line_w=0.22)
            p.text(px, ny + 4.2, lbl, size=1.48, bold=True, mono=True, color=col, align="center")
        p.text(mid_x, y + h - 1.5, "5/8 > 5/12 (since 5/8 > 1/2 > 5/12)   |   7/8 > 5/6 (since 1/8 away from 1 is closer than 1/6!)", size=1.48, bold=True, color=TEAL, align="center")

    elif sec_num == "5.2":
        # Like-Denominator Mixed-Number Regrouping: 3 1/4 - 1 3/4 = 2 5/4 - 1 3/4 = 1 2/4 = 1 1/2
        p.text(x + 22.0, y + 3.0, "Way 1: Regroup 1 Whole into b/b", size=1.62, bold=True, color=INK, align="center")
        p.rect(x + 2.5, y + 4.8, 39.0, 17.8, fill=BLUE_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(x + 22.0, y + 8.4, "3 1/4  -  1 3/4   (Since 1/4 < 3/4:)", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 12.2, "Trade 1 Whole -> 4/4:  3 1/4 = 2 5/4", size=1.52, bold=True, mono=True, color=TEAL, align="center")
        p.text(x + 22.0, y + 16.2, "2 5/4 - 1 3/4 = 1 2/4 = 1 1/2", size=1.68, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 19.8, "Never subtract denominators (4 stays 4)!", size=1.42, bold=True, color=SLATE, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Way 2: Adding Up on Number Line", size=1.62, bold=True, color=TEAL, align="center")
        ny = y + 14.5
        x0, x1, x2, x3 = mid_x + 4.5, mid_x + 15.0, mid_x + 30.0, x + w - 4.5
        p.line(mid_x + 2.5, ny, x + w - 2.5, ny, color=INK, width=0.32)
        _draw_number_line_arc(p, x0, x1, ny, 4.5, "+1/4")
        _draw_number_line_arc(p, x1, x2, ny, 5.5, "+1")
        _draw_number_line_arc(p, x2, x3, ny, 4.5, "+1/4")
        for px, lbl in [(x0, "1 3/4"), (x1, "2"), (x2, "3"), (x3, "3 1/4")]:
            p.text(px, ny + 3.2, lbl, size=1.45, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + h - 1.5, "1/4 + 1 + 1/4 = 1 2/4 = 1 1/2", size=1.52, bold=True, mono=True, color=INK, align="center")

    elif sec_num == "5.3":
        # Multiplying a Fraction by a Whole Number: 4 × 2/3 = 8/3 = 2 2/3 on Number Line
        p.text(mid_x, y + 3.0, "Multiplying Whole × Fraction: 4 × (2/3) = 4 × 2 × (1/3) = 8/3 = 2 2/3", size=1.65, bold=True, color=INK, align="center")
        ny = y + 14.8
        lx1, lx2 = x + 6.0, x + w - 6.0
        p.line(lx1, ny, lx2, ny, color=INK, width=0.35)
        step = (lx2 - lx1) / 9.0
        for i in range(10):
            tx = lx1 + i * step
            is_w = i % 3 == 0
            p.line(tx, ny - (1.6 if is_w else 0.9), tx, ny + (1.6 if is_w else 0.9), color=INK, width=0.25 if is_w else 0.18)
            if is_w:
                p.text(tx, ny + 3.5, str(i // 3), size=1.6, bold=True, mono=True, color=INK, align="center")
        for j in range(4):
            _draw_number_line_arc(p, lx1 + j * 2 * step, lx1 + (j + 1) * 2 * step, ny, 5.2, "+2/3")
        p.text(lx1 + 8 * step, ny + 3.5, "8/3 (2 2/3)", size=1.5, bold=True, mono=True, color=TEAL, align="center")
        p.text(mid_x, y + h - 1.5, "Rule: n × (a/b) = (n × a)/b   |   Multiply ONLY the numerator by n (never the denominator)!", size=1.5, bold=True, color=TEAL, align="center")

    elif sec_num == "5.4":
        # Tenths & Hundredths Grid: 4/10 (40/100) + 25/100 = 65/100 = 0.65 (Dimes & Pennies)
        p.text(x + 21.0, y + 3.0, "10×10 Hundredths Grid (0.40 + 0.25)", size=1.6, bold=True, color=INK, align="center")
        gx, gy, cs = x + 13.0, y + 4.8, 1.5
        for r in range(10):
            for c in range(10):
                idx = c * 10 + r
                fill_c = BLUE_FILL if idx < 40 else (GOLD_FILL if idx < 65 else WHITE)
                p.rect(gx + c * cs, gy + r * cs, cs, cs, fill=fill_c, stroke=INK, line_w=0.12)
        p.text(x + 21.0, y + h - 1.5, "4 cols (40/100) + 25 sq = 65/100 = 0.65", size=1.45, bold=True, mono=True, color=TEAL, align="center")

        p.line(mid_x - 1.0, y + 1.5, mid_x - 1.0, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 21.5
        p.text(rx, y + 3.0, "Dimes (Tenths) & Pennies (Hundredths)", size=1.6, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 2.0, y + 4.8, 39.0, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.2, "1 Dime = 1/10 = 10/100 = $0.10", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 11.8, "1 Penny = 1/100 = $0.01  (9/100 = 0.09!)", size=1.52, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 15.6, "4/10 + 25/100 = 40/100 + 25/100 = 65/100", size=1.48, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 19.4, "Compare: 0.4 = 0.40 > 0.36 (40¢ > 36¢)", size=1.48, bold=True, mono=True, color=SLATE, align="center")

    elif sec_num == "5.5":
        # Multi-Digit Place Value (×10 Shifts) & Constant Difference vs Standard Algorithm
        p.text(x + 22.0, y + 3.0, "×10 Place Value Tray (6 Columns)", size=1.62, bold=True, color=INK, align="center")
        cols = ["100,000s", "10,000s", "1,000s", "100s", "10s", "1s"]
        vals = ["3", "4", "4", "8", "2", "0"]
        tx, ty, cw = x + 2.5, y + 6.0, 6.5
        for i, (cl, vl) in enumerate(zip(cols, vals)):
            p.rect(tx + i * cw, ty, cw, 9.0, fill=GOLD_FILL if i in (1, 2) else WHITE, stroke=INK, line_w=0.22)
            p.text(tx + i * cw + cw / 2.0, ty + 3.0, cl, size=1.05, bold=True, color=SLATE, align="center")
            p.text(tx + i * cw + cw / 2.0, ty + 7.2, vl, size=1.9, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + h - 1.6, "40,000 is 10 × 4,000 (1 step left = ×10)", size=1.48, bold=True, color=TEAL, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Zero-Borrow & Give/Take Shortcuts", size=1.6, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 2.5, y + 4.8, 39.0, 17.8, fill=GREEN_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.4, "Give & Take (+3 / -3):", size=1.52, bold=True, color=INK, align="center")
        p.text(rx, y + 11.8, "2,997 + 1,458 = 3,000 + 1,455 = 4,455", size=1.5, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 15.8, "Constant Difference (-1 to Both):", size=1.52, bold=True, color=INK, align="center")
        p.text(rx, y + 19.2, "5,000 - 2,647 = 4,999 - 2,646 = 2,353", size=1.5, bold=True, mono=True, color=INK, align="center")

    # =========================================================================
    # UNIT 6: ANGLES, CLOCK TURNS, AREA & LINE PLOTS (6.1 - 6.4)
    # =========================================================================
    elif sec_num == "6.1":
        # 360° Circle & Clock Turns (1 hr = 30°, 3 hr = 90°, 4 hr = 120°, 6 hr = 180°)
        p.text(x + 20.0, y + 3.0, "Clock Angle Model (1 Hr = 30°)", size=1.62, bold=True, color=INK, align="center")
        cx, cy, r_c = x + 20.0, y + 12.2, 6.6
        p.circle(cx, cy, r_c, fill=BLUE_FILL, stroke=INK, line_w=0.28)
        for h_i in range(12):
            ang = math.radians(h_i * 30 - 90)
            p.line(cx + (r_c - 1.0) * math.cos(ang), cy + (r_c - 1.0) * math.sin(ang), cx + r_c * math.cos(ang), cy + r_c * math.sin(ang), color=INK, width=0.22)
        # Hands at 12 and 4 (120°)
        p.line(cx, cy, cx, cy - r_c + 1.2, color=INK, width=0.4)
        ang4 = math.radians(4 * 30 - 90)
        p.line(cx, cy, cx + (r_c - 1.2) * math.cos(ang4), cy + (r_c - 1.2) * math.sin(ang4), color=TEAL, width=0.4)
        p.text(cx + 3.2, cy - 0.5, "120°", size=1.5, bold=True, mono=True, color=TEAL)
        p.text(x + 20.0, y + h - 1.5, "4:00 = 4/12 of 360° = 4 × 30° = 120°", size=1.48, bold=True, mono=True, color=INK, align="center")

        p.line(mid_x - 2.0, y + 1.5, mid_x - 2.0, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 20.5
        p.text(rx, y + 3.0, "Fraction Circle Turns & Benchmarks", size=1.62, bold=True, color=TEAL, align="center")
        p.rect(mid_x, y + 4.8, 43.0, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.2, "1/12 turn = 30°   |   1/6 turn = 60°", size=1.52, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 11.8, "1/4 turn = 90° (Right) | 1/3 turn = 120°", size=1.52, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 15.4, "1/2 turn = 180° (Straight) | Full = 360°", size=1.52, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 19.4, "Check Acute (<90°) vs. Obtuse (>90°) FIRST!", size=1.42, bold=True, color=SLATE, align="center")

    elif sec_num == "6.2":
        # Left: Complementary (90° = 38° + 52°) | Right: Supplementary Straight Line (180° = 115° + 65°)
        p.text(x + 21.5, y + 3.0, "Complementary Angles (Sum = 90°)", size=1.62, bold=True, color=INK, align="center")
        vx, vy = x + 10.0, y + 17.5
        p.line(vx, vy, vx, vy - 11.0, color=INK, width=0.35)
        p.line(vx, vy, vx + 14.0, vy, color=INK, width=0.35)
        p.rect(vx, vy - 2.2, 2.2, 2.2, fill=None, stroke=INK, line_w=0.2)
        p.line(vx, vy, vx + 11.0, vy - 8.5, color=TEAL, width=0.35)
        p.text(vx + 7.5, vy - 2.0, "38°", size=1.55, bold=True, mono=True, color=INK)
        p.text(vx + 3.8, vy - 7.0, "x=52°", size=1.55, bold=True, mono=True, color=TEAL)
        p.text(x + 21.5, y + h - 1.5, "x = 90° - 38° = 52°", size=1.58, bold=True, mono=True, color=TEAL, align="center")

        p.line(mid_x, y + 1.5, mid_x, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 21.5
        p.text(rx, y + 3.0, "Supplementary Angles (Sum = 180°)", size=1.62, bold=True, color=TEAL, align="center")
        sx, sy = mid_x + 21.5, y + 17.5
        p.line(sx - 15.0, sy, sx + 15.0, sy, color=INK, width=0.35)
        p.line(sx, sy, sx + 7.0, sy - 10.0, color=TEAL, width=0.35)
        p.circle(sx, sy, 0.65, fill=INK, stroke=INK)
        p.text(sx - 6.5, sy - 3.5, "115°", size=1.6, bold=True, mono=True, color=INK, align="center")
        p.text(sx + 6.5, sy - 2.8, "y=65°", size=1.6, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + h - 1.5, "y = 180° - 115° = 65°", size=1.58, bold=True, mono=True, color=INK, align="center")

    elif sec_num == "6.3":
        # Missing Dimension Formulas from Area (w = A ÷ l) and Perimeter (w = (P ÷ 2) - l)
        p.text(x + 21.5, y + 3.0, "Missing Side from Area: w = A ÷ l", size=1.62, bold=True, color=INK, align="center")
        rx0, ry0, rw0, rh0 = x + 7.5, y + 6.0, 28.0, 11.2
        p.rect(rx0, ry0, rw0, rh0, fill=BLUE_FILL, stroke=INK, line_w=0.3)
        p.text(rx0 + rw0 / 2.0, ry0 - 0.9, "l = 12 ft", size=1.6, bold=True, mono=True, color=INK, align="center")
        p.text(rx0 + rw0 + 1.5, ry0 + rh0 / 2.0 + 0.6, "w = ?", size=1.6, bold=True, mono=True, color=TEAL)
        p.text(rx0 + rw0 / 2.0, ry0 + rh0 / 2.0 + 0.8, "Area = 108 sq ft", size=1.65, bold=True, mono=True, color=INK, align="center")
        p.text(x + 21.5, y + h - 1.5, "w = 108 ÷ 12 = 9 ft  |  P = 2(12+9) = 42 ft", size=1.45, bold=True, mono=True, color=TEAL, align="center")

        p.line(mid_x + 1.0, y + 1.5, mid_x + 1.0, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Missing Side from Perimeter", size=1.62, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 3.0, y + 4.8, 38.0, 17.8, fill=GOLD_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.4, "Since P = 2(l + w), Half-Perimeter = l + w!", size=1.48, bold=True, color=INK, align="center")
        p.text(rx, y + 12.2, "Step 1: Halve P  ->  P ÷ 2 = l + w", size=1.55, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 16.0, "Step 2: Subtract l -> w = (P ÷ 2) - l", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 19.8, "Ex: P=56, l=18 -> w = 28 - 18 = 10", size=1.5, bold=True, mono=True, color=SLATE, align="center")

    elif sec_num == "6.4":
        # Fractional Line Plot (in eighths of an inch) showing Mode, Range = Max - Min, and Total
        p.text(mid_x, y + 3.0, "Fractional Line Plot (1/8-Inch Scale): Rewrite 1/4 = 2/8, 1/2 = 4/8, 3/4 = 6/8 First!", size=1.6, bold=True, color=INK, align="center")
        ny = y + 15.8
        lx1, lx2 = x + 6.0, x + 52.0
        p.line(lx1, ny, lx2, ny, color=INK, width=0.32)
        labels = ["1 4/8", "1 5/8", "1 6/8", "1 7/8", "2", "2 1/8", "2 2/8"]
        counts = [0, 2, 1, 0, 2, 4, 1]
        step = (lx2 - lx1) / 6.0
        for i, (lbl, cnt) in enumerate(zip(labels, counts)):
            tx = lx1 + i * step
            p.line(tx, ny - 1.0, tx, ny + 1.0, color=INK, width=0.22)
            p.text(tx, ny + 3.2, lbl, size=1.28, bold=True, mono=True, color=INK, align="center")
            for c_i in range(cnt):
                p.text(tx, ny - 2.0 - c_i * 2.4, "X", size=1.55, bold=True, mono=True, color=TEAL if cnt == 4 else INK, align="center")
        p.text(x + 29.0, y + h - 1.4, "Mode = 2 1/8 in. (Tallest Stack: 4 Xs)", size=1.48, bold=True, color=TEAL, align="center")

        p.line(x + 55.5, y + 1.5, x + 55.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = x + 70.5
        p.rect(x + 57.5, y + 4.8, 26.0, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.2, "Line Plot Formulas:", size=1.52, bold=True, color=TEAL, align="center")
        p.text(rx, y + 12.0, "Range = Max - Min", size=1.48, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 15.4, "= 2 2/8 - 1 5/8 = 5/8", size=1.42, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 19.2, "Fair Share = Sum ÷ n", size=1.45, bold=True, mono=True, color=SLATE, align="center")

    # =========================================================================
    # UNIT 7: EXPRESSIONS, 3D VOLUME & MULTI-DIGIT OPERATIONS (7.1 - 7.5)
    # =========================================================================
    elif sec_num == "7.1":
        # Grouping Hierarchy Funnel: 3 × [(18 - 6) ÷ 4 + 5] = 24
        p.text(x + 23.0, y + 3.0, "Expression Funnel: Innermost ( ) First!", size=1.62, bold=True, color=INK, align="center")
        fx = x + 23.0
        p.text(fx, y + 6.8, "3 × [(18 - 6) ÷ 4 + 5]", size=1.78, bold=True, mono=True, color=INK, align="center")
        p.text(fx, y + 10.6, "= 3 × [ 12 ÷ 4 + 5 ]   [1. ( )]", size=1.62, bold=True, mono=True, color=TEAL, align="center")
        p.text(fx, y + 14.4, "= 3 × [ 3 + 5 ]        [2. ÷ in [ ]]", size=1.62, bold=True, mono=True, color=INK, align="center")
        p.text(fx, y + 18.2, "= 3 × 8  =  24         [3. Multiply]", size=1.68, bold=True, mono=True, color=TEAL, align="center")
        p.text(fx, y + h - 1.5, "Order: ( ) -> [ ] -> × & ÷ (L->R) -> + & - (L->R)", size=1.38, bold=True, color=SLATE, align="center")

        p.line(mid_x + 2.5, y + 1.5, mid_x + 2.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 23.0
        p.text(rx, y + 3.0, "Structural Scaling (No Calculation!)", size=1.58, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 4.5, y + 4.8, 37.0, 17.8, fill=GREEN_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.6, "Compare:  5 × (18 + 14)  vs.  (18 + 14)", size=1.5, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 12.6, "5 × (18 + 14) is 5 TIMES as large", size=1.55, bold=True, color=TEAL, align="center")
        p.text(rx, y + 16.4, "because it has 5 equal groups of (18+14)!", size=1.42, color=INK, align="center")
        p.text(rx, y + 20.0, "Watch: 24 - 12 ÷ 3 = 24 - 4 = 20 (NOT 4!)", size=1.42, bold=True, mono=True, color=SLATE, align="center")

    elif sec_num == "7.2":
        # 3D Rectangular Prism Layer Packing (V = B × h = (5 × 4) × 3 = 60)
        p.text(x + 22.0, y + 3.0, "Layer Packing: V = Base Area B × h", size=1.62, bold=True, color=INK, align="center")
        bx, by, bw, bh = x + 7.5, y + 7.8, 22.0, 10.5
        dx, dy = 6.0, -3.5
        p.rect(bx, by, bw, bh, fill=BLUE_FILL, stroke=INK, line_w=0.28)
        p.polygon([(bx, by), (bx + dx, by + dy), (bx + bw + dx, by + dy), (bx + bw, by)], fill=GREEN_FILL, stroke=INK, line_w=0.25)
        p.polygon([(bx + bw, by), (bx + bw + dx, by + dy), (bx + bw + dx, by + bh + dy), (bx + bw, by + bh)], fill=GOLD_FILL, stroke=INK, line_w=0.25)
        for c_i in range(1, 5):
            p.line(bx + c_i * (bw / 5.0), by, bx + c_i * (bw / 5.0), by + bh, color=INK, width=0.18)
        for r_i in range(1, 3):
            p.line(bx, by + r_i * (bh / 3.0), bx + bw, by + r_i * (bh / 3.0), color=INK, width=0.18)
        p.text(x + 22.0, y + h - 1.5, "1 Layer B = 5×4 = 20 cubes | × 3 layers = 60", size=1.45, bold=True, mono=True, color=TEAL, align="center")

        p.line(mid_x + 1.5, y + 1.5, mid_x + 1.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.5
        p.rect(mid_x + 3.5, y + 4.5, 38.0, 18.2, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 7.8, "Bridges Volume Formulas & Check:", size=1.55, bold=True, color=TEAL, align="center")
        p.text(rx, y + 11.4, "Way 1 (Layers):  V = B × h", size=1.58, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 14.8, "Way 2 (Edges):   V = l × w × h", size=1.58, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 18.2, "SC-6 Base B:  l [ENTER] w [f][RECT]", size=1.45, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 21.2, "SC-6 Vol V:   h [f][PRISM]  (B × h)", size=1.45, bold=True, mono=True, color=SLATE, align="center")

    elif sec_num == "7.3":
        # Doubling & Halving (24 × 25 = 6 × 100 = 600) + Over Strategy (99 × 45 = 4,500 - 45 = 4,455)
        p.text(x + 22.0, y + 3.0, "Doubling & Halving (Constant Area)", size=1.62, bold=True, color=INK, align="center")
        p.rect(x + 2.5, y + 4.8, 39.0, 17.8, fill=BLUE_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(x + 22.0, y + 8.4, "24 × 25  =  12 × 50  =  6 × 100  =  600", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 12.2, "16 × 35  =   8 × 70  =  560", size=1.6, bold=True, mono=True, color=TEAL, align="center")
        p.text(x + 22.0, y + 16.0, "Half-of-Hundred: 48 × 50 = 4,800 ÷ 2 = 2,400", size=1.45, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 19.8, "Halve ONE factor, Double the OTHER!", size=1.45, bold=True, color=SLATE, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Over Strategy (×99 and ×98)", size=1.62, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 2.5, y + 4.8, 39.0, 17.8, fill=GOLD_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.6, "99 × 45 = (100 × 45) - (1 × 45)", size=1.58, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 12.4, "= 4,500 - 45 = 4,455", size=1.72, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 16.4, "98 × 25 = (100 × 25) - (2 × 25)", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 20.0, "= 2,500 - 50 = 2,450", size=1.6, bold=True, mono=True, color=SLATE, align="center")

    elif sec_num == "7.4":
        # Connecting 4-Quadrant Open Array (38 × 26) to the 2-Row Standard Algorithm
        p.text(x + 22.0, y + 3.0, "4-Part Array for 38 × 26", size=1.62, bold=True, color=INK, align="center")
        ax, ay, w1, w2, h1, h2 = x + 6.0, y + 6.5, 20.0, 13.0, 7.2, 5.5
        p.rect(ax, ay, w1, h1, fill=BLUE_FILL, stroke=INK, line_w=0.25)
        p.rect(ax + w1, ay, w2, h1, fill=BLUE_FILL, stroke=INK, line_w=0.25)
        p.rect(ax, ay + h1, w1, h2, fill=GOLD_FILL, stroke=INK, line_w=0.25)
        p.rect(ax + w1, ay + h1, w2, h2, fill=GOLD_FILL, stroke=INK, line_w=0.25)
        p.text(ax + w1 / 2.0, ay - 0.8, "30", size=1.5, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 + w2 / 2.0, ay - 0.8, "+ 8", size=1.5, bold=True, mono=True, color=INK, align="center")
        p.text(ax - 1.2, ay + 4.2, "20", size=1.5, bold=True, mono=True, color=INK, align="right")
        p.text(ax - 1.2, ay + h1 + 3.6, "+6", size=1.5, bold=True, mono=True, color=TEAL, align="right")
        p.text(ax + w1 / 2.0, ay + 4.4, "600", size=1.6, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 + w2 / 2.0, ay + 4.4, "160", size=1.6, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 / 2.0, ay + h1 + 3.6, "180", size=1.6, bold=True, mono=True, color=TEAL, align="center")
        p.text(ax + w1 + w2 / 2.0, ay + h1 + 3.6, "48", size=1.6, bold=True, mono=True, color=TEAL, align="center")
        p.text(x + 22.0, y + h - 1.5, "Top Row = 760  |  Bottom Row = 228", size=1.45, bold=True, color=TEAL, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Standard Algorithm (2 Partial Rows)", size=1.6, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 3.0, y + 4.8, 38.0, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.2, "    38 × 26", size=1.7, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 11.8, "Row 1 (6 × 38):    228  (180 + 48)", size=1.52, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 15.2, "Row 2 (20 × 38): + 760  (600 + 160)", size=1.52, bold=True, mono=True, color=INK, align="center")
        p.line(rx - 14.0, y + 16.4, rx + 14.0, y + 16.4, color=INK, width=0.25)
        p.text(rx, y + 19.8, "Product:           988", size=1.75, bold=True, mono=True, color=INK, align="center")

    elif sec_num == "7.5":
        # Ratio Table Partial Quotients for 552 ÷ 24 = 20 + 3 = 23
        p.text(x + 23.0, y + 3.0, "Ratio Table Partial Quotients (552 ÷ 24)", size=1.6, bold=True, color=INK, align="center")
        tx, ty, cw, rh = x + 3.0, y + 5.2, 7.6, 5.2
        cols = [("×24", "1", "2", "3", "10", "20"), ("Prod", "24", "48", "72", "240", "480")]
        for r_i, row_vals in enumerate(cols):
            for c_i, val in enumerate(row_vals):
                w_c = 7.5 if c_i == 0 else cw
                x_c = tx if c_i == 0 else tx + 7.5 + (c_i - 1) * cw
                is_hi = c_i in (3, 5)
                p.rect(x_c, ty + r_i * rh, w_c, rh, fill=GOLD_FILL if is_hi else (BLUE_FILL if c_i == 0 else WHITE), stroke=INK, line_w=0.22)
                p.text(x_c + w_c / 2.0, ty + r_i * rh + 3.4, val, size=1.5, bold=True, mono=(c_i > 0), color=INK, align="center")
        p.text(x + 25.0, y + h - 1.5, "480 + 72 = 552  ->  Quotient = 20 + 3 = 23", size=1.5, bold=True, mono=True, color=TEAL, align="center")

        p.line(x + 50.0, y + 1.5, x + 50.0, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = x + 67.5
        p.text(rx, y + 3.0, "Interpreting Remainders", size=1.58, bold=True, color=TEAL, align="center")
        p.rect(x + 51.5, y + 4.8, 32.0, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.4, "1. Fraction: Q + R/d", size=1.48, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 12.0, "2. Round UP: Q + 1 vans", size=1.48, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 15.6, "3. Full Only: Keep Q", size=1.48, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 19.4, "Always Check: R < Divisor!", size=1.42, bold=True, color=SLATE, align="center")
    # =========================================================================
    # UNIT 8: CLOCK & MONEY FRACTIONS, MULTIPLYING & DIVIDING FRACTIONS (8.1 - 8.5)
    # =========================================================================
    elif sec_num == "8.1":
        # Left: $1.00 = 100 Cents Money Model (1/4 + 2/5 = 25¢ + 40¢ = 65/100 = 13/20)
        # Right: 60-Minute Clock Model (1/3 + 1/4 = 20m + 15m = 35/60 = 7/12)
        p.text(x + 21.5, y + 3.0, "Way 1: $1.00 Money Model (100 Cents)", size=1.6, bold=True, color=INK, align="center")
        p.rect(x + 2.5, y + 4.8, 38.0, 17.8, fill=GREEN_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(x + 21.5, y + 8.2, "Use for Denoms: 2, 4, 5, 10, 20, 25, 50, 100", size=1.38, bold=True, color=SLATE, align="center")
        p.text(x + 21.5, y + 11.8, "1/4 + 2/5  =  $0.25 + $0.40  =  $0.65", size=1.55, bold=True, mono=True, color=TEAL, align="center")
        p.text(x + 21.5, y + 15.6, "= 65/100  (÷5/5)  =  13/20", size=1.65, bold=True, mono=True, color=INK, align="center")
        p.text(x + 21.5, y + 19.6, "1/2=50¢ | 1/4=25¢ | 1/5=20¢ | 1/20=5¢", size=1.38, bold=True, mono=True, color=SLATE, align="center")

        p.line(mid_x, y + 1.5, mid_x, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 21.5
        p.text(rx, y + 3.0, "Way 2: 60-Minute Clock Model", size=1.6, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 2.5, y + 4.8, 38.0, 17.8, fill=BLUE_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.2, "Use for Denoms: 2, 3, 4, 5, 6, 10, 12, 15, 20, 30", size=1.35, bold=True, color=SLATE, align="center")
        p.text(rx, y + 11.8, "1/3 + 1/4  =  20 min + 15 min  =  35 min", size=1.52, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 15.6, "= 35/60 hr  (÷5/5)  =  7/12 hr", size=1.65, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 19.6, "1/3=20m | 1/4=15m | 1/6=10m | 1/12=5m", size=1.38, bold=True, mono=True, color=SLATE, align="center")

    elif sec_num == "8.2":
        # Common Denominators & Mixed-Number Regrouping: 4 1/4 - 1 2/3 = 4 3/12 - 1 8/12 = 3 15/12 - 1 8/12 = 2 7/12
        p.text(x + 22.0, y + 3.0, "Way 1: LCD & Regroup 1 Whole (12/12)", size=1.6, bold=True, color=INK, align="center")
        p.rect(x + 2.5, y + 4.8, 39.0, 17.8, fill=BLUE_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(x + 22.0, y + 8.2, "4 1/4 - 1 2/3  ->  4 3/12 - 1 8/12", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 12.0, "Trade 1 Whole for 12/12:  4 3/12 = 3 15/12", size=1.48, bold=True, mono=True, color=TEAL, align="center")
        p.text(x + 22.0, y + 16.0, "3 15/12 - 1 8/12  =  2 7/12", size=1.68, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 19.8, "Fraction Bars: Trade 1 Whole (84 mm) -> twelve 1/12s!", size=1.35, bold=True, color=SLATE, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Way 2: Adding Up on Number Line", size=1.6, bold=True, color=TEAL, align="center")
        ny = y + 14.5
        x0, x1, x2, x3 = mid_x + 4.5, mid_x + 15.0, mid_x + 30.0, x + w - 4.5
        p.line(mid_x + 2.5, ny, x + w - 2.5, ny, color=INK, width=0.32)
        _draw_number_line_arc(p, x0, x1, ny, 4.5, "+1/3")
        _draw_number_line_arc(p, x1, x2, ny, 5.5, "+2")
        _draw_number_line_arc(p, x2, x3, ny, 4.5, "+1/4")
        for px, lbl in [(x0, "1 2/3"), (x1, "2"), (x2, "4"), (x3, "4 1/4")]:
            p.text(px, ny + 3.2, lbl, size=1.45, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + h - 1.5, "1/3 + 2 + 1/4 = 2 + 4/12 + 3/12 = 2 7/12", size=1.48, bold=True, mono=True, color=INK, align="center")

    elif sec_num == "8.3":
        # Paper-Folding Area Array for (2/3) × (3/4) = 6/12 = 1/2
        p.text(x + 22.0, y + 3.0, "Fraction × Fraction Area Grid: 2/3 of 3/4", size=1.6, bold=True, color=INK, align="center")
        gx, gy, gw, gh = x + 9.0, y + 5.2, 24.0, 14.4
        cw, rh = gw / 4.0, gh / 3.0
        for r in range(3):
            for c in range(4):
                in_col = c < 3
                in_row = r < 2
                fill_c = TEAL if (in_col and in_row) else (BLUE_FILL if in_col else (GOLD_FILL if in_row else WHITE))
                p.rect(gx + c * cw, gy + r * rh, cw, rh, fill=fill_c, stroke=INK, line_w=0.22)
                if in_col and in_row:
                    p.text(gx + c * cw + cw / 2.0, gy + r * rh + 3.2, "★", size=1.5, bold=True, color=WHITE, align="center")
        p.text(x + 22.0, y + h - 1.5, "6 Double-Shaded of 12 = 6/12 = 1/2", size=1.5, bold=True, mono=True, color=TEAL, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Cross-Canceling & Scaling Rules", size=1.6, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 2.5, y + 4.8, 39.0, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.4, "(2/3) × (3/4) = (2 × 3)/(3 × 4) = 6/12 = 1/2", size=1.5, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 12.2, "Scaling by < 1 shrinks: 12 × 3/4 = 9 (< 12)", size=1.48, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 15.8, "Scaling by = 1 keeps:   12 × 4/4 = 12", size=1.48, bold=True, mono=True, color=SLATE, align="center")
        p.text(rx, y + 19.4, "Scaling by > 1 grows:   12 × 5/4 = 15 (> 12)", size=1.48, bold=True, mono=True, color=INK, align="center")

    elif sec_num == "8.4":
        # 4-Quadrant Mixed-Number Array: 2 1/2 × 1 1/4 = 2 + 1/2 + 1/2 + 1/8 = 3 1/8
        p.text(x + 24.0, y + 3.0, "4-Part Mixed-Number Array: 2 1/2 × 1 1/4", size=1.58, bold=True, color=INK, align="center")
        ax, ay, w1, w2, h1, h2 = x + 7.5, y + 6.8, 22.0, 12.0, 7.5, 5.5
        p.rect(ax, ay, w1, h1, fill=BLUE_FILL, stroke=INK, line_w=0.25)
        p.rect(ax + w1, ay, w2, h1, fill=GREEN_FILL, stroke=INK, line_w=0.25)
        p.rect(ax, ay + h1, w1, h2, fill=GREEN_FILL, stroke=INK, line_w=0.25)
        p.rect(ax + w1, ay + h1, w2, h2, fill=GOLD_FILL, stroke=INK, line_w=0.25)
        p.text(ax + w1 / 2.0, ay - 0.8, "2", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 + w2 / 2.0, ay - 0.8, "+ 1/2", size=1.5, bold=True, mono=True, color=TEAL, align="center")
        p.text(ax - 1.2, ay + 4.4, "1", size=1.55, bold=True, mono=True, color=INK, align="right")
        p.text(ax - 1.2, ay + h1 + 3.6, "+1/4", size=1.45, bold=True, mono=True, color=TEAL, align="right")
        p.text(ax + w1 / 2.0, ay + 4.4, "2 × 1 = 2", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 + w2 / 2.0, ay + 4.4, "1/2×1=1/2", size=1.4, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 / 2.0, ay + h1 + 3.6, "2×1/4 = 1/2", size=1.5, bold=True, mono=True, color=TEAL, align="center")
        p.text(ax + w1 + w2 / 2.0, ay + h1 + 3.6, "1/8", size=1.5, bold=True, mono=True, color=TEAL, align="center")
        p.text(x + 24.0, y + h - 1.5, "Sum = 2 + 1/2 + 1/2 + 1/8 = 3 1/8!", size=1.48, bold=True, mono=True, color=TEAL, align="center")

        p.line(x + 47.0, y + 1.5, x + 47.0, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = x + 66.5
        p.text(rx, y + 3.0, "Improper Fraction Check", size=1.6, bold=True, color=TEAL, align="center")
        p.rect(x + 49.0, y + 4.8, 34.5, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.4, "2 1/2 = 5/2   and   1 1/4 = 5/4", size=1.5, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 12.4, "(5/2) × (5/4) = 25/8 = 3 1/8", size=1.6, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 16.4, "Watch Out: 2 1/2 × 1 1/4 ≠ 2 1/8", size=1.42, bold=True, color=SLATE, align="center")
        p.text(rx, y + 19.8, "(Don't skip the 2 cross-products!)", size=1.38, bold=True, color=SLATE, align="center")

    elif sec_num == "8.5":
        # Left: Whole ÷ Unit Fraction (3 ÷ 1/4 = 12) | Right: Unit Fraction ÷ Whole (1/4 ÷ 3 = 1/12)
        p.text(x + 21.5, y + 3.0, "Whole ÷ Unit Fraction: 3 ÷ (1/4) = 12", size=1.58, bold=True, color=INK, align="center")
        for w_i in range(3):
            wx = x + 3.5 + w_i * 12.5
            for c_i in range(4):
                p.rect(wx + c_i * 2.8, y + 6.5, 2.8, 6.5, fill=BLUE_FILL, stroke=INK, line_w=0.2)
            p.text(wx + 5.6, y + 15.6, "4 fourths", size=1.35, bold=True, mono=True, color=INK, align="center")
        p.text(x + 21.5, y + h - 1.5, "'How many 1/4s fit in 3 wholes?' -> 3 × 4 = 12", size=1.42, bold=True, color=TEAL, align="center")

        p.line(mid_x, y + 1.5, mid_x, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 21.5
        p.text(rx, y + 3.0, "Unit Fraction ÷ Whole: (1/4) ÷ 3 = 1/12", size=1.58, bold=True, color=TEAL, align="center")
        bx = mid_x + 5.5
        for c_i in range(12):
            fill_c = TEAL if c_i == 0 else (GOLD_FILL if c_i < 3 else WHITE)
            p.rect(bx + c_i * 2.6, y + 6.5, 2.6, 6.5, fill=fill_c, stroke=INK, line_w=0.2)
        p.text(rx, y + 15.6, "1/4 bar split into 3 equal shares -> each is 1/12!", size=1.38, bold=True, color=INK, align="center")
        p.text(rx, y + h - 1.5, "Also: a ÷ b = a/b  (e.g., 3 ÷ 4 = 3/4)", size=1.48, bold=True, mono=True, color=TEAL, align="center")

    # =========================================================================
    # UNIT 9: DECIMAL OPERATIONS, POWERS OF 10 & COORDINATE GRIDS (9.1 - 9.3)
    # =========================================================================
    elif sec_num == "9.1":
        # Decimal Place Value Chart to Thousandths + Powers of 10 Shift
        p.text(x + 22.0, y + 3.0, "Docked Decimal Place Value Tray", size=1.6, bold=True, color=INK, align="center")
        cols = ["Tens", "Ones", ".", "Tenths", "Hund.", "Thous."]
        vals = ["1", "2", ".", "5", "0", "0"]
        tx, ty = x + 3.0, y + 5.8
        widths = [6.8, 6.8, 2.8, 7.2, 7.2, 7.6]
        cur_x = tx
        for cl, vl, cw in zip(cols, vals, widths):
            p.rect(cur_x, ty, cw, 8.8, fill=GOLD_FILL if cl in ("Hund.", "Thous.") else WHITE, stroke=INK, line_w=0.22)
            p.text(cur_x + cw / 2.0, ty + 2.8, cl, size=1.12, bold=True, color=SLATE, align="center")
            p.text(cur_x + cw / 2.0, ty + 7.0, vl, size=1.85, bold=True, mono=True, color=INK, align="center")
            cur_x += cw
        p.text(x + 22.0, y + h - 1.6, "Annex trailing 0s: 12.5 - 4.375 = 12.500 - 4.375", size=1.42, bold=True, mono=True, color=TEAL, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Powers of 10 Shift Rules", size=1.62, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 2.5, y + 4.8, 39.0, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.4, "× 10¹ (10)   -> Decimal 1 place RIGHT", size=1.48, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 12.0, "× 10² (100)  -> Decimal 2 places RIGHT", size=1.48, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 15.6, "÷ 10² (100)  -> Decimal 2 places LEFT", size=1.48, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 19.4, "Ex: 3.45 × 10² = 345  |  34.5 ÷ 10² = 0.345", size=1.42, bold=True, mono=True, color=SLATE, align="center")

    elif sec_num == "9.2":
        # Multiplying & Dividing Decimals via Ratio Tables & Power-of-10 Divisor Shift
        p.text(x + 22.0, y + 3.0, "Decimal Multiplication: Estimate & Count", size=1.58, bold=True, color=INK, align="center")
        p.rect(x + 2.5, y + 4.8, 39.0, 17.8, fill=BLUE_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(x + 22.0, y + 8.4, "3.8 (1 place) × 4.5 (1 place)", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 12.0, "Whole Product: 38 × 45 = 1,710", size=1.55, bold=True, mono=True, color=TEAL, align="center")
        p.text(x + 22.0, y + 15.8, "1 + 1 = 2 decimal places -> 17.10", size=1.58, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + 19.6, "Double/Halve Check: 3.5 × 1.6 = 7 × 0.8 = 5.6!", size=1.38, bold=True, color=SLATE, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Decimal Division: Equal ×10 / ×100 Shift", size=1.58, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 2.5, y + 4.8, 39.0, 17.8, fill=GOLD_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.4, "7.2 ÷ 0.15   (Multiply BOTH by 100!)", size=1.52, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 12.2, "= (7.2 × 100) ÷ (0.15 × 100)", size=1.52, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 16.0, "= 720 ÷ 15 = 48", size=1.72, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 19.8, "Check: 48 × 0.15 = 7.20!", size=1.48, bold=True, mono=True, color=SLATE, align="center")

    elif sec_num == "9.3":
        # Quadrant I Coordinate Grid + Polygon Hierarchy Tree
        p.text(x + 20.0, y + 3.0, "Quadrant I Grid: (x Right, y Up)", size=1.58, bold=True, color=INK, align="center")
        gx, gy, gw, gh = x + 6.5, y + 5.0, 26.0, 13.5
        for c_i in range(7):
            lx = gx + c_i * (gw / 6.0)
            p.line(lx, gy, lx, gy + gh, color=LIGHT_BORDER, width=0.16)
        for r_i in range(5):
            ly = gy + r_i * (gh / 4.0)
            p.line(gx, ly, gx + gw, ly, color=LIGHT_BORDER, width=0.16)
        p.line(gx, gy + gh, gx + gw + 1.0, gy + gh, color=INK, width=0.32)
        p.line(gx, gy - 0.5, gx, gy + gh, color=INK, width=0.32)
        rx1, ry1 = gx + 1 * (gw / 6.0), gy + 3 * (gh / 4.0)
        rx2, ry2 = gx + 5 * (gw / 6.0), gy + 1 * (gh / 4.0)
        p.rect(rx1, ry2, rx2 - rx1, ry1 - ry2, fill=BLUE_FILL, stroke=TEAL, line_w=0.3)
        p.circle(rx1, ry1, 0.65, fill=INK, stroke=INK)
        p.circle(rx2, ry2, 0.65, fill=TEAL, stroke=INK)
        p.text(x + 20.0, y + h - 1.5, "(x, y): Over x FIRST, Up y SECOND!", size=1.45, bold=True, color=TEAL, align="center")

        p.line(mid_x - 2.0, y + 1.5, mid_x - 2.0, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 20.5
        p.text(rx, y + 3.0, "Quadrilateral Hierarchy (Subcategories)", size=1.58, bold=True, color=TEAL, align="center")
        p.rect(mid_x, y + 4.8, 43.0, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.0, "Parallelogram (2 pairs of parallel sides)", size=1.45, bold=True, color=INK, align="center")
        p.text(rx, y + 11.4, "├── Rectangle (4 right angles: 90°)", size=1.45, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 14.8, "├── Rhombus (4 equal side lengths)", size=1.45, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 18.4, "└── Square (4 right angles + 4 equal sides!)", size=1.45, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 21.4, "Every Square IS a Rectangle AND a Rhombus!", size=1.38, bold=True, color=SLATE, align="center")

    # =========================================================================
    # UNIT 10: GRADE 6 BRIDGE — RATIO TABLES, TAPE MODELS, ALGEBRA & DATA (10.1 - 10.4)
    # =========================================================================
    elif sec_num == "10.1":
        # Tape Lid (Part-to-Part 4:3, Total = 35 -> [5] in each of 7 sockets)
        p.text(mid_x, y + 3.0, "Ratio Table & Tape Lid: 4:3 Ratio with 35 Total (7 Sockets × [5] = 35)", size=1.6, bold=True, color=INK, align="center")
        tx, ty, bw, bh = x + 16.0, y + 5.6, 9.5, 5.2
        p.text(tx - 1.8, ty + 3.4, "Row A (4):", size=1.5, bold=True, color=INK, align="right")
        for i in range(4):
            p.rect(tx + i * (bw + 0.6), ty, bw, bh, fill=BLUE_FILL, stroke=INK, r=0.4, line_w=0.24)
            p.text(tx + i * (bw + 0.6) + bw / 2.0, ty + 3.4, "[5]", size=1.6, bold=True, mono=True, color=INK, align="center")
        p.text(tx + 4 * (bw + 0.6) + 1.5, ty + 3.4, "= 20 (Part A)", size=1.55, bold=True, mono=True, color=TEAL)

        ty2 = ty + 6.6
        p.text(tx - 1.8, ty2 + 3.4, "Row B (3):", size=1.5, bold=True, color=SLATE, align="right")
        for i in range(3):
            p.rect(tx + i * (bw + 0.6), ty2, bw, bh, fill=GOLD_FILL, stroke=INK, r=0.4, line_w=0.24)
            p.text(tx + i * (bw + 0.6) + bw / 2.0, ty2 + 3.4, "[5]", size=1.6, bold=True, mono=True, color=INK, align="center")
        p.text(tx + 3 * (bw + 0.6) + 1.5, ty2 + 3.4, "= 15 (Part B)   |   Total = 7 × 5 = 35", size=1.52, bold=True, mono=True, color=INK)
        p.text(mid_x, y + h - 1.5, "Part-to-Part = 4:3 (20:15)   |   Part-to-Whole = 4:7 (20:35)   |   Difference = 1 socket = 5", size=1.45, bold=True, color=TEAL, align="center")

    elif sec_num == "10.2":
        # Double Number Line for Unit Rate + 10% Benchmark Percent Bar (35% of $80 = $28)
        p.text(x + 21.5, y + 3.0, "Unit Rate: Divide Total ÷ Units", size=1.6, bold=True, color=INK, align="center")
        p.rect(x + 2.5, y + 4.8, 38.0, 17.8, fill=BLUE_FILL, stroke=INK, r=0.6, line_w=0.22)
        p.text(x + 21.5, y + 8.4, "180 miles in 3 hours:", size=1.52, bold=True, color=INK, align="center")
        p.text(x + 21.5, y + 12.2, "Unit Rate = 180 ÷ 3 = 60 mph (per 1 hr)", size=1.52, bold=True, mono=True, color=TEAL, align="center")
        p.text(x + 21.5, y + 16.0, "5 hours = 5 × 60 = 300 miles", size=1.55, bold=True, mono=True, color=INK, align="center")
        p.text(x + 21.5, y + 19.8, "Better Buy = LOWER Cost per 1 Item!", size=1.42, bold=True, color=SLATE, align="center")

        p.line(mid_x, y + 1.5, mid_x, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 21.5
        p.text(rx, y + 3.0, "10% Benchmark Bar: 35% of $80", size=1.6, bold=True, color=TEAL, align="center")
        bx = mid_x + 3.5
        cw = 3.6
        for i in range(10):
            fill_c = TEAL if i < 3 else (GOLD_FILL if i == 3 else WHITE)
            p.rect(bx + i * cw, y + 6.5, cw, 5.5, fill=fill_c, stroke=INK, line_w=0.2)
            p.text(bx + i * cw + cw / 2.0, y + 10.0, "$8", size=1.25, bold=True, mono=True, color=WHITE if i < 3 else INK, align="center")
        p.text(rx, y + 15.6, "10% = $80 ÷ 10 = $8   |   5% = $4", size=1.48, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + h - 1.5, "35% = 30% ($24) + 5% ($4) = $28!", size=1.52, bold=True, mono=True, color=TEAL, align="center")

    elif sec_num == "10.3":
        # Left: Algebraic Open Array & Prime GCF Factoring (18x + 30 = 6(3x + 5))
        # Right: Balance-Scale Equation Solving (3x + 8 = 35 -> 3x = 27 -> x = 9)
        p.text(x + 22.0, y + 3.0, "Algebraic Array & Prime GCF", size=1.6, bold=True, color=INK, align="center")
        ax, ay, w1, w2, ah = x + 7.5, y + 7.2, 18.0, 14.0, 9.5
        p.rect(ax, ay, w1, ah, fill=BLUE_FILL, stroke=INK, line_w=0.26)
        p.rect(ax + w1, ay, w2, ah, fill=GOLD_FILL, stroke=INK, line_w=0.26)
        p.text(ax - 1.2, ay + 5.6, "6", size=1.8, bold=True, mono=True, color=TEAL, align="right")
        p.text(ax + w1 / 2.0, ay - 0.8, "3x", size=1.6, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 + w2 / 2.0, ay - 0.8, "+ 5", size=1.6, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 / 2.0, ay + 5.6, "18x", size=1.7, bold=True, mono=True, color=INK, align="center")
        p.text(ax + w1 + w2 / 2.0, ay + 5.6, "+ 30", size=1.7, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + h - 1.5, "GCF(18,30) = [2][3] = 6 -> 6(3x + 5)", size=1.45, bold=True, mono=True, color=TEAL, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Balance-Scale Equations (Inverse Ops)", size=1.58, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 2.5, y + 4.8, 39.0, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.4, "Solve:  3x + 8 = 35", size=1.6, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 12.2, "Step 1 (Subtract 8):  3x = 27", size=1.55, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 16.0, "Step 2 (Divide by 3):  x = 9", size=1.6, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 19.8, "Check: 3(9) + 8 = 27 + 8 = 35!", size=1.48, bold=True, mono=True, color=SLATE, align="center")

    else:  # 10.4
        # Left: Parallelogram Cut-and-Slide (A = bh) & Triangle Half-Rectangle (A = 1/2 bh)
        # Right: Data Center & Spread (Mean, Median, IQR = Q3 - Q1, MAD)
        p.text(x + 22.0, y + 3.0, "Polygon Area: Frame as a Rectangle!", size=1.6, bold=True, color=INK, align="center")
        tx, ty, tw, th = x + 6.5, y + 6.0, 28.0, 10.5
        p.rect(tx, ty, tw, th, fill=WHITE, stroke=BORDER, line_w=0.22)
        p.polygon([(tx, ty + th), (tx + tw, ty + th), (tx + 18.0, ty)], fill=BLUE_FILL, stroke=INK, line_w=0.28)
        p.line(tx + 18.0, ty, tx + 18.0, ty + th, color=TEAL, width=0.28, dashed=True)
        p.text(tx + 19.5, ty + 6.0, "h=8", size=1.48, bold=True, mono=True, color=TEAL)
        p.text(tx + tw / 2.0, ty + th + 2.6, "b = 12 (Triangle = 1/2 of 12×8 = 48)", size=1.42, bold=True, mono=True, color=INK, align="center")
        p.text(x + 22.0, y + h - 1.4, "Parallelogram A = bh  |  Triangle A = ½bh", size=1.45, bold=True, mono=True, color=TEAL, align="center")

        p.line(mid_x + 0.5, y + 1.5, mid_x + 0.5, y + h - 1.5, color=LIGHT_BORDER, width=0.22, dashed=True)
        rx = mid_x + 22.0
        p.text(rx, y + 3.0, "Data Center & Spread Summary", size=1.6, bold=True, color=TEAL, align="center")
        p.rect(mid_x + 2.5, y + 4.8, 39.0, 17.8, fill=SUBTLE_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rx, y + 8.2, "Mean (Fair Share) = Sum ÷ Count", size=1.48, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 11.8, "Median = Middle of SORTED Data", size=1.48, bold=True, mono=True, color=TEAL, align="center")
        p.text(rx, y + 15.4, "IQR = Q₃ - Q₁ (Middle 50% Box)", size=1.48, bold=True, mono=True, color=INK, align="center")
        p.text(rx, y + 19.2, "MAD = Avg Distance |x - Mean|", size=1.48, bold=True, mono=True, color=SLATE, align="center")


# =============================================================================
# 2. SECTION-SPECIFIC COMMON TRAPS ("WATCH OUT!" ALERTS FOR ALL 45 SECTIONS)
# =============================================================================
COMMON_TRAPS: Dict[str, str] = {
    "1.1": "WATCH OUT: In Doubles ± 1 (like 8 + 7), check whether the second addend is 1 MORE or 1 LESS than the anchor double (8+8-1 = 15, or 7+7+1 = 15)!",
    "1.2": "WATCH OUT: When splitting into tens and ones (like 58 + 34 = 80 + 12), remember to regroup the 10 ones into the tens column (80 + 12 = 92, never '812')!",
    "1.3": "WATCH OUT: In Give & Take (addition compensation), if you ADD k to one addend, you must SUBTRACT k from the other addend so the total stays unchanged!",
    "1.4": "WATCH OUT: Never subtract the smaller top ones digit from the larger bottom ones digit (in 83 - 48, do NOT do 8 - 3 = 5); add up from 48 to 83 instead!",
    "1.5": "WATCH OUT: In Constant Difference (subtraction), you must add or subtract the SAME amount to BOTH numbers (73 - 39 = 74 - 40 = 34) to keep the distance equal!",
    "2.1": "WATCH OUT: '6 groups of 4' means 4 + 4 + 4 + 4 + 4 + 4 = 24 (multiplication 6 × 4), NEVER 6 + 4 = 10!",
    "2.2": "WATCH OUT: For ×8 (Double-Double-Double), double the product at EACH step (6 -> 12 -> 24 -> 48) — do not just add 6 at the end!",
    "2.3": "WATCH OUT: For 9 × n = (10 × n) - (1 × n), always subtract ONE GROUP OF n (for 9 × 6, subtract 60 - 6 = 54, not 60 - 9)!",
    "2.4": "WATCH OUT: Check whether the division story gives the number of groups (Sharing) or the size of each group (Grouping) — and remember 0 ÷ n = 0!",
    "2.5": "WATCH OUT: When splitting 8 × 14 into 8 × (10 + 4), multiply BOTH parts by 8: (8 × 10) + (8 × 4) = 80 + 32 = 112 (never 80 + 4 = 84)!",
    "3.1": "WATCH OUT: With unit fractions, a LARGER denominator means MORE cuts and therefore a SMALLER piece: 1/8 < 1/4 < 1/3 < 1/2!",
    "3.2": "WATCH OUT: To build equivalent fractions, MULTIPLY or DIVIDE both numerator and denominator by the same number — never add to top and bottom!",
    "3.3": "WATCH OUT: Clock time is Base-60 (1 hour = 60 minutes, NOT 100 minutes)! Jump to the next whole hour on an open timeline instead of subtracting as base-10.",
    "3.4": "WATCH OUT: Perimeter measures the 1D fence AROUND (add all sides, units: ft); Area counts the 2D squares INSIDE (multiply l × w, units: sq ft)!",
    "4.1": "WATCH OUT: Not every odd number is prime (9 = 3×3, 15 = 3×5, 21 = 3×7, 25 = 5×5, 27 = 3×9 are all composite), and 1 is neither prime nor composite!",
    "4.2": "WATCH OUT: '4 times as many' is multiplicative (4 × b), whereas '4 more than' is additive (b + 4). When given the larger total, DIVIDE to find the base unit!",
    "4.3": "WATCH OUT: In Doubling & Halving, HALVE one factor and DOUBLE the other (18 × 25 = 9 × 50 = 450) — doubling both multiplies the answer by 4!",
    "4.4": "WATCH OUT: A 2-digit × 2-digit multiplication has FOUR partial products in its open array — never multiply only (Tens × Tens) + (Ones × Ones)!",
    "4.5": "WATCH OUT: In Partial Quotients, keep subtracting chunks until the remainder is strictly LESS than the divisor (Remainder < Divisor)!",
    "5.1": "WATCH OUT: Compare fractions only when they refer to the SAME-size whole! Use benchmark 1/2 or distance to 1 whole before finding huge denominators.",
    "5.2": "WATCH OUT: When adding or subtracting like-denominator fractions, add or subtract ONLY the numerators — the denominator (piece size) stays the same!",
    "5.3": "WATCH OUT: To multiply n × (a/b), multiply ONLY the numerator by n: (n × a)/b. Multiplying top and bottom by n just multiplies by n/n = 1!",
    "5.4": "WATCH OUT: 9/100 is 0.09 (9 pennies), NOT 0.9 (9 dimes = 90/100)! Always trade tenths for hundredths (4/10 = 40/100) before adding to hundredths.",
    "5.5": "WATCH OUT: Instead of making borrowing errors across zeros in 10,000 - 4,638, subtract 1 from both numbers (9,999 - 4,637 = 5,362)!",
    "6.1": "WATCH OUT: Classify every angle as Acute (< 90°) or Obtuse (> 90°) BEFORE reading the protractor so you never pick the wrong inner/outer scale!",
    "6.2": "WATCH OUT: Complementary angles add to a 90° right corner; Supplementary angles add to a 180° straight line; a full circle around a point is 360°!",
    "6.3": "WATCH OUT: When finding width from perimeter P, halve P first: w = (P ÷ 2) - l (subtracting only one l from P leaves 2w + l)!",
    "6.4": "WATCH OUT: When a line plot has k Xs above a fraction v, multiply k × v to find their combined total (do NOT add k + v)!",
    "7.1": "WATCH OUT: Multiplication and division have priority over addition and subtraction — in 10 + 5 × 4, multiply 5 × 4 = 20 FIRST to get 30 (never 15 × 4 = 60)!",
    "7.2": "WATCH OUT: Volume counts 3D unit cubes (V = l × w × h in cubic units cm³) — never add l + w + h! Doubling all 3 edges multiplies volume by 2³ = 8.",
    "7.3": "WATCH OUT: In the Over Strategy for 99 × 34 = (100 × 34) - (1 × 34), subtract one full group of 34 (3,400 - 34 = 3,366), not 1!",
    "7.4": "WATCH OUT: In the second row of the standard multiplication algorithm, always write the placeholder 0 in the ones column because you are multiplying by TENS!",
    "7.5": "WATCH OUT: Always check the real-world story for remainders: round UP for charter buses, keep only the whole quotient for full bracelets, or write R/d for exact sharing!",
    "8.1": "WATCH OUT: Choose $1.00 (100¢) when denominators divide into 100 (4, 5, 10, 20, 25); choose the 60-Min Clock when denominators divide into 60 (3, 4, 6, 12, 15)!",
    "8.2": "WATCH OUT: When regrouping 1 whole in 5 1/6 - 2 3/4 (with LCD = 12), trade 1 whole for 12/12 (making 4 14/12), NEVER 10/12!",
    "8.3": "WATCH OUT: Multiplying by a proper fraction (< 1) takes a PART of the number, so the product is SMALLER than the starting number!",
    "8.4": "WATCH OUT: For mixed numbers (like 2 1/2 × 1 1/4), either sum all 4 partial products of the open array OR convert both to improper fractions first!",
    "8.5": "WATCH OUT: Order matters in fraction division! 4 ÷ (1/3) = 12 (how many thirds fit in 4), whereas (1/3) ÷ 4 = 1/12 (one-third shared 4 ways)!",
    "9.1": "WATCH OUT: Line up decimal points vertically and annex trailing zeros (8.40 - 2.75 = 5.65) so every column has a matching place-value digit!",
    "9.2": "WATCH OUT: When shifting the decimal point to make the divisor a whole number (7.2 ÷ 0.15 -> 720 ÷ 15), shift BOTH numbers by the exact same power of 10!",
    "9.3": "WATCH OUT: In an ordered pair (x, y), move horizontally (RIGHT) along the x-axis FIRST, then vertically (UP) parallel to the y-axis SECOND!",
    "10.1": "WATCH OUT: Never add the same number to both terms of a ratio! Always scale ratios by MULTIPLYING or DIVIDING both terms by the same factor.",
    "10.2": "WATCH OUT: When given a percent part (e.g., 40% of the class is 12), divide to find 10% (= 3) and multiply by 10 to find 100% (= 30) — do not multiply 0.40 × 12!",
    "10.3": "WATCH OUT: Only combine LIKE terms with the exact same variable power (never combine 5x + 8 into 13x), and evaluate exponents before multiplying in 3x²!",
    "10.4": "WATCH OUT: Always divide by 2 for triangle area (A = ½bh) and use the PERPENDICULAR height (90° to the base), ignoring slanted side lengths!",
}


# =============================================================================
# 3. READY-TO-USE GRAPHIC ORGANIZERS INSIDE PROBLEM CARDS (PRACTICE A & B)
# =============================================================================
def draw_problem_workspace_organizer(
    p: Any,
    sec_num: str,
    sheet_type: str,
    prob_num: int,
    px: float,
    py: float,
    col_w: float,
    row_h: float,
    prob_prompt: str = "",
) -> None:
    """Draws a light, problem-aware Bridges graphic organizer (open number line, ratio table, open array, or step template) inside the problem card workspace."""
    STROKE_FAINT = "#94A3B8"
    TEXT_FAINT = "#475569"

    org_y = py + row_h - 16.0
    org_x = px + col_w - 44.0
    org_w = 41.0

    has_right_org = (prob_num <= 4) or (sec_num in ("2.3", "4.3", "7.5", "9.3", "10.1") and prob_num <= 6)
    left_x1 = px + 3.0
    if has_right_org:
        left_x2 = org_x - 3.0
        p.text(left_x1, org_y + 1.4, "Way 1 (Bridges Model):", size=1.38, bold=True, color=TEXT_FAINT)
        p.line(org_x - 1.8, org_y - 0.2, org_x - 1.8, org_y + 10.6, color="#CBD5E1", width=0.22, dashed=True)
        dx = left_x1 + 2.0
        while dx <= left_x2 - 1.0:
            dy = org_y + 3.6
            while dy <= org_y + 10.2:
                p.circle(dx, dy, 0.18, fill="#CBD5E1", stroke=None)
                dy += 3.2
            dx += 4.5
    else:
        mid_wx = px + col_w / 2.0
        p.text(left_x1, org_y + 1.4, "Way 1 (Show Model / Steps):", size=1.38, bold=True, color=TEXT_FAINT)
        p.text(mid_wx + 2.5, org_y + 1.4, "Way 2 (2nd Strategy / Check):", size=1.38, bold=True, color=TEXT_FAINT)
        p.line(mid_wx, org_y - 0.2, mid_wx, org_y + 10.6, color="#CBD5E1", width=0.22, dashed=True)
        for col_start, col_end in ((left_x1 + 2.0, mid_wx - 2.0), (mid_wx + 3.5, px + col_w - 3.0)):
            dx = col_start
            while dx <= col_end:
                dy = org_y + 3.6
                while dy <= org_y + 10.2:
                    p.circle(dx, dy, 0.18, fill="#CBD5E1", stroke=None)
                    dy += 3.2
                dx += 4.5

    if not has_right_org:
        return

    # Open Number Line sections
    if sec_num in ("1.2", "1.4", "2.1", "3.2", "3.3", "5.1", "5.2", "5.3", "6.4", "8.2", "10.2"):
        ly = org_y + 6.5
        lx1, lx2 = org_x + 1.5, org_x + org_w - 1.5
        p.text(org_x + org_w / 2.0, org_y + 1.8, "Open Number Line:", size=1.22, color=TEXT_FAINT, align="center")
        p.line(lx1, ly, lx2, ly, color=STROKE_FAINT, width=0.28)
        for t_i in range(5):
            tx = lx1 + t_i * ((lx2 - lx1) / 4.0)
            p.line(tx, ly - 1.0, tx, ly + 1.0, color=STROKE_FAINT, width=0.2)

    # Ratio Table sections
    elif sec_num in ("2.3", "4.3", "7.3", "7.5", "9.2"):
        p.text(org_x, org_y + 0.8, "Ratio Table:", size=1.25, color=TEXT_FAINT)
        cw_cell, rh_cell = 9.5, 4.2
        for r_i in range(2):
            for c_i in range(4):
                p.rect(
                    org_x + c_i * cw_cell,
                    org_y + 1.8 + r_i * rh_cell,
                    cw_cell,
                    rh_cell,
                    fill="#F8FAFC" if c_i == 0 else WHITE,
                    stroke=STROKE_FAINT,
                    line_w=0.2,
                )

    # Open Array sections (2-part or 4-part)
    elif sec_num in ("2.2", "2.4", "2.5", "3.4", "4.4", "4.5", "6.3", "7.4", "8.3", "8.4", "10.3"):
        p.text(org_x, org_y + 1.0, "Open Array:", size=1.22, color=TEXT_FAINT)
        ax, ay, aw, ah = org_x + 4.0, org_y + 2.2, 32.0, 7.6
        p.rect(ax, ay, aw, ah, fill="#F8FAFC", stroke=STROKE_FAINT, line_w=0.22)
        p.line(ax + 19.0, ay, ax + 19.0, ay + ah, color=STROKE_FAINT, width=0.2, dashed=True)
        if sec_num in ("4.4", "7.4", "8.3", "8.4"):
            p.line(ax, ay + 4.0, ax + aw, ay + 4.0, color=STROKE_FAINT, width=0.2, dashed=True)

    # PRIME-01 Tape Diagram sections
    elif sec_num in ("4.2", "10.1"):
        p.text(org_x, org_y + 1.2, "PRIME-01 Tape Lid:", size=1.22, color=TEXT_FAINT)
        for i in range(4):
            p.rect(org_x + i * 6.4, org_y + 2.4, 6.0, 3.6, fill=WHITE, stroke=STROKE_FAINT, line_w=0.2)
        for i in range(3):
            p.rect(org_x + i * 6.4, org_y + 6.5, 6.0, 3.6, fill=WHITE, stroke=STROKE_FAINT, line_w=0.2)

    # Coordinate Grid (9.3)
    elif sec_num == "9.3":
        gx, gy, gw, gh = org_x + 10.0, org_y + 0.6, 24.0, 9.8
        for c_i in range(7):
            lx = gx + c_i * (gw / 6.0)
            p.line(lx, gy, lx, gy + gh, color="#E2E8F0", width=0.16)
        for r_i in range(5):
            ly = gy + r_i * (gh / 4.0)
            p.line(gx, ly, gx + gw, ly, color="#E2E8F0", width=0.16)
        p.line(gx, gy + gh, gx + gw + 1.0, gy + gh, color=STROKE_FAINT, width=0.28)
        p.line(gx, gy - 0.6, gx, gy + gh, color=STROKE_FAINT, width=0.28)

    # 3D Rectangular Prism Layer Organizer (7.2)
    elif sec_num == "7.2":
        p.rect(org_x + 0.5, org_y + 1.6, org_w - 1.0, 8.2, fill="#F8FAFC", stroke=STROKE_FAINT, r=0.5, line_w=0.2)
        bx0, by0, bw0, bh0 = org_x + 2.0, org_y + 4.2, 8.5, 4.4
        dx0, dy0 = 2.4, -1.5
        p.rect(bx0, by0, bw0, bh0, fill=WHITE, stroke=STROKE_FAINT, line_w=0.2)
        p.polygon([(bx0, by0), (bx0 + dx0, by0 + dy0), (bx0 + bw0 + dx0, by0 + dy0), (bx0 + bw0, by0)], fill="#E2E8F0", stroke=STROKE_FAINT, line_w=0.18)
        p.polygon([(bx0 + bw0, by0), (bx0 + bw0 + dx0, by0 + dy0), (bx0 + bw0 + dx0, by0 + bh0 + dy0), (bx0 + bw0, by0 + bh0)], fill="#CBD5E1", stroke=STROKE_FAINT, line_w=0.18)
        p.text(org_x + 14.0, org_y + 4.8, "B = l×w: ___________", size=1.18, mono=True, color=TEXT_FAINT)
        p.text(org_x + 14.0, org_y + 8.2, "V = B×h: ___________", size=1.18, mono=True, color=TEXT_FAINT)

    else:
        p.rect(org_x + 0.5, org_y + 1.8, org_w - 1.0, 7.6, fill="#F8FAFC", stroke=STROKE_FAINT, r=0.5, line_w=0.2)
        p.text(org_x + 2.0, org_y + 4.8, "Step 1: _______________________", size=1.18, mono=True, color=TEXT_FAINT)
        p.text(org_x + 2.0, org_y + 8.0, "Check:  _______________________", size=1.18, mono=True, color=TEXT_FAINT)


# =============================================================================
# 4. TUTOR / COACH SETUP & INTERMEDIATE STEP FORMATTER FOR ANSWER KEY
# =============================================================================
from big_ideas_sc6_diagrams import (
    _parse_single_rpn_clause,
)


def _convert_key_list_to_rpn_and_setup(key_list: List[str]) -> tuple[str, str]:
    """Converts a simple algebraic/key list like ['46', '+', '38', '='] or ['5', 'a/b', '8', '+', '7', 'a/b', '8', '='] into (paper_setup, rpn_keys)."""
    tokens: List[str] = []
    i = 0
    n = len(key_list)
    while i < n:
        # Mixed number: w a/b n a/b d
        if i + 4 < n and key_list[i + 1] == "a/b" and key_list[i + 3] == "a/b":
            tokens.append(f"{key_list[i]} {key_list[i+2]}/{key_list[i+4]}")
            i += 5
            continue
        if i + 2 < n and key_list[i + 1] == "a/b":
            tokens.append(f"{key_list[i]}/{key_list[i+2]}")
            i += 3
            continue
        t = key_list[i]
        if t != "=":
            tokens.append("×" if t == "*" else ("÷" if t == "/" else t))
        i += 1
    setup_str = " ".join(tokens)
    # Build concise RPN check string
    rpn_parts: List[str] = []
    op_pending: str | None = None
    for idx, tok in enumerate(tokens):
        if tok in ("+", "-", "×", "÷"):
            op_pending = tok
        else:
            if "/" in tok and any(c.isdigit() for c in tok):
                if " " in tok:
                    w_part, f_part = tok.split(" ", 1)
                    num_p, den_p = f_part.split("/", 1)
                    rpn_tok = f"{w_part} [.] {num_p} [.] {den_p}"
                else:
                    num_p, den_p = tok.split("/", 1)
                    rpn_tok = f"[.] {num_p} [.] {den_p}"
            else:
                rpn_tok = tok
            if not rpn_parts:
                rpn_parts.append(f"{rpn_tok} [ENTER]")
            elif op_pending:
                rpn_parts.append(f"{rpn_tok} [{op_pending}]")
                op_pending = None
            else:
                rpn_parts.append(rpn_tok)
    return (setup_str, " ".join(rpn_parts))


def parse_tutor_setup_and_keys(sec_num: str, prob: Dict[str, Any]) -> tuple[str, str]:
    """Returns (paper_setup, sc6_keys) for a problem on Practice A or Practice B."""
    raw_keys = prob.get("keys", "")
    if isinstance(raw_keys, list):
        return _convert_key_list_to_rpn_and_setup([str(x) for x in raw_keys])
    keys = str(raw_keys).strip()
    if not keys:
        return ("", "")
    if "[" not in keys:
        return (keys, "Mental / Table Check")

    clauses = [c.strip() for c in keys.replace(" / ", "; ").split(";") if c.strip()]
    prev_pair: List[str] = []
    parsed_parts: List[str] = []
    for cl in clauses:
        p_str = _parse_single_rpn_clause(cl, prev_pair)
        if p_str:
            parsed_parts.append(p_str)
    paper_setup = "; ".join(parsed_parts) if parsed_parts else keys.replace("[", "").replace("]", "")
    return (paper_setup, keys)


def format_tutor_solution_step(sec_num: str, prob: Dict[str, Any]) -> str:
    """Converts a problem's key sequence into a clear paper-and-pencil setup + SC-6 check."""
    setup_str, keys_str = parse_tutor_setup_and_keys(sec_num, prob)
    if not setup_str:
        return ""
    if keys_str == "Mental / Table Check":
        return f"Setup: {setup_str}"
    return f"Setup: {setup_str}  |  SC-6: {keys_str}"
