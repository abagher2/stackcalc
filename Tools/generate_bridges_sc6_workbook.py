#!/usr/bin/env python3
"""
Publication-Grade Section-by-Section Bridges in Mathematics Series Generator
for Grade 3, Grade 4, and Grade 5 (Three Separate 108-Page US Letter KDP Books + Full-Wrap Covers).

Each book covers all 8 Official Bridges in Mathematics Units × 4 Modules per Unit = 32 Sections (1.1–8.4)
in the exact unit and section ordering of the Bridges in Mathematics Grade 3, Grade 4, and Grade 5 books:
  - Pages i–iv (4 pages): Title Page, Series Frontispiece & Copyright, Table of Contents, and Bridges Preface
  - Page 1 (1 page): Master 8-Unit & 32-Module Progress Index
  - Page 2 (1 page): 100-Point Two-Method Mastery Scoring & SC-6 Work-Check Guide
  - Pages 3–74 (72 pages): 8 Unit Story Introductions + 64 Practice A & B Worksheets (640 Multi-Method Problems)
  - Pages 75–78 (4 pages): Appendices A–D (Formulas, SC-6 Reference, Manipulative Guide & Mastery Certificate)
  - Pages 79–82 (4 pages): Appendix E — Student Self-Check Answer Key (All 640 Practice A & B Answers)
  - Pages 83–90 (8 pages): Appendix F — 8 Unscaffolded End-of-Unit Mastery Quizzes (80 Assessment Items)
  - Pages 91–93 (3 pages): Appendix G — All 80 Unit Quiz Answers, Standards Crosswalk & 3D Block Studios
  - Pages 94–101 (8 pages): Appendix H — Complete 8-Unit Worked-Setup & SC-6 Keystroke Solution Guide (All 640 Problems)
  - Pages 102–104 (3 pages): Appendix I — 8-Unit Misconception Matrix, Mastery Roster & Extra 5 mm Dot-Grid Scratchpad

Produces (with ZERO website file modifications):
  1. Book-Bridges-Grade-3-Math-Lab-Interior-108pp.pdf & Book-Bridges-Grade-3-Math-Lab-KDP-Cover.pdf
  2. Book-Bridges-Grade-4-Math-Lab-Interior-108pp.pdf & Book-Bridges-Grade-4-Math-Lab-KDP-Cover.pdf
  3. Book-Bridges-Grade-5-Math-Lab-Interior-108pp.pdf & Book-Bridges-Grade-5-Math-Lab-KDP-Cover.pdf
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any, Dict, List

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT / "Tools") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "Tools"))

import generate_big_ideas_sc6_workbook as bi_wb
from bridges_curriculum_compiler import (
    draw_bridges_concept_diagram,
    draw_bridges_workspace_organizer,
    format_tutor_solution_step,
    parse_tutor_setup_and_keys,
)
from bridges_blocks_data import BLOCKS_DATASET
from bridges_g3_data import G3_DATASET
from bridges_g4_data import G4_DATASET
from bridges_g5_data import G5_DATASET
from curriculum_shared import generate_kdp_full_wrap_cover_pdf

WATCH_CALC_ROOT = REPO_ROOT.parent / "watch-calc-32"
KDP_OUT_DIR = WATCH_CALC_ROOT / "Education" / "output" / "pdf" / "kdp_upload_ready"


GRADE_BOOK_META: Dict[int, Dict[str, Any]] = {
    35: {
        "book_id": "bridges_blocks",
        "interior_filename": "Book-Bridges-Blocks-Math-Lab-Interior-108pp.pdf",
        "cover_filename": "Book-Bridges-Blocks-Math-Lab-KDP-Cover.pdf",
        "subtitle": "Step-by-Step 3D Block Studio Lessons, Worked Examples & SC-6 Checks for Bridges in Mathematics (Grades 3–5)",
        "unit_methods_summary": {
            1: "PLACE-01 Make-Ten, Open Line & Give/Take",
            2: "PLACE-01 10× Shifts & Constant Diff",
            3: "PLACE-01 Docked Decimal Tray (0.001)",
            4: "PRIME-01 Loops, Towers & Division",
            5: "PRIME-01 Tape Lid, 2-Transfer & Venn",
            6: "PRIME-01 5-Col Ratio Tables & ÷R",
            7: "FRAC-01 84 mm Towers & Benchmarks",
            8: "FRAC-01 Unbundling, n×a/b & Frac Div",
        },
        "unit_sc6_modes": {
            1: (
                "[▦], [f][LINE], [≠], [g][COUNT]",
                ["f", "LINE", "48", "ENTER", "30", "+", "5", "+"],
                "[▦] 10-Frame Mode; [f][LINE] Open Number Line jump animation; [≠] Give & Take balance test (flashes NO = equal!); [g][COUNT] Counters/Number Rack",
            ),
            2: (
                "[NUM], [f][10ˣ], [≠], [f][LINE], [f][RECT]",
                ["NUM", "f", "LINE", "2647", "ENTER", "5000", "-"],
                "[NUM] Whole-Number Mode & [f][10ˣ] Powers of 10; [≠] Constant Difference balance test; [f][LINE] Adding-Up jumps; [f][RECT] Open Array area",
            ),
            3: (
                "[FDISP], [g][/c], [f][>], [g][RND], [f][IP], [f][$]",
                [".", "3", ".", "4", "FDISP", "3.748", "g", "RND"],
                "[FDISP] & [f][$] Currency Mode; [g][/c] convert to 100ths; [f][>] & [g][<] compare (YES/NO); [g][FIX]+[g][RND] rounding; [f][IP]/[g][FP] split",
            ),
            4: (
                "[g][REP], [g][COUNT], [f][RECT], [f][LINE], [g][÷R]",
                ["6", "ENTER", "g", "REP", "28", "ENTER", "4", "g", "÷R"],
                "[g][REP] & [g][COUNT] Loops & Groups skip-counting; [f][RECT] 90°-rotated array area; [f][LINE] number-line jumps; [g][÷R] division & [g][FACT]",
            ),
            5: (
                "[PRIME], [g][FACT], [f][C.FAC], [g][a:b], [GCF], [f][LCM]",
                ["24", "g", "FACT", "12", "ENTER", "18", "GCF", "f", "LCM"],
                "[PRIME] primality test; [g][FACT] & [f][C.FAC] factor pairs; [x²]/[f][√x] squares; [g][a:b] tape ratio; [≠] Doubling/Halving; [GCF] & [f][LCM]",
            ),
            6: (
                "[g][a:b], [▦], [f][RECT], [g][÷R], [FDISP]",
                ["1", "ENTER", "5", "g", "a:b", "475", "ENTER", "16", "g", "÷R"],
                "[g][a:b] Ratio Table Mode (press [▦] to toggle 4-column table); [f][RECT] Open Array; [g][÷R] Partial Quotients & Remainder (Y=Rem, X=Quot)",
            ),
            7: (
                "[.]n[.]d, [f][LINE], [f][>], [g][SIMP], [g][/c], [f][d/c]",
                ["f", "LINE", ".", "4", ".", "6", "g", "SIMP", "f", ">"],
                "Two-Dot Fractions ([.]n[.]d); [f][LINE] Fraction Number Line; [f][>] & [g][<] compare; [g][SIMP] simplify; [g][/c] common denom; [f][d/c] & [FDISP]",
            ),
            8: (
                "w[.]n[.]d, [f][d/c], [f][LINE], [g][/c], [g][÷R]",
                ["f", "LINE", "4", ".", "1", ".", "4", "f", "d/c"],
                "Two-Dot Mixed Numbers (w[.]n[.]d); [f][d/c] unbundle improper <-> mixed; [f][LINE] Double Number Line Adding-Up; [g][/c] LCD trade; [g][÷R] & [f][1/x]",
            ),
        },
        "formulas": [
            (
                "UNITS 1–3: PLACE VALUE STUDIO (PLACE-01 — 6×2 WHOLE & DECIMAL TRAYS + GOLD [+1] TOKENS)",
                [
                    "• Give & Take & Constant Difference on the 2-Row Tray: Moving +k units from Row B to Row A keeps the sum constant (a + b = (a+k) + (b-k)); shifting BOTH rows by -1 turns 5,000 - 2,647 into 4,999 - 2,646 (zero borrows!).",
                    "• Ten-Times Socket Shift & Gold [+1] Carry Tokens: Sliding digits 1 socket LEFT multiplies by 10; whenever any column reaches 10+, snap a Gold [+1] Carry Token 1 socket left.",
                    "• Docked Decimal Tray (Tenths, Hundredths & Thousandths): Dock the Decimal Tray at the raised decimal point (•) and fill empty decimal sockets with [0] blocks to compare, add, or subtract decimals.",
                ],
            ),
            (
                "UNITS 4–5: PRIME FACTOR STUDIO (PRIME-01 — LOGARITHMIC PRIME TOWERS, VENN TRAY & TAPE LID)",
                [
                    "• Logarithmic Prime Tower Heights (h(p) = 7.0·log2(p) mm): [2] = 7.00 mm, [3] = 11.09 mm, [5] = 16.25 mm, [7] = 19.65 mm. Stacking blocks adds their heights to multiply—proving a × b = b × a and (a×b)×c = a×(b×c) by equal physical height!",
                    "• Factor-2 Transfer (Doubling & Halving): Lifting one [2] block off Tower B (÷2) and snapping it onto Tower A (×2) proves 35 × 16 = 70 × 8 = 140 × 4 = 560.",
                    "• Tape Diagram Lid (A1..A6 / B1..B5) & Venn Tray: Place 1 tower in B1 and k identical towers in A1..Ak for 'k times as many'; overlap prime blocks in the Venn Tray for GCF (center) and LCM (union).",
                ],
            ),
            (
                "UNIT 6: PRIME FACTOR STUDIO LID (PRIME-01 — 5-COLUMN BRIDGES RATIO TABLES & PARTIAL QUOTIENTS)",
                [
                    "• 5-Column Bridges Ratio Table ((A1,B1)..(A5,B5)): Place the unit rate in Column 1 (A1 = 1, B1 = r) and stack identical multiplier blocks (×2, ×5, ×10, ×20) onto both rows across Columns 2–5.",
                    "• Reverse Ratio Table Partial Quotients (Division): Place divisor d in (A1=1, B1=d), build landmark columns (×10, ×20, ×5), and sum the Row A partial quotients whose Row B partial products add to the dividend.",
                ],
            ),
            (
                "UNITS 7–8: 84 MM FRACTION STUDIO (FRAC-01 — PROPORTIONAL TOWERS & TWIN COMPARATOR LID)",
                [
                    "• Exact 84.0 mm Proportional Heights (84 = 2² × 3 × 7): 1 Whole = 84.0 mm, 1/2 = 42.0 mm, 1/3 = 28.0 mm, 1/4 = 21.0 mm, 1/6 = 14.0 mm, 1/8 = 10.5 mm, 1/12 = 7.0 mm. Equivalent fractions stand dead-flush in the Twin Comparator!",
                    "• Unbundling Wholes & Common-Denominator Trades: Trade one 84.0 mm Whole block for b/b unit blocks when subtracting mixed numbers (4 1/6 -> 3 7/6), and trade unlike bars into dead-flush twelfths (1/12 = 7.0 mm).",
                    "• Fraction Multiplication & Division: n × (a/b) stacks n groups of a/b bars; W ÷ (1/b) = W × b packs 1/b bars against W Wholes ('how many fit?'); (1/b) ÷ W = 1/(b×W) splits one 1/b bar into W equal shares.",
                ],
            ),
        ],
    },
    3: {
        "book_id": "bridges_g3",
        "interior_filename": "Book-Bridges-Grade-3-Math-Lab-Interior-108pp.pdf",
        "cover_filename": "Book-Bridges-Grade-3-Math-Lab-KDP-Cover.pdf",
        "subtitle": "Section-by-Section Guide: Open Number Lines, Loops & Groups, Arrays & Fractions (Grade 3)",
        "unit_methods_summary": {
            1: "Addition Table, Open Line & Give/Take",
            2: "Loops & Groups, Arrays & Ratio Tables",
            3: "Rounding, Give & Take & Constant Diff",
            4: "Time, Mass/Volume & 84mm Fraction Bars",
            5: "Fact Families, Area & Split Arrays",
            6: "Quadrilateral Sort & Perimeter vs Area",
            7: "2-Digit × 1-Digit Arrays & Fractions",
            8: "Bridge Span Data, Line Plots & Budgets",
        },
        "formulas": [
            (
                "UNITS 1 & 3: OPEN NUMBER LINES, GIVE & TAKE, AND CONSTANT DIFFERENCE",
                [
                    "• Give & Take (Addition Compensation): Adding k to one addend and subtracting k from the other keeps the sum constant: a + b = (a + k) + (b - k) (e.g., 298 + 145 = 300 + 143 = 443).",
                    "• Constant Difference (Subtraction): Shifting both minuend and subtrahend by the same amount ±k keeps the difference constant: a - b = (a + k) - (b + k) (e.g., 500 - 268 = 499 - 267 = 232).",
                    "• Place Value & Rounding: 1,000 = 10 hundreds = 100 tens = 1,000 ones. Midpoint 5 rounds up to the next ten or hundred.",
                ],
            ),
            (
                "UNITS 2, 5 & 7: MULTIPLICATION, DIVISION, OPEN ARRAYS & ASSOCIATIVE PROPERTY",
                [
                    "• Multiplication Fact Strategies: Double (×2), Double-Double (×4), Double-Double-Double (×8), Half-of-Ten (×5), Nine-is-Ten-Minus-One (9×n = 10n - n).",
                    "• Distributive Split Array: a × (b + c) = (a × b) + (a × c) (e.g., 7 × 8 = (5 × 8) + (2 × 8) = 40 + 16 = 56; and 24 × 6 = (20 × 6) + (4 × 6) = 120 + 24 = 144).",
                    "• Inverse Fact Family & Associative Property: If a × b = c, then c ÷ a = b and c ÷ b = a; (a × b) × c = a × (b × c).",
                ],
            ),
            (
                "UNITS 4 & 7: TIME, METRIC MEASUREMENT & 84 MM FRACTION BARS (FRAC-01)",
                [
                    "• Time & Metric Units: 1 hour = 60 minutes; 1 kilogram (kg) = 1,000 grams (g); 1 liter (L) = 1,000 milliliters (mL); 1 meter (m) = 100 centimeters (cm); 1 foot = 12 inches.",
                    "• Unit Fractions & Whole Numbers: a/b is a copies of unit fraction 1/b. 1 Whole = 2/2 = 3/3 = 4/4 = 6/6 = 8/8 (84 mm FRAC-01 bar).",
                    "• Comparing Fractions: Same Denominator -> larger numerator is greater (5/8 > 3/8); Same Numerator -> smaller denominator has LARGER pieces (2/3 > 2/6).",
                ],
            ),
            (
                "UNITS 6 & 8: GEOMETRY, AREA & PERIMETER, AND BRIDGE DESIGN LINE PLOTS",
                [
                    "• Rectangle Area & Perimeter: Area A = L × W (square units covering the inside); Perimeter P = 2L + 2W = 2(L + W) (linear units around the outside border).",
                    "• Quadrilateral Hierarchy: A square (4 right angles + 4 equal sides) is both a rectangle and a rhombus, and all three are parallelograms (2 pairs of parallel sides).",
                    "• Fractional Line Plots (1/4 & 1/2 Inch): Rewrite 1/2 = 2/4 so all marks share denominator 4; Range = Longest - Shortest.",
                ],
            ),
        ],
    },
    4: {
        "book_id": "bridges_g4",
        "interior_filename": "Book-Bridges-Grade-4-Math-Lab-Interior-108pp.pdf",
        "cover_filename": "Book-Bridges-Grade-4-Math-Lab-KDP-Cover.pdf",
        "subtitle": "Section-by-Section Guide: Ratio Tables, 4-Part Open Arrays, Fractions, Decimals & Angles (Grade 4)",
        "unit_methods_summary": {
            1: "Prime Towers, Tape Models & Factors",
            2: "Ratio Tables, 4-Part Arrays & Division",
            3: "Fraction Benchmarks & Hundredths Grids",
            4: "Place Value to 1,000,000 & Constant Diff",
            5: "360° Circle Angles, Symmetry & Formulas",
            6: "Partial Quotients, Line Plots & n × a/b",
            7: "Common Denominators & Std Algorithm",
            8: "Playground Scale Models, Fall Zones & Budgets",
        },
        "formulas": [
            (
                "UNITS 1, 2, 6 & 7: FACTORS, RATIO TABLES, 4-PART ARRAYS & PARTIAL QUOTIENTS",
                [
                    "• Prime vs. Composite & Multiplicative Comparison: Prime numbers have exactly 2 factors (1 and p); 'N is k times as many as M' -> N = k × M.",
                    "• 4-Part Open Array & Standard Algorithm: (a + b) × (c + d) = ac + ad + bc + bd. In 2-digit × 2-digit multiplication, Line 1 = ones × top and Line 2 = tens × top (with a 0 in the ones column!).",
                    "• Partial Quotients & Remainders: Dividend = (Divisor × Quotient) + Remainder (0 ≤ R < Divisor). Verify on SC-6 with [g][÷R].",
                ],
            ),
            (
                "UNITS 3, 6 & 7: FRACTIONS, MIXED NUMBERS & HUNDREDTHS DECIMALS",
                [
                    "• Equivalent Fractions & Benchmarks (0, 1/2, 1): a/b = (a × k)/(b × k); compare to 1/2 (e.g., 5/8 > 4/8 while 5/12 < 6/12) or distance to 1 whole (7/8 > 5/6 since 1/8 < 1/6).",
                    "• Mixed-Number Regrouping & Whole × Fraction: Trade 1 whole = b/b when subtracting (4 1/6 = 3 7/6); n × (a/b) = (n × a)/b (multiply ONLY the numerator by n!).",
                    "• Tenths & Hundredths Decimals: 1/10 = 10/100 = 0.1 = 0.10 (1 dime); 1/100 = 0.01 (1 penny); 1/4 = 0.25, 1/2 = 0.50, 3/4 = 0.75, 1/5 = 0.20.",
                ],
            ),
            (
                "UNIT 4: MULTI-DIGIT PLACE VALUE TO 1,000,000, GIVE & TAKE, AND MEASUREMENT",
                [
                    "• Ten-Times Place Value Rule: Each place to the left is 10 times as great (10,000 = 10 × 1,000); Give & Take for addition (a+b = (a+k)+(b-k)); Constant Difference for subtraction across zeros.",
                    "• Customary & Metric Conversions: 1 km = 1,000 m; 1 m = 100 cm = 1,000 mm; 1 kg = 1,000 g; 1 L = 1,000 mL; 1 yd = 3 ft = 36 in.; 1 lb = 16 oz; 1 hr = 60 min.",
                ],
            ),
            (
                "UNITS 5 & 8: 360° CIRCLE ANGLES, AREA/PERIMETER FORMULAS & PLAYGROUND FALL ZONES",
                [
                    "• Circle Turn Angles: Full circle = 360°; Straight angle = 180°; Right angle = 90°; 1 clock hour (1/12 turn) = 30°; Complementary angles sum to 90°; Supplementary angles sum to 180°.",
                    "• Missing Rectangle Dimensions: From Area, W = A ÷ L; from Perimeter P = 2(L + W), use the Half-Perimeter Shortcut: L + W = P ÷ 2 -> W = (P ÷ 2) - L.",
                    "• Playground Safety Fall Zone: A safety margin of k feet on ALL 4 sides of an L × W structure gives outer dimensions (L + 2k) by (W + 2k).",
                ],
            ),
        ],
    },
    5: {
        "book_id": "bridges_g5",
        "interior_filename": "Book-Bridges-Grade-5-Math-Lab-Interior-108pp.pdf",
        "cover_filename": "Book-Bridges-Grade-5-Math-Lab-KDP-Cover.pdf",
        "subtitle": "Section-by-Section Guide: 3D Volume, Money & Clock Fractions, Decimals & Solar Design (Grade 5)",
        "unit_methods_summary": {
            1: "Order of Operations, V = B×h & Ratio Div",
            2: "$1.00 Money & 60-Min Clock Fractions & LCD",
            3: "Thousandths, Give/Take & Powers of 10",
            4: "Decimal Strategies, Std Alg & Partial Quot",
            5: "Fraction × Fraction Arrays & Unit Frac Div",
            6: "Coordinate Quadrant I, Hierarchy & Volume",
            7: "a ÷ b = a/b, Dec × Dec Grids & ÷Shift",
            8: "Solar Angles, Model House Volume & kWh",
        },
        "formulas": [
            (
                "UNITS 1, 6 & 8: ORDER OF OPERATIONS & 3D RECTANGULAR PRISM VOLUME",
                [
                    "• Order of Operations & RPN Stack: Evaluate parentheses ( ) and brackets [ ] from the inside out first, then multiplication/division left-to-right, then addition/subtraction.",
                    "• Rectangular Prism Volume & Surface Area: V = B × h = l × w × h (cubic units); Composite Volume V = V_1 + V_2; Surface Area SA = 2(lw) + 2(lh) + 2(wh).",
                    "• 3D Dimension Scaling Law: Scaling all 3 dimensions (l, w, h) by factor k multiplies surface area by k² and volume by k³ (doubling all 3 edges multiplies volume by 2³ = 8!).",
                ],
            ),
            (
                "UNITS 2, 5 & 7: FRACTION OPERATIONS, MONEY/CLOCK MODELS & FRACTION DIVISION",
                [
                    "• Money ($1.00 = 100¢) & Clock (1 hr = 60 min) Models: Use 100ths for denominators 2, 4, 5, 10, 20, 25, 50 and 60ths for denominators 2, 3, 4, 5, 6, 10, 12, 15, 20, 30; universal LCD = LCM(b, d).",
                    "• Fraction & Mixed-Number Multiplication: (a/b) × (c/d) = (a × c)/(b × d); for mixed numbers use the 4-Quadrant Area Array or convert to improper fractions.",
                    "• Three Division Structures: Equal sharing a ÷ b = a/b; Whole ÷ Unit Fraction W ÷ (1/b) = W × b (how many 1/b fit in W); Unit Fraction ÷ Whole (1/b) ÷ W = 1/(b × W).",
                ],
            ),
            (
                "UNITS 3, 4 & 7: THOUSANDTHS, POWERS OF 10 (10^n) & DECIMAL MULTIPLICATION/DIVISION",
                [
                    "• Powers of 10 & Metric Shifts: 10¹ = 10, 10² = 100, 10³ = 1,000. Multiplying by 10^n shifts digits n places LEFT; dividing by 10^n shifts digits n places RIGHT.",
                    "• Decimal Multiplication & Division: Tenths × Tenths = Hundredths (0.a × 0.b = (ab)/100); to divide by a decimal divisor, multiply BOTH dividend and divisor by ×10 or ×100.",
                ],
            ),
            (
                "UNITS 6 & 8: COORDINATE PLANE, POLYGON HIERARCHY & SOLAR ENERGY BUDGETS",
                [
                    "• Coordinate Graphing (Quadrant I): Ordered pair (x, y) moves x units RIGHT along the horizontal x-axis, then y units UP along the vertical y-axis from the origin (0, 0).",
                    "• Inclusive Quadrilateral Hierarchy: Square -> Rectangle & Rhombus -> Parallelogram -> Trapezoid (inclusive) -> Quadrilateral (subcategories inherit all parent properties).",
                    "• Solar Energy Math: Kilowatts (kW) = Watts ÷ 1,000; Daily kWh = kW × Hours; Annual Savings = Annual kWh × ($/kWh); Payback Period = Net Cost ÷ Annual Savings.",
                ],
            ),
        ],
    },
}


def clean_bridges_manipulative_label(raw: str) -> str:
    """Replaces SKU codes and studio names with clean, non-redundant manipulative labels."""
    s = re.sub(r"\s*\((?:PRIME-01|FRAC-01|PLACE-01)\)", "", raw)
    s = re.sub(r"(?<=Studio)\s*[•·-]?\s*(?:PRIME-01|FRAC-01|PLACE-01)\b", "", s)
    s = re.sub(r"\s*[•·-]\s*(?:PRIME-01|FRAC-01|PLACE-01)\b", "", s)
    replacements = {
        "Prime Factor Studio + Fraction Studio + Place Value Studio": "Prime Factor, Fraction & Place Value Blocks",
        "Prime Factor Studio, Fraction Studio & Place Value Studio": "Prime Factor, Fraction & Place Value Blocks",
        "Place Value Studio + Fraction Studio + Prime Factor Studio": "Place Value, Fraction & Prime Factor Blocks",
        "Fraction Studio + Prime Factor Studio + Place Value Studio": "Fraction, Prime Factor & Place Value Blocks",
        "Prime Factor Studio + Place Value Studio": "Prime Factor & Place Value Blocks",
        "Place Value Studio + Prime Factor Studio": "Place Value & Prime Factor Blocks",
        "Fraction Studio + Place Value Studio": "Fraction Strips & Place Value Blocks",
        "Place Value Studio + Fraction Studio": "Place Value Blocks & Fraction Strips",
        "Fraction Studio + Prime Factor Studio": "Fraction Strips & Prime Factor Towers",
        "Prime Factor Studio + Fraction Studio": "Prime Factor Towers & Fraction Strips",
        "84 mm Fraction Studio": "84 mm Fraction Strips",
        "84mm Fraction Studio": "84 mm Fraction Strips",
        "Place Value Studio": "Place Value Blocks",
        "Fraction Studio": "Fraction Strips",
        "Prime Factor Studio": "Prime Factor Towers",
        "PRIME-01": "Prime Factor Towers",
        "FRAC-01": "Fraction Strips",
        "PLACE-01": "Place Value Blocks",
    }
    for k, v in replacements.items():
        s = s.replace(k, v)
    return " ".join(s.split())


def make_front_matter_drawer(grade_num: Any):
    meta = GRADE_BOOK_META[grade_num]
    is_blocks_ed = (grade_num == 35)
    grade_num = "3–5" if is_blocks_ed else grade_num
    subtitle = meta["subtitle"]
    doc_footer = f"BRIDGES IN MATHEMATICS GRADE {grade_num} LAB • STUDENT PRACTICE WORKBOOK"

    def _draw_front_matter(c: canvas.Canvas, chapters: List[Dict[str, Any]], is_coach: bool = False) -> None:
        CanvasPage = bi_wb.CanvasPage
        INK = bi_wb.INK
        SLATE = bi_wb.SLATE
        MUTED = bi_wb.MUTED
        BORDER = bi_wb.BORDER
        LIGHT_BORDER = bi_wb.LIGHT_BORDER
        SUBTLE_HDR = bi_wb.SUBTLE_HDR
        BAND_HDR = bi_wb.BAND_HDR
        M2_BG = bi_wb.M2_BG
        WHITE = bi_wb.WHITE
        TEAL_ACCENT = bi_wb.TEAL_ACCENT
        ASSETS_MANUALS_DIR = bi_wb.ASSETS_MANUALS_DIR

        margin = 16.0
        uw = (letter[0] / mm) - 2 * margin
        left_x = 30.0
        right_x = (letter[0] / mm) - 30.0
        content_w = right_x - left_x

        # =========================================================
        # PAGE i (RECTO): FULL TITLE PAGE
        # =========================================================
        p = CanvasPage(c, letter)
        p.text(
            left_x,
            54.0,
            f"THE STACKCALC LIBRARY  •  BRIDGES IN MATHEMATICS GRADE {grade_num} COMPANION (8 UNITS • 32 MODULES)",
            size=2.25,
            bold=True,
            mono=True,
            color=INK,
        )
        p.text(left_x, 68.0, "BRIDGES IN MATH", size=9.0, bold=True, color=INK)
        p.text(left_x, 80.5, "3D BLOCKS LAB" if is_blocks_ed else f"GRADE {grade_num} LAB", size=9.0, bold=True, color=INK)
        desc_body = (
            "A hands-on, block-first companion workbook curating the 32 core lessons of Bridges in Mathematics "
            "(Grades 3–5) that best typify the use of our three physical 3D Block Studios: the Place Value Studio "
            "(PLACE-01), the Prime Factor & Ratio/Tape Studio (PRIME-01), and the 84 mm Fraction Studio (FRAC-01). "
            "Every lesson is cross-referenced to its official Bridges Grade, Unit & Module and features step-by-step "
            "physical block-building instructions, worked examples built with the blocks and Bridges visual models, "
            "and step-by-step verification on the StackCalc SC-6 calculator."
            if is_blocks_ed
            else f"A complete, section-by-section Grade {grade_num} companion workbook following all 8 Official Units and "
            f"32 Modules (Sections 1.1–8.4) of Bridges in Mathematics Grade {grade_num} in exact curriculum order. "
            f"Includes 8 illustrated Unit Story Introductions, 64 Practice A & B Worksheets (640 multi-method problems), "
            f"8 End-of-Unit Mastery Quizzes (80 assessment items), and complete back-of-book Answer Keys with worked "
            f"paper setups and StackCalc SC-6 keystrokes—paired with our three 3D Block Studios (Place Value Blocks, "
            f"84 mm Fraction Strips, and Prime Factor Towers)."
        )

        p.line(left_x, 88.0, right_x, 88.0, color=INK, width=0.65)
        sub_end_y = p.para(left_x, 96.5, subtitle, max_w=content_w, size=3.30, bold=True, color=INK, leading=1.25)
        desc_end_y = p.para(left_x, sub_end_y + 3.5, desc_body, max_w=content_w, size=2.28, color=SLATE, leading=1.35)

        box_top_y = max(152.0, desc_end_y + 8.0)
        p.rect(left_x, box_top_y, content_w, 38.0, fill=SUBTLE_HDR, stroke=TEAL_ACCENT, r=1.8, line_w=0.45)
        p.rect(left_x, box_top_y, content_w, 6.2, fill=BAND_HDR, stroke=TEAL_ACCENT, r=1.2, line_w=0.45)
        p.text(
            left_x + 3.5,
            box_top_y + 4.3,
            f"THE THREE PILLARS OF BRIDGES GRADE {grade_num} + 3D BLOCKS + THE STACK",
            size=1.95,
            bold=True,
            color=INK,
            max_w=content_w - 7.0,
        )
        pillars = [
            (
                "1. BRIDGES VISUAL MODELS",
                "Exact 1.1–8.4 Module Order",
                "Master Open Number Lines, Give & Take, Ratio Tables, Open Arrays, Fraction Bars & Line Plots.",
            ),
            (
                "2. 3D BLOCK STUDIOS",
                "Where Tactile Models Fit",
                "Model place value, fractions, factors & ratios with Place Value, Fraction, and Prime Factor blocks.",
            ),
            (
                "3. 4-LEVEL STACK CHECK",
                "Parenthesis-Free SC-6",
                "Verify every paper solution step-by-step on the distraction-free SC-6 4-register stack (T, Z, Y, X).",
            ),
        ]
        pw_card = (content_w - 11.0) / 3.0
        for p_idx, (p_hdr, p_sub, p_txt) in enumerate(pillars):
            px_c = left_x + 3.5 + p_idx * (pw_card + 2.0)
            py_c = box_top_y + 8.5
            p.rect(px_c, py_c, pw_card, 26.8, fill=WHITE, stroke=BORDER, r=1.0, line_w=0.30)
            p.text(px_c + 2.5, py_c + 4.8, p_hdr, size=1.50, bold=True, color=TEAL_ACCENT, max_w=pw_card - 5.0)
            p.text(px_c + 2.5, py_c + 9.4, p_sub, size=1.62, bold=True, color=INK, max_w=pw_card - 5.0)
            p.para(px_c + 2.5, py_c + 13.8, p_txt, max_w=pw_card - 5.0, size=1.55, color=SLATE, leading=1.20, max_lines=3)

        imprint_rule_y = p.h - 52.0
        p.line(left_x, imprint_rule_y, right_x, imprint_rule_y, color=BORDER, width=0.30)
        p.text(left_x, imprint_rule_y + 7.5, "StackCalc", size=3.8, bold=True, color=INK)
        p.text(left_x, imprint_rule_y + 13.0, "stackcalc.io", size=2.45, color=SLATE)
        p.text(left_x, imprint_rule_y + 18.0, "First Edition", size=2.45, color=SLATE)
        c.showPage()

        # =========================================================
        # PAGE ii (VERSO): SERIES FRONTISPIECE & COPYRIGHT COLOPHON
        # =========================================================
        p = CanvasPage(c, letter)
        p.text(left_x, 28.0, "BOOKS, BLOCKS & INSTRUMENTS IN THE STACKCALC LIBRARY", size=2.25, bold=True, mono=True, color=INK)
        p.line(left_x, 31.5, right_x, 31.5, color=INK, width=0.40)

        library_entries = [
            (
                "Bridges in Mathematics Section-by-Section Lab Series (Grades 3, 4 & 5 • 108 Pages Each)",
                "• Bridges in Math Grade 3 Lab: All 8 Units & 32 Modules (1.1–8.4) • 64 Practice A & B Sheets • 8 Quizzes • Worked Answer Keys\n"
                "• Bridges in Math Grade 4 Lab: All 8 Units & 32 Modules (1.1–8.4) • 64 Practice A & B Sheets • 8 Quizzes • Worked Answer Keys\n"
                "• Bridges in Math Grade 5 Lab: All 8 Units & 32 Modules (1.1–8.4) • 64 Practice A & B Sheets • 8 Quizzes • Worked Answer Keys",
            ),
            (
                "K–12 Concept-First Curriculum & Companion Trade Books (US Letter & 7\" × 10\" Print Editions)",
                "• Volume I & II — From Blocks to the Stack (Grades K–6 / SC-6) & Thinking in the Stack (Grades 7–12 & AP / SC-32)\n"
                "• Book 1 — Teaching with the Stack: Unified K–12 Master Teacher & Homeschool Guide, Lessons & Complete Answer Keys\n"
                "• Books 2A, 2B, 3, 4 & 5 — Early Elementary (K–2), Upper Elementary (3–5), Middle School (6–8), High School & Stack Speed",
            ),
            (
                "Three Published Physical Manipulative Block Studios & Four-Line Stack Calculators (stackcalc.io)",
                "• Place Value Studio: 6×2 Whole & Decimal Trays, Digit Blocks (0–9) & Stackable Gold [+1] Carry Tokens\n"
                "• Fraction Studio: 84.0 mm Proportional Fraction Towers (1 Whole to 1/12) & 12-Socket Comparator Lid\n"
                "• Prime Factor Studio: Logarithmic Prime Blocks (2, 3, 5, 7) & A1..A6 / B1..B5 Ratio Table & Tape Diagram Lid\n"
                "• StackCalc Calculators: SC-6 Elementary/Middle School Calculator & SC-32 Scientific Calculator (Distraction-Free Hardware)",
            ),
        ]
        ly = 37.5
        for lib_head, lib_body in library_entries:
            p.text(left_x, ly, lib_head, size=2.05, bold=True, color=INK, max_w=content_w)
            ly = p.para(left_x, ly + 4.2, lib_body, max_w=content_w, size=1.88, color=INK, leading=1.26) + 2.8

        p.line(left_x, 128.0, right_x, 128.0, color=INK, width=0.40)
        p.text(left_x, 134.5, "COPYRIGHT, CURRICULUM ALIGNMENT & OPEN-EDUCATION LICENSE", size=2.25, bold=True, mono=True, color=INK)

        unit_names_str = "; ".join(f"Unit {ch['num']}: {ch['title']}" for ch in chapters)
        colophon_blocks = [
            (
                f"BRIDGES IN MATH GRADE {grade_num} LAB: {subtitle}",
                "Copyright © 2026 by StackCalc (https://stackcalc.io). Some rights reserved. Published by StackCalc Learning Lab, San Francisco, California. First Edition (US Letter 8.50 × 11.00 in / 215.9 × 279.4 mm, 108 Pages).",
            ),
            (
                f"Exact Bridges in Mathematics Grade {grade_num} Unit & Module Alignment (1.1–8.4):",
                f"Covers all 8 Units and 32 Modules of Bridges in Mathematics® Grade {grade_num} in exact order ({unit_names_str}), aligned to Common Core State Standards (CCSS Grade {grade_num}), Texas TEKS, and Florida B.E.S.T.",
            ),
            (
                "Open-Education License (CC BY-NC-SA 4.0) & Perpetual Family/Classroom Reproduction Permission:",
                "Homeschool families, classroom teachers, math coaches, interventionists, and schools are expressly permitted to photocopy or print unlimited copies of all 64 Practice A & B worksheets and the 8 End-of-Unit Mastery Quizzes for non-commercial educational instruction.",
            ),
            (
                "Regulatory & Physical Safety Notice (Reese's Law / P.L. 117-171 / 16 CFR Part 1263 & ASTM F963):",
                "Physical calculator instruments that utilize coin or button cell batteries must maintain a captive, tool-secured battery compartment compliant with UL 4200A. 3D-printed manipulative blocks constitute small parts under 16 CFR Part 1501; adult supervision is required for children under 6 years of age.",
            ),
            (
                "Trademark Notice & Print Colophon:",
                "StackCalc, SC-32, and SC-6 are trademarks of StackCalc. Bridges in Mathematics® is a registered trademark of The Math Learning Center, which does not sponsor, authorize, or endorse this independent companion workbook. Typeset in Computer Modern Unicode (CMU Serif), SpaceMono, and STIX Math.",
            ),
        ]
        cy = 141.5
        for c_head, c_body in colophon_blocks:
            p.text(left_x, cy, c_head, size=1.95, bold=True, color=INK, max_w=content_w)
            cy = p.para(left_x, cy + 4.0, c_body, max_w=content_w, size=1.78, color=SLATE, leading=1.20) + 2.4

        p.line(margin, p.h - 12.2, margin + uw, p.h - 12.2, color=BORDER, width=0.25)
        p.text(margin, p.h - 8.2, f"THE STACKCALC LIBRARY  •  {doc_footer}", size=1.88, mono=True, color=MUTED)
        p.text(margin + uw, p.h - 8.2, "ii", size=2.1, bold=True, mono=True, color=INK, align="right")
        c.showPage()

        # =========================================================
        # PAGE iii (RECTO): TABLE OF CONTENTS
        # =========================================================
        p = CanvasPage(c, letter)
        p.text(
            margin,
            12.2,
            f"TABLE OF CONTENTS  •  COMPLETE BRIDGES GRADE {grade_num} UNIT, MODULE & ANSWER KEY DIRECTORY",
            size=1.95,
            bold=True,
            mono=True,
            color=TEAL_ACCENT,
        )
        p.text(margin, 18.2, f"Table of Contents — Bridges in Math Grade {grade_num} Lab", size=4.1, bold=True, color=INK, max_w=uw)
        p.line(margin, 21.5, margin + uw, 21.5, color=INK, width=0.45)

        p.rect(margin, 24.5, uw, 5.5, fill=BAND_HDR, stroke=INK, r=0.6, line_w=0.25)
        p.text(margin + 2.5, 28.3, f"Grade {grade_num} Unit / Section & Mathematical Topic", size=1.95, bold=True, color=INK)
        p.text(margin + 88.0, 28.3, "Modules & Quizzes", size=1.95, bold=True, color=INK)
        p.text(margin + 125.0, 28.3, "Hands-On Models & Focus", size=1.95, bold=True, color=INK)
        p.text(margin + uw - 2.5, 28.3, "Pages", size=1.95, bold=True, color=INK, align="right")

        toc_entries = [
            (f"Preface: How Bridges Grade {grade_num} + Blocks + Stack Work", f"Grade {grade_num} Guide", "Visual Models, 3 Block Studios & Stack", "p. iv"),
            ("Master 8-Unit & 32-Module Progress Index", "Modules 1.1–8.4", "Complete Module & Score Check-Off Directory", "p. 1"),
            ("100-Point Two-Method Scoring & SC-6 Check Guide", "Scoring Rules", "+10 (1 Way) vs. +20 (2 Ways) & Stack Check", "p. 2"),
        ]
        for ch in chapters:
            ch_num = ch["num"]
            secs = ch["sections"]
            u_start = 3 + (ch_num - 1) + (secs[0]["day_num"] - 1) * 2
            u_end = 3 + ch_num + (secs[-1]["day_num"] - 1) * 2 + 1
            sec_range = f"Sec {secs[0]['sec_num']}–{secs[-1]['sec_num']} + Quiz p.{82 + ch_num}"
            toc_entries.append((
                f"Unit {ch_num:02d}: {ch['title']}",
                sec_range,
                clean_bridges_manipulative_label(ch["kit_summary"]),
                f"pp. {u_start}–{u_end}",
            ))
        toc_entries.extend([
            (f"Appendix A: Grade {grade_num} Bridges Formulas & Benchmarks", "Units 1–8", "Formulas, Conversions & Visual Rules", "p. 75"),
            ("Appendix B: Complete SC-6 Keycap & Two-Dot Guide", "SC-6 Reference", "4-Level Stack (T, Z, Y, X) & Exact Fractions", "p. 76"),
            ("Appendix C: Hands-On Manipulative & Bridges Model Guide", "All 8 Units", "Modeling Bridges Concepts with the 3 Block Kits", "p. 77"),
            ("Appendix D: Mastery Certificate & Dot-Grid Scratchpad", "Certificate & Grid", "100-Point Mastery Certificate & Graph Workspace", "p. 78"),
            ("Appendix E: Student Self-Check Answer Key (Final Answers)", "All 640 Problems", "Quick Final Answers for All 64 Practice A & B Sheets", "pp. 79–82"),
            ("Appendix F: 8 End-of-Unit Mastery Quizzes (Units 1–8)", "80 Assessment Items", "1-Page Unscaffolded Summative Quiz per Unit", "pp. 83–90"),
            ("Appendix G: Quiz Answer Keys, Crosswalk & 3D Block Studios", "All 80 Quiz Keys", "Unit Quiz Keys, Standards & Official 3D Block Studios", "pp. 91–93"),
            ("Appendix H: Complete Worked-Setup & SC-6 Keystroke Guide", "All 640 Setups", "Unit-by-Unit Paper Setups, Answers & SC-6 Checks", "pp. 94–101"),
            ("Appendix I: Misconception Matrix, Roster & Extra Scratchpad", "Teacher & Student", "Diagnostic Matrix, Class Roster & 5 mm Dot Grid", "pp. 102–104"),
        ])

        ty = 30.2
        th = 11.4
        for idx, (c1, c2, c3, c4) in enumerate(toc_entries):
            bg = WHITE if idx % 2 == 0 else SUBTLE_HDR
            p.rect(margin, ty, uw, th, fill=bg, stroke=LIGHT_BORDER, line_w=0.18)
            p.text(margin + 2.5, ty + th * 0.60, c1, size=1.92, bold=True, color=INK, max_w=83.0)
            p.text(margin + 88.0, ty + th * 0.60, c2, size=1.82, color=SLATE, max_w=35.0)
            p.text(margin + 125.0, ty + th * 0.60, c3, size=1.78, color=TEAL_ACCENT, max_w=40.0)
            p.text(margin + uw - 2.5, ty + th * 0.60, c4, size=1.92, bold=True, mono=True, color=INK, align="right")
            ty += th

        p.line(margin, p.h - 12.2, margin + uw, p.h - 12.2, color=BORDER, width=0.25)
        p.text(margin, p.h - 8.2, f"THE STACKCALC LIBRARY  •  {doc_footer}", size=1.88, mono=True, color=MUTED)
        p.text(margin + uw, p.h - 8.2, "iii", size=2.1, bold=True, mono=True, color=INK, align="right")
        c.showPage()

        # =========================================================
        # PAGE iv (VERSO): PREFACE FOR BRIDGES FAMILIES & TEACHERS
        # =========================================================
        p = CanvasPage(c, letter)
        p.text(
            margin,
            12.2,
            f"PREFACE FOR GRADE {grade_num} STUDENTS, PARENTS & TEACHERS  •  BRIDGES MODELS + 3D BLOCKS + STACK CHECK",
            size=1.95,
            bold=True,
            mono=True,
            color=TEAL_ACCENT,
        )
        p.text(
            margin,
            18.2,
            f"Preface: How Bridges Grade {grade_num} Models + Physical Blocks + Stack Verification Work",
            size=3.65,
            bold=True,
            color=INK,
            max_w=uw,
        )
        p.line(margin, 21.5, margin + uw, 21.5, color=INK, width=0.45)

        p.rect(margin, 24.0, uw, 51.0, fill=WHITE, stroke=INK, r=1.0, line_w=0.28)
        p.rect(margin, 24.0, uw, 5.0, fill=BAND_HDR, stroke=INK, r=0.8, line_w=0.25)
        p.text(
            margin + 3.0,
            27.6,
            f"1. EXACT BRIDGES IN MATHEMATICS GRADE {grade_num} UNIT & MODULE SEQUENCE (SECTIONS 1.1–8.4)",
            size=1.88,
            bold=True,
            mono=True,
            color=INK,
        )
        p.para(
            margin + 3.5,
            32.8,
            f"This book is organized in the exact 8-Unit, 32-Module sequence of Bridges in Mathematics Grade {grade_num} (Units 1–8, Modules 1–4 per unit = Sections 1.1 through 8.4). Whenever your student is working on Unit u, Module m in class or at home, turn directly to Section u.m in this lab workbook!\n"
            f"Every module opens with a visual concept diagram and two worked examples solved in multiple Bridges ways, paired with our physical 3D Block Studios (Place Value Blocks, 84 mm Fraction Strips, and Prime Factor Towers) and verified step-by-step on the 4-line StackCalc SC-6 calculator:",
            max_w=uw - 7.0,
            size=1.95,
            color=INK,
            leading=1.20,
        )
        p.text(margin + 3.5, 60.2, "• Open Number Line Mode ([f][LINE] — 48 + 30 + 5 = 83):", size=1.95, bold=True, color=INK)
        p.draw_keycap_sequence(["f", "LINE", "48", "ENTER", "30", "+", "5", "+"], margin + 98.0, 56.6, max_w=86.0, h=4.5, gap=0.9)
        p.text(margin + 3.5, 67.6, "• Two-Dot Fractions & Simplify ([.]n[.]d & [g][SIMP]):", size=1.95, bold=True, color=INK)
        p.draw_keycap_sequence([".", "1", ".", "4", "ENTER", ".", "2", ".", "4", "+", "g", "SIMP"], margin + 98.0, 64.0, max_w=86.0, h=4.5, gap=0.9)

        p.rect(margin, 77.5, uw, 30.5, fill=WHITE, stroke=LIGHT_BORDER, r=1.0, line_w=0.22)
        showcase = [
            ("place_value_regrouping.png", "Place Value Blocks"),
            ("prime_studio_commutativity.png", "Prime Factor Blocks"),
            ("prime_lcm_gcd_venn.png", "Ratio Table & Tape Lid"),
            ("fraction_studio_common_denominator.png", "84 mm Fraction Strips"),
            ("fraction_studio_twin_comparator.png", "Fraction Comparator"),
        ]
        sw_w = (uw - 10.0) / 5.0
        for idx, (png_name, cap) in enumerate(showcase):
            sx = margin + 3.0 + idx * (sw_w + 1.0)
            p.rect(sx, 79.2, sw_w, 21.0, fill=SUBTLE_HDR, stroke=LIGHT_BORDER, r=0.7, line_w=0.18)
            p.image(ASSETS_MANUALS_DIR / png_name, sx + 1.2, 80.0, sw_w - 2.4, 19.2)
            p.text(sx + sw_w / 2.0, 104.8, cap, size=1.70, bold=True, color=INK, align="center", max_w=sw_w - 1.0)

        p.rect(margin, 110.5, uw, 43.0, fill=M2_BG, stroke=TEAL_ACCENT, r=1.0, line_w=0.28)
        p.rect(margin, 110.5, uw, 5.0, fill=BAND_HDR, stroke=INK, r=0.8, line_w=0.25)
        p.text(
            margin + 3.0,
            114.1,
            "2. WHAT IS INSIDE EVERY UNIT: STORY OPENER, PRACTICE A & B, QUIZZES & WORKED ANSWER KEYS",
            size=1.88,
            bold=True,
            mono=True,
            color=INK,
        )
        loop_bullets = [
            "• 8 Illustrated Unit Story Introductions: Each unit opens with a 1-page relatable classroom or real-life story and a module-by-module SC-6 check directory.",
            "• 64 Practice A & B Worksheets (640 Problems): Every module (1.1–8.4) has a 10-problem Practice A (Visual Models) sheet AND a 10-problem Practice B (Real-Life Applications) sheet.",
            "• Two Ways = Double Points (+20): Solve any 5 problems on a sheet using 2 Bridges Ways (+20 pts each) or all 10 in 1 Way (+10 pts each) to earn 100 Points!",
            "• Complete Back-of-Book Answer Keys & Worked Setups: Check quick answers in Appendix E (pp. 79–82), take the 8 Unit Quizzes in Appendix F (pp. 83–90), and study full worked setups + SC-6 keystrokes in Appendix H (pp. 94–101)!",
        ]
        lby = 119.5
        for lb in loop_bullets:
            lby = p.para(margin + 3.5, lby, lb, max_w=uw - 7.0, size=1.88, color=INK, leading=1.18, max_lines=2) + 1.5

        p.rect(margin, 156.0, uw, 68.0, fill=WHITE, stroke=INK, r=1.0, line_w=0.28)
        p.rect(margin, 156.0, uw, 5.0, fill=BAND_HDR, stroke=INK, r=0.8, line_w=0.25)
        p.text(
            margin + 3.0,
            159.6,
            f"3. COMPLETE 8-UNIT ROADMAP FOR BRIDGES GRADE {grade_num} (UNITS 1–8 • MODULES 1.1–8.4)",
            size=1.90,
            bold=True,
            mono=True,
            color=INK,
        )

        u14_summary = "  •  ".join(f"U{ch['num']}: {ch['title']} (1.{ch['num']}–{ch['num']}.4)" for ch in chapters[:4])
        u58_summary = "  •  ".join(f"U{ch['num']}: {ch['title']} ({ch['num']}.1–{ch['num']}.4)" for ch in chapters[4:])
        channels = [
            (
                f"FIRST HALF OF GRADE {grade_num} — UNITS 1 TO 4 (MODULES 1.1–4.4 • PP. 3–38)",
                "; ".join(f"Unit {ch['num']}: {ch['title']} ({ch['subtitle']})" for ch in chapters[:4]),
                TEAL_ACCENT,
            ),
            (
                f"SECOND HALF OF GRADE {grade_num} — UNITS 5 TO 8 (MODULES 5.1–8.4 • PP. 39–74)",
                "; ".join(f"Unit {ch['num']}: {ch['title']} ({ch['subtitle']})" for ch in chapters[4:]),
                INK,
            ),
            (
                "TWO COMPLETE BACK-OF-BOOK ANSWER KEY SECTIONS (APPENDICES E, G & H ON PP. 79–101)",
                "Appendix E (pp. 79–82) gives rapid Student Self-Check final answers; Appendix G (p. 91) gives all 80 Unit Quiz answers; Appendix H (pp. 94–101) provides 8 full pages of worked paper setups and SC-6 check keystrokes for all 640 problems!",
                TEAL_ACCENT,
            ),
            (
                "THREE PHYSICAL 3D BLOCK STUDIOS & DEDICATED SC-6 BRIDGES MODES",
                "Built-in SC-6 Bridges Modes: [f][LINE] Open Number Line, [▦] 10-Frame Mode, [g][COUNT] Number Rack, [g][a:b] Ratio Table, [f][RECT] & [f][PRISM] Array & Volume, [.]n[.]d + [g][SIMP] + [g][/c] + [f][d/c] + [FDISP] Fractions, [PRIME] + [g][FACT] + [f][C.FAC] + [GCF] + [f][LCM] Primes & Venn, [g][REP], [g][÷R], [NUM], [g][RND] & [≠]/[f][>]/[g][<]!",
                INK,
            ),
        ]
        chy = 162.5
        for ch_head, ch_body, ch_col in channels:
            p.rect(margin + 3.0, chy, uw - 6.0, 14.0, fill=SUBTLE_HDR, stroke=LIGHT_BORDER, r=0.7, line_w=0.18)
            p.text(margin + 5.0, chy + 3.8, ch_head, size=1.80, bold=True, mono=True, color=ch_col, max_w=uw - 10.0)
            p.para(margin + 5.0, chy + 7.4, ch_body, max_w=uw - 10.0, size=1.70, color=INK, leading=1.14, max_lines=2)
            chy += 15.0

        p.rect(margin, 226.5, uw, 34.5, fill=SUBTLE_HDR, stroke=BORDER, r=1.0, line_w=0.25)
        p.text(
            margin + 3.5,
            231.0,
            "4. HOW ONE BLOCK KIT & SELF-CHECK STATION WORK IN A 30-STUDENT BRIDGES CLASSROOM",
            size=1.92,
            bold=True,
            mono=True,
            color=TEAL_ACCENT,
        )
        pacing_notes = [
            "• 'Build It or Sketch It' Flexibility: Use 1 block set under your document camera or at a 4-student Bridges Work Place station while classmates sketch on the matching paper graphic organizers inside each problem card.",
            "• Physical Constraints Prevent Classic Errors: Moving an existing [2] block between towers proves why you must halve 16 when you double 35; empty decimal sockets require a [0] placeholder; 1 Whole unbundles into b/b, never 10.",
            "• Paper First, Self-Check Second: Students solve by hand first, then verify at the SC-6 or free web simulator (https://stackcalc.io). All 8 End-of-Unit Quizzes (pp. 83–90) use pencil and paper only!",
        ]
        py_n = 235.8
        for p_line in pacing_notes:
            py_n = p.para(margin + 3.5, py_n, p_line, max_w=uw - 7.0, size=1.70, color=INK, leading=1.15, max_lines=2)
            py_n += 1.2

        p.line(margin, p.h - 12.2, margin + uw, p.h - 12.2, color=BORDER, width=0.25)
        p.text(margin, p.h - 8.2, f"THE STACKCALC LIBRARY  •  {doc_footer}", size=1.88, mono=True, color=MUTED)
        p.text(margin + uw, p.h - 8.2, "iv", size=2.1, bold=True, mono=True, color=INK, align="right")
        c.showPage()

    return _draw_front_matter


def make_index_page_drawer(grade_num: Any, clean_titles: Dict[str, str]):
    meta = GRADE_BOOK_META[grade_num]
    grade_num = "3–5" if grade_num == 35 else grade_num
    unit_methods_summary = meta["unit_methods_summary"]

    def _draw_index_page(p: Any, chapters: List[Dict[str, Any]]) -> None:
        INK = bi_wb.INK
        SLATE = bi_wb.SLATE
        MUTED = bi_wb.MUTED
        BORDER = bi_wb.BORDER
        LIGHT_BORDER = bi_wb.LIGHT_BORDER
        SUBTLE_HDR = bi_wb.SUBTLE_HDR
        BAND_HDR = bi_wb.BAND_HDR
        WHITE = bi_wb.WHITE
        TEAL_ACCENT = bi_wb.TEAL_ACCENT
        ASSETS_MANUALS_DIR = bi_wb.ASSETS_MANUALS_DIR

        margin = 12.0
        uw = p.w - 2 * margin

        p.text(
            margin,
            14.0,
            f"STACKCALC LEARNING LAB  •  BRIDGES IN MATHEMATICS GRADE {grade_num} WORKBOOK (8 UNITS • 32 MODULES • 64 WORKSHEETS)",
            size=2.30,
            bold=True,
            mono=True,
            color=TEAL_ACCENT,
        )
        p.text(margin, 21.8, f"Bridges in Math (Grade {grade_num}) Lab: Master Module Index", size=5.0, bold=True, color=INK)
        p.text(
            margin,
            27.2,
            "All 32 Official Modules (1.1–8.4) × 2 Practice Sheets (Practice A & B) • Complete Answer Keys & Worked Setups on pp. 79–101",
            size=2.40,
            color=SLATE,
        )
        p.line(margin, 29.8, margin + uw, 29.8, color=INK, width=0.5)

        cw = (uw - 6.0) / 3.0
        cards = [
            (
                f"1. EXACT GRADE {grade_num} MODULE ORDER",
                f"Covers every unit (Units 1–8) and every module (Modules 1–4 = Sections 1.1–8.4) in the exact sequence of Bridges in Mathematics Grade {grade_num}.",
            ),
            (
                "2. TWO WAYS = DOUBLE POINTS (+20)",
                "Every Worked Example models multiple Bridges ways to solve on paper: Way 1 (+10 pts) and Way 2 (+20 pts DOUBLE), reinforced by 3D blocks and SC-6 check.",
            ),
            (
                "3. WORKED KEYS IN THE BACK",
                "Quick self-check answers are in Appendix E (pp. 79–82), 8 Unit Quizzes are in Appendix F (pp. 83–90), and full worked setups are in Appendix H (pp. 94–101)!",
            ),
        ]
        for i, (ctitle, cbody) in enumerate(cards):
            cx = margin + i * (cw + 3.0)
            p.rect(cx, 32.2, cw, 25.2, fill=WHITE, stroke=INK, r=1.2, line_w=0.3)
            p.rect(cx, 32.2, cw, 5.4, fill=BAND_HDR, stroke=INK, r=0.8, line_w=0.25)
            p.text(cx + 2.5, 35.9, ctitle, size=1.90, bold=True, mono=True, color=INK)
            if i == 1:
                p.draw_tutorial_keycap(cx + cw - 6.2, 32.8, w=4.6, h=4.0)
            p.para(cx + 2.5, 40.8, cbody, max_w=cw - 5.0, size=2.12, color=INK, leading=1.22)

        p.rect(margin, 59.8, uw, 30.8, fill=SUBTLE_HDR, stroke=BORDER, r=1.2, line_w=0.25)
        p.text(
            margin + 3.0,
            64.0,
            f"HANDS-ON 3D BLOCK STUDIOS REINFORCE BRIDGES GRADE {grade_num} VISUAL MODELS & TWO-WAY MASTERY (+10 / +20)",
            size=2.05,
            bold=True,
            mono=True,
            color=INK,
        )
        p.draw_tutorial_keycap(margin + uw - 7.6, 60.6, w=4.6, h=4.0)
        showcase = [
            ("place_value_regrouping.png", "Place Value Regrouping"),
            ("prime_studio_commutativity.png", "Prime Factor Blocks"),
            ("prime_lcm_gcd_venn.png", "Ratio Table & Tape Lid"),
            ("fraction_studio_common_denominator.png", "Fraction Strips"),
            ("fraction_studio_twin_comparator.png", "Fraction Comparator"),
        ]
        sw_w = (uw - 10.0) / 5.0
        for idx, (png_name, cap) in enumerate(showcase):
            sx = margin + 2.0 + idx * sw_w
            p.rect(sx + 1.0, 65.8, sw_w - 2.0, 19.2, fill=WHITE, stroke=LIGHT_BORDER, r=0.8, line_w=0.2)
            p.image(ASSETS_MANUALS_DIR / png_name, sx + 2.0, 66.6, sw_w - 4.0, 17.6)
            p.text(sx + sw_w / 2.0, 88.4, cap, size=1.90, bold=True, color=SLATE, align="center")

        ty = 93.6
        p.rect(margin, ty, uw, 6.0, fill=BAND_HDR, stroke=INK, line_w=0.3)
        p.text(margin + 2.5, ty + 4.1, f"GRADE {grade_num} BRIDGES UNIT & BLOCK STUDIO", size=2.05, bold=True, mono=True, color=INK)
        p.text(margin + 71.5, ty + 4.1, "MODULES 1–4 & WORKSHEETS (PRACTICE A & B)", size=2.05, bold=True, mono=True, color=INK)
        p.text(margin + 143.5, ty + 4.1, "BRIDGES MODELS & SC-6 MODES", size=2.0, bold=True, mono=True, color=INK)

        row_h = 20.25
        unit_sc6_modes_map = meta.get("unit_sc6_modes", {})
        for idx, ch in enumerate(chapters):
            ry = ty + 6.0 + idx * row_h
            bg = WHITE if idx % 2 == 0 else SUBTLE_HDR
            p.rect(margin, ry, uw, row_h, fill=bg, stroke=LIGHT_BORDER, line_w=0.2)
            p.line(margin + 70.0, ry, margin + 70.0, ry + row_h, color=LIGHT_BORDER, width=0.2)
            p.line(margin + 142.0, ry, margin + 142.0, ry + row_h, color=LIGHT_BORDER, width=0.2)

            unit_story_pg = 3 + (ch["num"] - 1) + (ch["sections"][0]["day_num"] - 1) * 2
            clean_tools = clean_bridges_manipulative_label(ch["kit_summary"])
            p.text(margin + 2.2, ry + 5.2, f"Unit {ch['num']} (p.{unit_story_pg}): {ch['title']}", size=2.22, bold=True, color=INK, max_w=66.0)
            b_book_lbl = clean_bridges_manipulative_label(ch["big_ideas_book"])
            if clean_tools.lower() not in b_book_lbl.lower():
                b_book_lbl = f"{b_book_lbl} • {clean_tools}"
            p.para(margin + 2.2, ry + 9.2, b_book_lbl, max_w=66.0, size=1.92, color=SLATE, max_lines=2)

            for li, s in enumerate(ch["sections"]):
                pg_a = 3 + ch["num"] + (s["day_num"] - 1) * 2
                pg_b = pg_a + 1
                stitle = clean_titles.get(s["sec_num"], s["title"])
                sl = f"[ ] Sec {s['sec_num']} (pp.{pg_a}-{pg_b}): {stitle}"
                p.text(margin + 71.5, ry + 4.2 + li * 4.1, sl, size=1.88, color=INK, max_w=69.0)

            m_sum = clean_bridges_manipulative_label(unit_methods_summary.get(ch["num"], ""))
            p.text(margin + 143.5, ry + 5.8, m_sum, size=1.88, bold=True, color=INK, max_w=46.0)
            sc6_short = unit_sc6_modes_map.get(ch["num"], (f"Blocks: {clean_tools.split('&')[0].strip()}", [], ""))[0]
            p.text(margin + 143.5, ry + 11.2, f"SC-6: {sc6_short}", size=1.74, bold=True, mono=True, color=SLATE, max_w=46.0)
            p.text(
                margin + 143.5,
                ry + 16.5,
                f"[ ] 8 Sheets + Quiz (p.{82 + ch['num']}) + Key (p.{93 + ch['num']})",
                size=1.78,
                bold=True,
                color=TEAL_ACCENT,
                max_w=46.0,
            )

        p.text(
            margin,
            p.h - 8.2,
            f"StackCalc Learning Systems  •  Bridges in Mathematics Grade {grade_num} Lab (64 Worksheets • Keys pp.79–82 & 94–101 • 8 Quizzes pp.83–90)",
            size=1.88,
            mono=True,
            color=MUTED,
            max_w=uw - 28.0,
        )
        p.text(margin + uw, p.h - 8.2, "Page 1 of 104", size=2.0, bold=True, mono=True, color=INK, align="right")

    return _draw_index_page


def draw_bridges_back_matter(
    c: canvas.Canvas,
    grade_num: int,
    dataset: Dict[str, Any],
    chapters: List[Dict[str, Any]],
    start_page: int,
    total_pages: int,
) -> None:
    """
    Renders Pages 75–104 (30 Back-Matter Pages) for each 108-page Bridges Grade 3, 4, or 5 book:
      - p. 75: Appendix A — Grade-Specific Bridges Math Formulas, Visual Models & Conversions
      - p. 76: Appendix B — SC-6 Keycap Directory & 4-Register Stack Guide
      - p. 77: Appendix C — Hands-On Manipulative Models & Bridges Visual Tools Guide
      - p. 78: Appendix D — Official 100-Point Mastery Certificate & Dot-Grid Scratchpad
      - pp. 79–82: Appendix E — Compact Student Self-Check Answer Key (Units 1–8, 2 Units/Page, 640 Problems)
      - pp. 83–90: Appendix F — 8 End-of-Unit Mastery Quizzes (Units 1–8, 1 Page/Unit, 80 Items)
      - pp. 91–93: Appendix G — All 80 Unit Quiz Answers, Standards Crosswalk & Official 3D Block Studios
      - pp. 94–101: Appendix H — Complete 8-Unit Worked-Setup & SC-6 Keystroke Solution Guide (All 640 Problems)
      - pp. 102–104: Appendix I — 8-Unit Diagnostic Misconception Matrix, Class Mastery Roster & Extra 5 mm Dot-Grid Scratchpad
    """
    CanvasPage = bi_wb.CanvasPage
    INK = bi_wb.INK
    SLATE = bi_wb.SLATE
    MUTED = bi_wb.MUTED
    BORDER = bi_wb.BORDER
    LIGHT_BORDER = bi_wb.LIGHT_BORDER
    SUBTLE_HDR = bi_wb.SUBTLE_HDR
    BAND_HDR = bi_wb.BAND_HDR
    M2_BG = bi_wb.M2_BG
    WHITE = bi_wb.WHITE
    TEAL_ACCENT = bi_wb.TEAL_ACCENT
    ASSETS_MANUALS_DIR = bi_wb.ASSETS_MANUALS_DIR
    SHEET_B_PROBLEMS = dataset["SHEET_B_PROBLEMS"]
    UNIT_QUIZZES_DATA = dataset["UNIT_QUIZZES_DATA"]
    clean_titles = dataset["CLEAN_TITLES"]
    meta = GRADE_BOOK_META[grade_num]
    grade_num = "3–5" if grade_num == 35 else grade_num

    margin = 13.0
    uw = (letter[0] / mm) - 2 * margin

    # ---------------------------------------------------------
    # APPENDIX A (Page 75): Grade-Specific Bridges Math Formulas, Models & Conversions
    # ---------------------------------------------------------
    p = CanvasPage(c, letter)
    p.text(
        margin,
        12.0,
        f"REFERENCE APPENDIX A  •  BRIDGES GRADE {grade_num} VISUAL MODELS, FORMULAS & CONVERSIONS",
        size=2.0,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
    )
    p.text(
        margin,
        18.0,
        f"Appendix A: Bridges in Math Grade {grade_num} Formulas & Reference Sheet (Units 1–8)",
        size=3.9,
        bold=True,
        color=INK,
        max_w=uw,
    )
    p.line(margin, 21.2, margin + uw, 21.2, color=INK, width=0.45)

    fy = 24.5
    for f_title, f_lines in meta["formulas"]:
        box_h = 56.0 if len(f_lines) == 3 else 46.0
        p.rect(margin, fy, uw, box_h, fill=WHITE, stroke=INK, r=0.9, line_w=0.25)
        p.rect(margin, fy, uw, 5.2, fill=BAND_HDR, stroke=INK, r=0.7, line_w=0.25)
        p.text(margin + 2.8, fy + 3.6, f_title, size=1.95, bold=True, mono=True, color=INK)
        ly = fy + 10.5
        for fl in f_lines:
            ly = p.para(margin + 3.2, ly, fl, max_w=uw - 6.4, size=2.12, color=INK, leading=1.30, max_lines=3)
            ly += 3.0
        fy += box_h + 3.8

    p.text(
        margin,
        p.h - 8.2,
        f"StackCalc SC-6 Bridges Grade {grade_num} Lab  •  Appendix A: Formulas, Visual Models & Conversions",
        size=1.88,
        mono=True,
        color=MUTED,
    )
    p.text(margin + uw, p.h - 8.2, f"Page {start_page} of {total_pages}", size=1.88, bold=True, mono=True, color=INK, align="right")
    c.showPage()

    # ---------------------------------------------------------
    # APPENDIX B (Page 76): SC-6 Elementary Calculator & 4-Stack Reference
    # ---------------------------------------------------------
    p = CanvasPage(c, letter)
    p.text(margin, 12.0, "REFERENCE APPENDIX B  •  SC-6 ELEMENTARY CALCULATOR & 4-STACK DIRECTORY", size=2.0, bold=True, mono=True, color=TEAL_ACCENT)
    p.text(margin, 18.0, "Appendix B: SC-6 Keycap Directory & 4-Register Stack Guide", size=3.9, bold=True, color=INK, max_w=uw)
    p.line(margin, 21.2, margin + uw, 21.2, color=INK, width=0.45)

    p.rect(margin, 24.0, uw, 28.0, fill=M2_BG, stroke=TEAL_ACCENT, r=1.0, line_w=0.28)
    p.text(margin + 3.0, 29.0, "THE 4-FLOOR NUMBER ELEVATOR (REGISTERS T, Z, Y, X) — ZERO PARENTHESES NEEDED", size=2.1, bold=True, mono=True, color=TEAL_ACCENT)
    p.text(margin + 3.0, 34.5, "• Floor 1 (Register X — Bottom Line): Shows the number you are typing right now, or the answer to the operation you just pressed.", size=1.88, color=INK, max_w=uw - 6.0)
    p.text(margin + 3.0, 39.8, "• Floor 2 (Register Y — Upper Line): Holds your first number after you press [ENTER]. Pressing [+], [-], [×], or [÷] combines Y with X.", size=1.88, color=INK, max_w=uw - 6.0)
    p.text(margin + 3.0, 45.1, "• Floors 3 & 4 (Registers Z & T): Hold extra partial products or jumps during multi-step Bridges problems!", size=1.88, bold=True, color=INK, max_w=uw - 6.0)

    p.rect(margin, 55.0, uw, 5.0, fill=BAND_HDR, stroke=INK, r=0.7, line_w=0.25)
    p.text(margin + 2.5, 58.4, "KEYCAP / SHIFT", size=1.75, bold=True, mono=True, color=INK)
    p.text(margin + 36.0, 58.4, "FUNCTION NAME", size=1.75, bold=True, mono=True, color=INK)
    p.text(margin + 82.0, 58.4, "EXAMPLE KEYSTROKES", size=1.75, bold=True, mono=True, color=INK)
    p.text(margin + 136.0, 58.4, "HOW IT VERIFIES BRIDGES MODELS", size=1.75, bold=True, mono=True, color=INK)

    sc6_keys_dir = [
        ("[f] [LINE]", "Open Number Line Mode", ["f", "LINE", "48", "ENTER", "30", "+", "5", "+"], "Animates jumps right (+) and left (-) along an Open or Double Number Line."),
        ("[▦] (10-Frame)", "10-Frame Visual Mode", ["▦", "8", "ENTER", "7", "+"], "Displays pair-wise 10-frames for Make-Ten and Doubles (and toggles table in Ratio Mode)."),
        ("[NUM] / [f][10ˣ]", "Whole-Number & 10ˣ", ["NUM", "4", "ENTER", "6", "×", "1", "f", "10ˣ", "×"], "Toggles Whole-Number integer mode [NUM] and multiplies by powers of 10 [f][10ˣ]."),
        ("[g][RND] / [f][IP]", "Rounding & Int/Frac Split", ["3.748", "g", "FIX", "2", "g", "RND"], "Rounds decimals to n places ([g][FIX] n [g][RND]); [f][IP] & [g][FP] split whole/frac; [f][$]."),
        ("[≠] / [f][>] / [g][<]", "Equality & Compare Mode", ["345", "ENTER", "200", "ENTER", "145", "+", "≠"], "Tests Y ≠ X (flashes NO when Give & Take sides are equal!); [f][>] & [g][<] compare."),
        ("[g][REP] / [g][COUNT]", "Loops & Skip-Counting", ["6", "ENTER", "g", "REP", "g", "COUNT"], "Repeats equal groups for Loops & Groups and steps through skip-count multiples."),
        ("[f][RECT] / [f][PRISM]", "Open Array & 3D Volume", ["12", "ENTER", "8", "f", "RECT"], "Computes Open Array Perimeter (Y) & Area (X); [f][PRISM] finds 3D layer volume."),
        ("[g] [÷R]", "Quotient & Remainder", ["475", "ENTER", "16", "g", "÷R"], "Divides Y by X, placing Remainder in Y (11) and whole Quotient in X (29)."),
        ("[g][FACT] / [f][C.FAC]", "Prime Tower & Factors", ["24", "g", "FACT", "f", "C.FAC"], "Decomposes into prime tower (2³×3¹), lists factor pairs [f][C.FAC]; [PRIME] tests primality."),
        ("[x²] / [f][√x]", "Square Array Mode", ["6", "x²", "f", "√x"], "Squares side s for a square array (36) or extracts side length √x from area."),
        ("[GCF] / [f][LCM]", "Venn GCF & LCM Mode", ["12", "ENTER", "18", "GCF", "f", "LCM"], "Finds Greatest Common Factor (6) and Least Common Multiple (36) for Venn/LCD."),
        ("[g] [a:b]", "Ratio Table Mode", ["1", "ENTER", "5", "g", "a:b"], "Builds and simplifies proportional Ratio Tables and tape-diagram comparisons."),
        ("[.]n[.]d / [g][SIMP]", "Two-Dot Fraction & Simp", [".", "4", ".", "6", "g", "SIMP"], "Enters fraction a/b or mixed w[.]n[.]d; [g][SIMP] simplifies step-by-step."),
        ("[g][/c] / [f][d/c] / [FDISP]", "LCD, Mixed & Dec/Frac", ["4", ".", "1", ".", "4", "f", "d/c", "12", "g", "/c"], "Converts to common denominator [g][/c], toggles improper<->mixed [f][d/c], cycles [FDISP]."),
    ]
    ky = 60.0
    kh = 14.2
    for idx, (k_lbl, k_name, k_seq, k_desc) in enumerate(sc6_keys_dir):
        p.rect(margin, ky, uw, kh, fill=WHITE if idx % 2 == 0 else SUBTLE_HDR, stroke=LIGHT_BORDER, line_w=0.18)
        p.text(margin + 2.0, ky + 8.2, k_lbl, size=1.82, bold=True, mono=True, color=TEAL_ACCENT, max_w=32.0)
        p.text(margin + 36.0, ky + 8.2, k_name, size=1.80, bold=True, color=INK, max_w=44.0)
        p.draw_keycap_sequence(k_seq, margin + 82.0, ky + 4.2, max_w=51.0, h=2.85, gap=0.4)
        p.para(margin + 136.0, ky + 4.4, k_desc, max_w=uw - 138.0, size=1.65, color=INK, leading=1.15, max_lines=3)
        ky += kh

    p.text(margin, p.h - 8.2, f"StackCalc SC-6 Bridges Grade {grade_num} Lab  •  Appendix B: SC-6 Keycap & 4-Stack Reference", size=1.88, mono=True, color=MUTED)
    p.text(margin + uw, p.h - 8.2, f"Page {start_page + 1} of {total_pages}", size=1.88, bold=True, mono=True, color=INK, align="right")
    c.showPage()

    # ---------------------------------------------------------
    # APPENDIX C (Page 77): Hands-On Manipulative Models & Bridges Visual Tools Guide
    # ---------------------------------------------------------
    p = CanvasPage(c, letter)
    p.text(margin, 12.0, "REFERENCE APPENDIX C  •  HANDS-ON MANIPULATIVE MODELS & BRIDGES VISUAL TOOLS", size=2.0, bold=True, mono=True, color=TEAL_ACCENT)
    p.text(margin, 18.0, f"Appendix C: Hands-On 3D Block Studios for Bridges Grade {grade_num}", size=3.9, bold=True, color=INK, max_w=uw)
    p.line(margin, 21.2, margin + uw, 21.2, color=INK, width=0.45)

    p.rect(margin, 24.0, uw, 5.2, fill=BAND_HDR, stroke=INK, r=0.7, line_w=0.25)
    p.text(margin + 2.5, 27.6, "UNIT & BRIDGES TOPIC", size=1.75, bold=True, mono=True, color=INK)
    p.text(margin + 64.0, 27.6, "3D BLOCK STUDIO", size=1.75, bold=True, mono=True, color=INK)
    p.text(margin + 104.0, 27.6, "HOW TO MODEL THE UNIT'S BRIDGES CONCEPTS WITH BLOCKS", size=1.75, bold=True, mono=True, color=INK)

    gy = 29.2
    gh = 24.2
    for idx, ch in enumerate(chapters):
        clean_tools = clean_bridges_manipulative_label(ch["kit_summary"])
        triad_blocks = dataset["UNIT_COACH_TRIAD"][ch["num"]]["blocks"]
        p.rect(margin, gy, uw, gh, fill=WHITE if idx % 2 == 0 else SUBTLE_HDR, stroke=LIGHT_BORDER, line_w=0.18)
        p.para(margin + 2.2, gy + 6.0, f"Unit {ch['num']}: {ch['title']}", max_w=59.0, size=1.88, bold=True, color=INK, leading=1.18, max_lines=2)
        p.text(margin + 2.2, gy + 17.5, f"Modules {ch['num']}.1–{ch['num']}.4", size=1.68, mono=True, color=SLATE, max_w=59.0)
        p.para(margin + 64.0, gy + 6.0, clean_tools, max_w=37.0, size=1.80, bold=True, color=TEAL_ACCENT, leading=1.18, max_lines=3)
        p.para(margin + 104.0, gy + 5.5, triad_blocks, max_w=uw - 106.5, size=1.85, color=INK, leading=1.20, max_lines=4)
        gy += gh

    p.rect(margin, 227.5, uw, 34.0, fill=M2_BG, stroke=TEAL_ACCENT, r=1.0, line_w=0.28)
    p.text(margin + 3.0, 232.8, "COMPANION RESOURCES & OPEN CURRICULUM LIBRARY", size=2.0, bold=True, mono=True, color=TEAL_ACCENT)
    p.text(margin + 3.0, 238.5, "• Print & Digital Workbooks + Unified Teacher's Guide (The StackCalc Library): https://stackcalc.io/curriculum/", size=1.85, bold=True, color=INK)
    p.text(margin + 3.0, 244.0, "• Illustrated Companion Book — From Blocks to the Stack (Amazon): https://link.amazon/B0f5cP0Ur", size=1.85, color=INK)
    p.text(margin + 3.0, 249.5, "• Classroom Manipulative Sets & Hardware: https://stackcalcmath.etsy.com  |  https://stackcalc.io", size=1.85, color=INK)
    p.text(margin + 3.0, 255.0, f"• Bridges in Mathematics Series: Grade 3 Lab, Grade 4 Lab & Grade 5 Lab (All 8 Units & 32 Modules per Grade).", size=1.85, color=INK)

    p.text(margin, p.h - 8.2, f"StackCalc SC-6 Bridges Grade {grade_num} Lab  •  Appendix C: Hands-On Manipulative Models Guide", size=1.88, mono=True, color=MUTED)
    p.text(margin + uw, p.h - 8.2, f"Page {start_page + 2} of {total_pages}", size=1.88, bold=True, mono=True, color=INK, align="right")
    c.showPage()

    # ---------------------------------------------------------
    # APPENDIX D (Page 78): Official 100-Point Mastery Certificate & Dot-Grid Scratchpad
    # ---------------------------------------------------------
    p = CanvasPage(c, letter)
    p.text(margin, 12.0, "REFERENCE APPENDIX D  •  CERTIFICATE OF MASTERY & DOT-GRID WORKSPACE", size=2.0, bold=True, mono=True, color=TEAL_ACCENT)
    p.text(margin, 18.0, f"Appendix D: Grade {grade_num} Mastery Certificate & Graph Scratchpad", size=3.9, bold=True, color=INK, max_w=uw)
    p.line(margin, 21.2, margin + uw, 21.2, color=INK, width=0.45)

    cert_y = 25.0
    cert_h = 102.0
    p.rect(margin, cert_y, uw, cert_h, fill=SUBTLE_HDR, stroke=INK, r=2.0, line_w=0.45)
    p.rect(margin + 3.0, cert_y + 3.0, uw - 6.0, cert_h - 6.0, fill=WHITE, stroke=TEAL_ACCENT, r=1.5, line_w=0.3)
    p.text(margin + uw / 2.0, cert_y + 14.0, f"STACKCALC LEARNING LAB  •  BRIDGES IN MATHEMATICS GRADE {grade_num} LAB", size=2.1, bold=True, mono=True, color=TEAL_ACCENT, align="center")
    p.text(margin + uw / 2.0, cert_y + 24.5, "CERTIFICATE OF TWO-METHOD MATHEMATICAL MASTERY", size=4.6, bold=True, color=INK, align="center")
    p.text(margin + uw / 2.0, cert_y + 35.5, "This certifies that: __________________________________________________", size=2.65, bold=True, color=INK, align="center", max_w=uw - 18.0)
    p.para(
        margin + 12.0,
        cert_y + 43.0,
        f"has successfully completed all 8 Units and 32 Modules (Sections 1.1–8.4) of the Bridges in Mathematics Grade {grade_num} Lab—solving problems on paper using multiple Bridges visual models (+10 Single-Method & +20 Two-Method Mastery), building with 3D Block Studios, and verifying work on the 4-register StackCalc SC-6 calculator.",
        max_w=uw - 24.0,
        size=2.12,
        color=SLATE,
        leading=1.25,
    )
    u_line_1 = "     ".join(f"[ ] Unit {u_i}" for u_i in range(1, 5))
    u_line_2 = "     ".join(f"[ ] Unit {u_i}" for u_i in range(5, 9))
    p.text(margin + uw / 2.0, cert_y + 68.0, u_line_1, size=2.2, bold=True, mono=True, color=TEAL_ACCENT, align="center")
    p.text(margin + uw / 2.0, cert_y + 75.0, u_line_2, size=2.2, bold=True, mono=True, color=TEAL_ACCENT, align="center")
    p.text(margin + 14.0, cert_y + 90.0, "Teacher / Parent Coach Signature: _____________________________   Date: _______________   100-Pt Sheets: _____", size=2.15, bold=True, color=INK)

    grid_y = 132.0
    grid_h = 130.0
    p.rect(margin, grid_y, uw, grid_h, fill=WHITE, stroke=INK, r=1.0, line_w=0.28)
    p.rect(margin, grid_y, uw, 5.0, fill=BAND_HDR, stroke=INK, r=0.8, line_w=0.25)
    p.text(margin + 3.0, grid_y + 3.5, "EXTRA 5 MM DOT-GRID MATHEMATICAL SCRATCHPAD (OPEN NUMBER LINES, RATIO TABLES, OPEN ARRAYS & LINE PLOTS)", size=1.80, bold=True, mono=True, color=INK)
    for gx_mm in range(int(margin + 6), int(margin + uw - 4), 5):
        for gy_mm in range(int(grid_y + 10), int(grid_y + grid_h - 4), 5):
            p.circle(float(gx_mm), float(gy_mm), 0.22, fill=BORDER, stroke=BORDER, line_w=0.05)

    p.text(margin, p.h - 8.2, f"StackCalc SC-6 Bridges Grade {grade_num} Lab  •  Appendix D: Mastery Certificate & Scratchpad", size=1.88, mono=True, color=MUTED)
    p.text(margin + uw, p.h - 8.2, f"Page {start_page + 3} of {total_pages}", size=1.88, bold=True, mono=True, color=INK, align="right")
    c.showPage()

    # ---------------------------------------------------------
    # APPENDIX E (Pages 79–82): Compact Student Self-Check Answer Key (All 640 Problems, 2 Units per Page)
    # ---------------------------------------------------------
    num_pairs = len(chapters) // 2  # 4 pairs for 8 units
    for pair_idx in range(num_pairs):
        u_pair = chapters[pair_idx * 2 : pair_idx * 2 + 2]
        pg_cur = start_page + 4 + pair_idx
        p = CanvasPage(c, letter)
        u_nums_str = f"UNITS {u_pair[0]['num']} & {u_pair[1]['num']}"
        p.text(
            margin,
            11.5,
            f"REFERENCE APPENDIX E  •  STUDENT SELF-CHECK ANSWER KEY ({u_nums_str} — QUICK FINAL ANSWERS)",
            size=1.95,
            bold=True,
            mono=True,
            color=TEAL_ACCENT,
        )
        p.text(
            margin,
            17.2,
            f"Appendix E: Student Self-Check Answer Key — Units {u_pair[0]['num']} & {u_pair[1]['num']}",
            size=3.75,
            bold=True,
            color=INK,
            max_w=uw,
        )
        p.text(
            margin,
            21.2,
            f"Solve by hand first and verify on your SC-6 calculator before checking here. See Appendix H (pp. 94–101) for complete worked setups & keystrokes!",
            size=1.75,
            color=SLATE,
            max_w=uw,
        )
        p.line(margin, 22.6, margin + uw, 22.6, color=INK, width=0.4)

        uy = 24.4
        for ch_obj in u_pair:
            secs = ch_obj["sections"]
            unit_box_h = 117.5
            p.rect(margin, uy, uw, unit_box_h, fill=WHITE, stroke=INK, r=0.9, line_w=0.26)
            p.rect(margin, uy, uw, 5.0, fill=BAND_HDR, stroke=INK, r=0.7, line_w=0.25)
            p.text(
                margin + 2.5,
                uy + 3.4,
                f"UNIT {ch_obj['num']}: {ch_obj['title'].upper()} ({ch_obj['big_ideas_book'].upper()} • WORKED SETUPS ON P. {93 + ch_obj['num']})",
                size=1.78,
                bold=True,
                mono=True,
                color=INK,
                max_w=uw - 5.0,
            )

            sec_avail_h = unit_box_h - 5.8
            sec_h = sec_avail_h / len(secs)
            for s_i, sec_obj in enumerate(secs):
                snum = sec_obj["sec_num"]
                stitle_clean = clean_titles.get(snum, sec_obj["title"])
                sy = uy + 5.2 + s_i * sec_h
                if s_i > 0:
                    p.line(margin + 1.0, sy, margin + uw - 1.0, sy, color=BORDER, width=0.22)

                p.rect(margin + 0.8, sy + 0.4, uw - 1.6, 3.6, fill=SUBTLE_HDR, stroke=None)
                p.text(
                    margin + 2.2,
                    sy + 2.8,
                    f"Module {snum}: {stitle_clean}",
                    size=1.62,
                    bold=True,
                    color=TEAL_ACCENT,
                    max_w=uw - 4.4,
                )

                a_list = sec_obj["problems"][:10]
                b_list = SHEET_B_PROBLEMS[snum][:10]
                a_line_1 = "   ".join(f"A{pr['num']}: {pr['ans']}" for pr in a_list[:5])
                a_line_2 = "   ".join(f"A{pr['num']}: {pr['ans']}" for pr in a_list[5:10])
                b_line_1 = "   ".join(f"B{pr['num']}: {pr['ans']}" for pr in b_list[:5])
                b_line_2 = "   ".join(f"B{pr['num']}: {pr['ans']}" for pr in b_list[5:10])

                row_y0 = sy + 6.4
                step_r = (sec_h - 4.8) / 4.0
                p.text(margin + 2.4, row_y0, a_line_1, size=1.72, bold=True, mono=True, color=INK, max_w=uw - 4.8)
                p.text(margin + 2.4, row_y0 + step_r, a_line_2, size=1.72, bold=True, mono=True, color=INK, max_w=uw - 4.8)
                p.text(margin + 2.4, row_y0 + step_r * 2, b_line_1, size=1.72, mono=True, color=SLATE, max_w=uw - 4.8)
                p.text(margin + 2.4, row_y0 + step_r * 3, b_line_2, size=1.72, mono=True, color=SLATE, max_w=uw - 4.8)

            uy += unit_box_h + 3.2

        p.text(
            margin,
            p.h - 8.2,
            f"StackCalc SC-6 Bridges Grade {grade_num} Lab  •  Appendix E: Student Self-Check Answer Key (Units {u_pair[0]['num']}–{u_pair[1]['num']})",
            size=1.88,
            mono=True,
            color=MUTED,
        )
        p.text(margin + uw, p.h - 8.2, f"Page {pg_cur} of {total_pages}", size=1.88, bold=True, mono=True, color=INK, align="right")
        c.showPage()

    # ---------------------------------------------------------
    # APPENDIX F (Pages 83–90): 8 End-of-Unit Mastery Quizzes (Units 1–8, 1 Page per Unit)
    # ---------------------------------------------------------
    quiz_start_pg = start_page + 4 + num_pairs  # 75 + 4 + 4 = 83
    for u_idx, ch_quiz in enumerate(chapters):
        pg_quiz = quiz_start_pg + u_idx
        pq = CanvasPage(c, letter)
        bi_wb.draw_unit_mastery_quiz_page(pq, ch_quiz, pg_quiz, total_pages)
        q_num_cur = ch_quiz["num"]
        q_meta_cur = UNIT_QUIZZES_DATA[q_num_cur]
        pq.rect(11.0, 9.0, 123.0, 4.8, fill=WHITE, stroke=None)
        pq.text(
            11.0,
            12.2,
            f"APPENDIX F • END-OF-UNIT MASTERY QUIZ — UNIT {q_num_cur:02d} OF 08 ({q_meta_cur['ccss']} • {q_meta_cur['teks']})",
            size=1.95,
            bold=True,
            mono=True,
            color=TEAL_ACCENT,
            max_w=122.0,
        )
        c.showPage()

    # ---------------------------------------------------------
    # APPENDIX G, PART 1 (Page 91): Unit Mastery Quiz Answer Keys & State Standards Crosswalk
    # ---------------------------------------------------------
    pg_g1 = quiz_start_pg + len(chapters)  # 83 + 8 = 91
    p = CanvasPage(c, letter)
    p.text(
        margin,
        11.5,
        f"REFERENCE APPENDIX G (PART 1)  •  GRADE {grade_num} UNIT QUIZ ANSWER KEYS & STATE STANDARDS CROSSWALK",
        size=1.95,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
    )
    p.text(
        margin,
        17.2,
        f"Appendix G: Unit Mastery Quiz Keys & State Standards Crosswalk (Units 1–8)",
        size=3.70,
        bold=True,
        color=INK,
        max_w=uw,
    )
    p.text(
        margin,
        21.2,
        f"Complete answers for all 8 End-of-Unit Mastery Quizzes (pp. {quiz_start_pg}–{quiz_start_pg + 7}) plus Common Core (CCSS), Texas TEKS & Florida B.E.S.T. alignment.",
        size=1.78,
        color=SLATE,
        max_w=uw,
    )
    p.line(margin, 22.6, margin + uw, 22.6, color=INK, width=0.4)

    qy = 24.5
    qh = 16.5
    qgap = 0.85
    for ch_obj in chapters:
        u_num = ch_obj["num"]
        q_meta = UNIT_QUIZZES_DATA[u_num]
        q_probs = q_meta["problems"]
        p.rect(margin, qy, uw, qh, fill=WHITE, stroke=INK, r=0.7, line_w=0.22)
        p.rect(margin, qy, uw, 4.2, fill=BAND_HDR, stroke=INK, r=0.6, line_w=0.20)
        p.text(
            margin + 2.2,
            qy + 3.0,
            f"UNIT {u_num:02d} MASTERY QUIZ KEY (p. {quiz_start_pg - 1 + u_num}): {ch_obj['title'].upper()}",
            size=1.65,
            bold=True,
            mono=True,
            color=INK,
            max_w=105.0,
        )
        p.text(
            margin + uw - 2.2,
            qy + 3.0,
            f"{q_meta['ccss']} • {q_meta['teks']} • {q_meta['best']}",
            size=1.50,
            bold=True,
            mono=True,
            color=TEAL_ACCENT,
            align="right",
            max_w=80.0,
        )
        q_line_1 = "   ".join(f"Q{qp['num']}: {qp['ans']}" for qp in q_probs[:5])
        q_line_2 = "   ".join(f"Q{qp['num']}: {qp['ans']}" for qp in q_probs[5:10])
        p.text(margin + 2.4, qy + 9.0, q_line_1, size=1.70, bold=True, mono=True, color=INK, max_w=uw - 4.8)
        p.text(margin + 2.4, qy + 13.8, q_line_2, size=1.70, mono=True, color=SLATE, max_w=uw - 4.8)
        qy += qh + qgap

    st_y = 166.0
    p.rect(margin, st_y, uw, 5.0, fill=BAND_HDR, stroke=INK, r=0.7, line_w=0.25)
    p.text(margin + 2.0, st_y + 3.4, "UNIT & BRIDGES TOPIC", size=1.60, bold=True, mono=True, color=INK)
    p.text(margin + 54.0, st_y + 3.4, "COMMON CORE (CCSS)", size=1.60, bold=True, mono=True, color=INK)
    p.text(margin + 94.0, st_y + 3.4, "TEXAS TEKS", size=1.60, bold=True, mono=True, color=INK)
    p.text(margin + 124.0, st_y + 3.4, "FLORIDA B.E.S.T.", size=1.60, bold=True, mono=True, color=INK)
    p.text(margin + 154.0, st_y + 3.4, "MODULES", size=1.60, bold=True, mono=True, color=INK)

    ry_st = st_y + 5.0
    rh_st = 11.5
    for idx_u, ch_obj in enumerate(chapters):
        u_num = ch_obj["num"]
        q_meta = UNIT_QUIZZES_DATA[u_num]
        p.rect(margin, ry_st, uw, rh_st, fill=WHITE if idx_u % 2 == 0 else SUBTLE_HDR, stroke=LIGHT_BORDER, line_w=0.18)
        p.text(margin + 2.0, ry_st + 6.8, f"U{u_num:02d}: {ch_obj['title']}", size=1.72, bold=True, color=INK, max_w=50.0)
        p.text(margin + 54.0, ry_st + 6.8, q_meta["ccss"].replace("CCSS ", ""), size=1.65, color=SLATE, max_w=38.0)
        p.text(margin + 94.0, ry_st + 6.8, q_meta["teks"].replace("TEKS ", ""), size=1.65, bold=True, color=TEAL_ACCENT, max_w=28.0)
        p.text(margin + 124.0, ry_st + 6.8, q_meta["best"].replace("FL ", ""), size=1.65, color=SLATE, max_w=28.0)
        p.text(margin + 154.0, ry_st + 6.8, f"Modules {u_num}.1–{u_num}.4", size=1.65, bold=True, mono=True, color=INK, max_w=uw - 156.0)
        ry_st += rh_st

    p.text(
        margin,
        p.h - 8.2,
        f"StackCalc SC-6 Bridges Grade {grade_num} Lab  •  Appendix G (Part 1): Unit Mastery Quiz Keys & Standards Crosswalk",
        size=1.88,
        mono=True,
        color=MUTED,
    )
    p.text(margin + uw, p.h - 8.2, f"Page {pg_g1} of {total_pages}", size=1.88, bold=True, mono=True, color=INK, align="right")
    c.showPage()

    # ---------------------------------------------------------
    # APPENDIX G, PART 2 (Page 92): Official 3D Manipulative Block Studios & Desk Activities
    # ---------------------------------------------------------
    pg_g2 = pg_g1 + 1
    p = CanvasPage(c, letter)
    p.text(
        margin,
        11.5,
        "REFERENCE APPENDIX G (PART 2)  •  OFFICIAL 3D MANIPULATIVE BLOCK STUDIOS & DESK ACTIVITIES",
        size=1.95,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
    )
    p.text(
        margin,
        17.2,
        f"Official 3D Manipulative Block Studios & Bridges Grade {grade_num} Activities",
        size=3.75,
        bold=True,
        color=INK,
        max_w=uw,
    )
    p.text(
        margin,
        21.2,
        "How our three precision 3D-printed Block Studios make Bridges number lines, arrays, ratio tables, and fractions physical.",
        size=1.78,
        color=SLATE,
        max_w=uw,
    )
    p.line(margin, 22.6, margin + uw, 22.6, color=INK, width=0.4)

    studio_cards = [
        (
            "1. PLACE VALUE STUDIO — 6×2 WHOLE & DECIMAL TRAYS, DIGIT BLOCKS (0–9) & GOLD [+1] CARRY TOKENS",
            "place_value_regrouping.png",
            "• Multi-Digit Place Value, Regrouping, Give & Take, Constant Difference & Decimal Shifts: Dock the 6×2 Whole Number Tray and Decimal Tray side-by-side at the raised decimal point (•) to model multi-digit place value, addition/subtraction regrouping, Constant Difference shifts, and decimal power-of-10 shifts (tenths, hundredths, thousandths).\n"
            "• 2-Second Desk Check: Every socket holds a single Digit Block [0]–[9]; whenever a column reaches 10, snap a Gold [+1] Carry Token one column left.",
            "Try on SC-6 (Quotient & Remainder 175 ÷ 8 = 21 R7):",
            ["175", "ENTER", "8", "g", "÷R"],
        ),
        (
            "2. FRACTION STUDIO — 84.0 MM PROPORTIONAL FRACTION TOWERS & 12-SOCKET COMPARATOR LID",
            "fraction_studio_twin_comparator.png",
            "• Unit Fractions, Benchmarks (0, 1/2, 1), Mixed Numbers, Line Plots & Money/Clock Fractions: Because 1 Whole stands 84.0 mm tall (2² × 3 × 7), halves (42 mm), thirds (28 mm), fourths (21 mm), sixths (14 mm), eighths (10.5 mm), and twelfths (7 mm) stand side-by-side in the Comparator Lid to prove equivalence and common denominators by touch!\n"
            "• 4-Face Rotational Engraving: Rotate any block 90° to read its Fraction (1/4), Decimal (0.25), Percent (25%), and Two-Dot Key (.1.4).",
            "Try on SC-6 (Two-Dot Addition 3/4 + 2/5 = 1_3/20):",
            [".", "3", ".", "4", "ENTER", ".", "2", ".", "5", "+"],
        ),
        (
            "3. PRIME FACTOR STUDIO — LOGARITHMIC PRIME BLOCKS & RATIO TABLE / TAPE DIAGRAM LID",
            "prime_lcm_gcd_venn.png",
            "• Loops & Groups, Doubling & Halving, Ratio Tables, Prime/Composite & GCF/LCM: Each prime block's physical height is proportional to its logarithm: [2] = 7.00 mm (1U), [3] = 11.09 mm, [5] = 16.25 mm, [7] = 19.65 mm. Stacking prime blocks adds their heights to multiply factors—so 2 × 2 × 3 = 12 stands dead-flush with 3 × 2 × 2!\n"
            "• Ratio Table & Tape Lid (A1..A6 / B1..B5): Back Row A1..A6 and Front Row B1..B5 model Multiplicative Comparison Tape Diagrams and 5-column Ratio Tables.",
            "Try on SC-6 (GCF of 12 and 18 = 6):",
            ["12", "ENTER", "18", "GCF"],
        ),
    ]

    scy = 25.0
    sch = 76.5
    for sc_title, sc_img, sc_body, sc_klbl, sc_keys in studio_cards:
        p.rect(margin, scy, uw, sch, fill=WHITE, stroke=INK, r=0.9, line_w=0.26)
        p.rect(margin, scy, uw, 5.0, fill=BAND_HDR, stroke=INK, r=0.7, line_w=0.25)
        p.text(margin + 2.5, scy + 3.6, sc_title, size=1.72, bold=True, mono=True, color=INK, max_w=uw - 5.0)
        p.rect(margin + 2.5, scy + 6.8, 56.0, sch - 9.2, fill=SUBTLE_HDR, stroke=LIGHT_BORDER, r=0.6, line_w=0.18)
        p.image(ASSETS_MANUALS_DIR / sc_img, margin + 3.5, scy + 7.8, 54.0, sch - 11.2)
        p.para(margin + 61.5, scy + 10.5, sc_body, max_w=uw - 64.5, size=1.82, color=INK, leading=1.22, max_lines=9)
        p.rect(margin + 61.5, scy + sch - 14.5, uw - 64.5, 11.8, fill=M2_BG, stroke=TEAL_ACCENT, r=0.6, line_w=0.22)
        p.text(margin + 64.0, scy + sch - 7.2, sc_klbl, size=1.72, bold=True, color=INK, max_w=68.0)
        p.draw_keycap_sequence(sc_keys, margin + 134.0, scy + sch - 11.0, max_w=uw - 138.0, h=4.5, gap=0.9)
        scy += sch + 3.2

    p.text(
        margin,
        p.h - 8.2,
        f"THE STACKCALC LIBRARY  •  Appendix G (Part 2): Official 3D Manipulative Block Studios & Desk Activities",
        size=1.88,
        mono=True,
        color=MUTED,
    )
    p.text(margin + uw, p.h - 8.2, f"Page {pg_g2} of {total_pages}", size=1.88, bold=True, mono=True, color=INK, align="right")
    c.showPage()

    # ---------------------------------------------------------
    # APPENDIX G, PART 3 (Page 93): Official StackCalc Hardware Ecosystem & Library Directory
    # ---------------------------------------------------------
    pg_g3 = pg_g1 + 2
    p = CanvasPage(c, letter)
    p.text(
        margin,
        11.5,
        "REFERENCE APPENDIX G (PART 3)  •  CLASSROOM WORK PLACE STATION & TEACHER IMPLEMENTATION GUIDE",
        size=1.95,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
    )
    p.text(
        margin,
        17.2,
        "Running a 1-Kit Bridges Work Place Station & Document-Camera Launch",
        size=3.75,
        bold=True,
        color=INK,
        max_w=uw,
    )
    p.text(
        margin,
        21.2,
        "How one physical block set and a self-check calculator station support a 30-student Bridges in Mathematics classroom",
        size=1.78,
        color=SLATE,
        max_w=uw,
    )
    p.line(margin, 22.6, margin + uw, 22.6, color=INK, width=0.4)

    p.rect(margin, 25.0, uw, 96.0, fill=WHITE, stroke=INK, r=0.9, line_w=0.26)
    p.rect(margin, 25.0, uw, 5.0, fill=BAND_HDR, stroke=INK, r=0.7, line_w=0.25)
    p.text(margin + 2.5, 28.6, "1. HOW TO USE ONE SET OF BLOCKS IN A 30-STUDENT CLASSROOM & WHY EACH PHYSICAL INVARIANT MATTERS", size=1.72, bold=True, mono=True, color=INK)

    hw_rows = [
        ("DOC-CAM LAUNCH", "3-Minute Whole-Class Problems & Investigations Launch", "Place 1 tray under your document camera to model the lesson's physical invariant live before students sketch on paper.", "Whole Class • 3 Min"),
        ("WORK PLACE", "4-Student Bridges Work Place Rotation Station", "Four students build with the physical blocks while classmates use the matching printed graphic organizers in Problems #1–#4.", "4-Student Station"),
        ("PLACE VALUE", "Why the 2-Row Place Value & Docked Decimal Tray Works", "Moving blocks between Row A and Row B proves Give & Take preserves the sum; empty decimal sockets visibly demand a [0] block.", "Units 1–3 Invariant"),
        ("PRIME TOWERS", "Why Logarithmic Prime Towers & the 5-Column Lid Work", "Moving an existing [2] block between towers proves Doubling & Halving (35×16 = 70×8); the 5-column lid aligns Ratio Tables.", "Units 4–6 Invariant"),
        ("FRACTION BARS", "Why 84 mm Fraction Bars & the Self-Check Station Work", "Unbundling an 84 mm Whole into twelve 7 mm (1/12) bars stops base-10 borrowing errors; SC-6 modes verify paper work.", "Units 7–8 Invariant"),
    ]
    hy = 32.0
    for sku_c, hw_name, hw_spec, hw_grd in hw_rows:
        p.rect(margin + 2.5, hy, uw - 5.0, 16.5, fill=SUBTLE_HDR if int(hy) % 2 == 0 else WHITE, stroke=LIGHT_BORDER, r=0.6, line_w=0.20)
        p.rect(margin + 4.5, hy + 2.2, 26.0, 5.4, fill=BAND_HDR, stroke=TEAL_ACCENT, r=0.5, line_w=0.20)
        p.text(margin + 17.5, hy + 6.0, sku_c, size=1.55, bold=True, mono=True, color=TEAL_ACCENT, align="center")
        p.text(margin + 33.0, hy + 6.0, hw_name, size=1.90, bold=True, color=INK, max_w=95.0)
        p.text(margin + uw - 5.0, hy + 6.0, hw_grd, size=1.68, bold=True, color=TEAL_ACCENT, align="right")
        p.text(margin + 4.5, hy + 13.0, hw_spec, size=1.70, color=SLATE, max_w=uw - 10.0)
        hy += 17.5

    p.rect(margin, 124.5, uw, 90.0, fill=WHITE, stroke=INK, r=0.9, line_w=0.26)
    p.rect(margin, 124.5, uw, 5.0, fill=BAND_HDR, stroke=INK, r=0.7, line_w=0.25)
    p.text(margin + 2.5, 128.1, "2. GRADE 3, GRADE 4 & GRADE 5 CLASSROOM PACING & TIER 2 INTERVENTION ROADMAP", size=1.75, bold=True, mono=True, color=INK)

    lib_books = [
        ("5th Grade Core", "Units 3, 5, 6 & 8 — Grade 5 Bridges Core Modules", "Thousandths & Decimal Give/Take (Unit 3), Doubling/Halving, Over Strategy & LCD (Unit 5), Partial Quotients (Unit 6), Fraction Ops (Unit 8)."),
        ("5th Intervention", "Units 1, 2, 4 & 7 — 10-Minute Number Corner & Tier 2 Warm-Ups", "Use Units 1–2 to cure borrowing across zeros (Constant Difference) and Unit 7 to build fraction benchmark intuition before Unit 8."),
        ("4th Grade Core", "Units 2, 3, 5, 6 & 7 — Grade 4 Bridges Core Modules", "Place Value to 1,000,000 & Constant Difference (Unit 2), Tenths/Hundredths (Unit 3), Primes & Tape Comparisons (Unit 5), Ratio Tables (Unit 6)."),
        ("3rd Grade Core", "Units 1, 2, 4 & 7 — Grade 3 Bridges Core Modules", "Make-Ten, Open Number Line & Give/Take (Unit 1), Multiples of 10 (Unit 2), Loops & Groups, Arrays & Fact Families (Unit 4), Unit Fractions (Unit 7)."),
        ("Paper Quizzes", "Appendix F (pp. 83–90) — 100% Pencil-and-Paper Unit Assessments", "All 8 summative Unit Mastery Quizzes require zero hardware so teachers can use them for Friday assessments or homework."),
        ("Self-Check Flow", "Solve by Hand First -> Verify at the Calculator / Web Station", "Students earn +10 pts for 1 paper strategy or +20 pts for 2 paper strategies, then verify using [f][LINE], [g][a:b], [g][÷R], and [≠]."),
    ]
    by_l = 131.5
    for b_code, b_name, b_desc in lib_books:
        p.rect(margin + 2.5, by_l, uw - 5.0, 12.8, fill=WHITE if int(by_l) % 2 == 0 else SUBTLE_HDR, stroke=LIGHT_BORDER, r=0.5, line_w=0.18)
        p.text(margin + 4.5, by_l + 5.0, f"{b_code}: {b_name}", size=1.82, bold=True, color=INK, max_w=uw - 10.0)
        p.text(margin + 4.5, by_l + 10.2, b_desc, size=1.64, color=SLATE, max_w=uw - 10.0)
        by_l += 13.6

    p.rect(margin, 218.0, uw, 24.0, fill=M2_BG, stroke=TEAL_ACCENT, r=0.9, line_w=0.26)
    p.text(margin + 3.5, 223.2, "3. COMPLETE WORKED SOLUTIONS (PP. 94–101) & FREE CLASSROOM WEB SIMULATOR", size=1.80, bold=True, mono=True, color=TEAL_ACCENT)
    p.text(margin + 3.5, 229.4, "• Turn to Appendix H (pp. 94–101) right after this page for complete worked paper setups & SC-6 check keystrokes for all 640 problems!", size=1.78, bold=True, color=INK)
    p.text(margin + 3.5, 235.6, "• Free Classroom Web Simulator (Project on Your Smartboard or Run on Chromebooks/iPads):  https://stackcalc.io", size=1.78, color=INK)

    p.text(
        margin,
        p.h - 8.2,
        "THE STACKCALC LIBRARY  •  Appendix G (Part 3): Classroom Work Place Station & Teacher Implementation Guide",
        size=1.88,
        mono=True,
        color=MUTED,
    )
    p.text(margin + uw, p.h - 8.2, f"Page {pg_g3} of {total_pages}", size=1.88, bold=True, mono=True, color=INK, align="right")
    c.showPage()

    # ---------------------------------------------------------
    # APPENDIX H (Pages 94–101): Complete 8-Unit Worked-Setup & SC-6 Keystroke Solution Guide
    # ---------------------------------------------------------
    pg_h0 = pg_g3 + 1  # Page 94
    for u_idx, ch_obj in enumerate(chapters):
        pg_h = pg_h0 + u_idx
        u_num_h = ch_obj["num"]
        q_meta_h = UNIT_QUIZZES_DATA[u_num_h]
        q_probs_h = q_meta_h["problems"]
        ph = CanvasPage(c, letter)
        bi_wb.draw_coach_chapter_page(ph, ch_obj, len(chapters), master_page_num=f"Page {pg_h} of {total_pages}")
        # Customize top kicker, bottom quiz bar (p.{quiz_start_pg - 1 + u_num_h}), and footer for Bridges Grade {grade_num}
        ph.rect(10.0, 8.2, 165.0, 4.6, fill=WHITE, stroke=None)
        ph.text(
            10.0,
            11.6,
            f"REFERENCE APPENDIX H  •  BRIDGES GRADE {grade_num} WORKED-SETUP & SC-6 KEYSTROKE GUIDE (UNIT {u_num_h:02d} OF 08)",
            size=2.0,
            bold=True,
            mono=True,
            color=TEAL_ACCENT,
        )
        uw_h = ph.w - 20.0
        q_bar_y = 258.2
        ph.rect(10.0, q_bar_y, uw_h, 8.0, fill=SUBTLE_HDR, stroke=TEAL_ACCENT, r=0.6, line_w=0.24)
        q_ans_line1 = "  ".join(f"Q{qp['num']}: {qp['ans']}" for qp in q_probs_h[:5])
        q_ans_line2 = "  ".join(f"Q{qp['num']}: {qp['ans']}" for qp in q_probs_h[5:10])
        ph.text(
            12.0,
            q_bar_y + 3.1,
            f"UNIT {u_num_h:02d} MASTERY QUIZ KEY (p.{quiz_start_pg - 1 + u_num_h} • {q_meta_h['teks']}):  {q_ans_line1}",
            size=1.52,
            bold=True,
            mono=True,
            color=TEAL_ACCENT,
            max_w=uw_h - 4.0,
        )
        ph.text(
            12.0,
            q_bar_y + 6.5,
            f"Quiz Q6–Q10 Answers:  {q_ans_line2}",
            size=1.52,
            bold=True,
            mono=True,
            color=INK,
            max_w=uw_h - 4.0,
        )
        ph.rect(10.0, ph.h - 10.5, uw_h - 38.0, 4.5, fill=WHITE, stroke=None)
        ph.text(
            10.0,
            ph.h - 8.2,
            f"StackCalc SC-6 Bridges Grade {grade_num} Lab  •  Appendix H: Worked-Setup & SC-6 Keystroke Guide (Unit {u_num_h:02d})",
            size=1.85,
            mono=True,
            color=MUTED,
            max_w=uw_h - 38.0,
        )
        c.showPage()

    # ---------------------------------------------------------
    # APPENDIX I, PART 1 (Page 102): 8-Unit Diagnostic Misconception & Block Remediation Matrix
    # ---------------------------------------------------------
    pg_i1 = pg_h0 + len(chapters)  # Page 102
    p = CanvasPage(c, letter)
    p.text(
        margin,
        12.0,
        f"REFERENCE APPENDIX I (PART 1)  •  GRADE {grade_num} DIAGNOSTIC MISCONCEPTION & BLOCK REMEDIATION MATRIX",
        size=1.95,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
    )
    p.text(
        margin,
        18.0,
        f"Appendix I: Bridges Grade {grade_num} Misconception & Hands-On Remediation Matrix",
        size=3.85,
        bold=True,
        color=INK,
        max_w=uw,
    )
    p.line(margin, 21.2, margin + uw, 21.2, color=INK, width=0.45)

    p.rect(margin, 24.0, uw, 5.2, fill=BAND_HDR, stroke=INK, r=0.7, line_w=0.25)
    p.text(margin + 2.2, 27.6, "UNIT & HANDS-ON STUDIO", size=1.80, bold=True, mono=True, color=INK)
    p.text(margin + 48.0, 27.6, "COMMON STUDENT MISCONCEPTION", size=1.80, bold=True, mono=True, color=INK)
    p.text(margin + 118.0, 27.6, "BRIDGES VISUAL MODEL & 3D BLOCK REMEDIATION", size=1.80, bold=True, mono=True, color=INK)

    my = 29.2
    mh = 28.5
    for idx, ch in enumerate(chapters):
        clean_tools = clean_bridges_manipulative_label(ch["kit_summary"])
        p.rect(margin, my, uw, mh, fill=WHITE if idx % 2 == 0 else SUBTLE_HDR, stroke=LIGHT_BORDER, line_w=0.18)
        p.para(margin + 2.0, my + 6.0, f"Unit {ch['num']}: {ch['title']}", max_w=44.0, size=1.85, bold=True, color=TEAL_ACCENT, leading=1.16, max_lines=2)
        p.para(margin + 2.0, my + 14.5, clean_tools, max_w=44.0, size=1.65, mono=True, color=SLATE, leading=1.16, max_lines=2)
        p.para(margin + 48.0, my + 6.0, ch["coach_misconception"], max_w=67.0, size=1.88, color=INK, leading=1.20, max_lines=5)
        p.para(margin + 118.0, my + 6.0, ch["coach_remediation"], max_w=uw - 120.0, size=1.88, color=SLATE, leading=1.20, max_lines=5)
        my += mh

    p.text(
        margin,
        p.h - 8.2,
        f"StackCalc SC-6 Bridges Grade {grade_num} Lab  •  Appendix I (Part 1): 8-Unit Misconception & Remediation Matrix",
        size=1.88,
        mono=True,
        color=MUTED,
    )
    p.text(margin + uw, p.h - 8.2, f"Page {pg_i1} of {total_pages}", size=1.88, bold=True, mono=True, color=INK, align="right")
    c.showPage()

    # ---------------------------------------------------------
    # APPENDIX I, PART 2 (Page 103): Photocopiable 8-Unit Student Mastery Roster
    # ---------------------------------------------------------
    pg_i2 = pg_i1 + 1  # Page 103
    p = CanvasPage(c, letter)
    p.text(
        margin,
        12.0,
        f"REFERENCE APPENDIX I (PART 2)  •  GRADE {grade_num} CLASSROOM & HOMESCHOOL PROGRESS ROSTER",
        size=1.95,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
    )
    p.text(
        margin,
        18.0,
        f"Photocopiable 8-Unit Bridges Grade {grade_num} Student Mastery Tracker",
        size=3.85,
        bold=True,
        color=INK,
        max_w=uw,
    )
    p.line(margin, 21.2, margin + uw, 21.2, color=INK, width=0.45)

    p.rect(margin, 24.0, uw, 5.5, fill=BAND_HDR, stroke=INK, r=0.7, line_w=0.25)
    p.text(margin + 2.5, 27.8, "STUDENT NAME / GROUP", size=1.75, bold=True, mono=True, color=INK)
    for u_i in range(1, 9):
        ux = margin + 62.0 + (u_i - 1) * 15.5
        p.text(ux, 27.8, f"UNIT {u_i}", size=1.70, bold=True, mono=True, color=INK)

    ry = 29.5
    rh = 9.0
    for r_i in range(20):
        p.rect(margin, ry, uw, rh, fill=WHITE if r_i % 2 == 0 else SUBTLE_HDR, stroke=LIGHT_BORDER, line_w=0.18)
        p.text(margin + 2.5, ry + 6.0, f"{r_i + 1:02d}. ____________________________", size=1.75, color=SLATE, max_w=58.0)
        for u_i in range(1, 9):
            ux = margin + 62.0 + (u_i - 1) * 15.5
            p.rect(ux, ry + 2.0, 11.5, 5.0, fill=WHITE, stroke=BORDER, r=0.4, line_w=0.15)
        ry += rh

    p.rect(margin, 214.0, uw, 48.0, fill=WHITE, stroke=TEAL_ACCENT, r=1.0, line_w=0.28)
    p.rect(margin, 214.0, uw, 5.2, fill=BAND_HDR, stroke=INK, r=0.8, line_w=0.25)
    p.text(margin + 3.0, 217.6, "TEACHER / PARENT COACH OBSERVATION NOTES & INTERVENTION LOG", size=1.85, bold=True, mono=True, color=INK)
    p.text(margin + 3.5, 224.5, f"• Bridges Grade {grade_num} Pacing: 8 Units × 4 Modules (Sections 1.1–8.4) + 8 Summative Unit Quizzes (pp. 83–90).", size=1.85, bold=True, color=INK)
    p.text(margin + 3.5, 230.0, "• Free Interactive SC-6 Web Simulator & 3D Block Studios: https://stackcalc.io", size=1.85, color=INK)
    for ln_i in range(3):
        ly = 238.5 + ln_i * 7.0
        p.line(margin + 3.5, ly, margin + uw - 3.5, ly, color=LIGHT_BORDER, width=0.25)

    p.text(
        margin,
        p.h - 8.2,
        f"StackCalc SC-6 Bridges Grade {grade_num} Lab  •  Appendix I (Part 2): Photocopiable 8-Unit Mastery Roster",
        size=1.88,
        mono=True,
        color=MUTED,
    )
    p.text(margin + uw, p.h - 8.2, f"Page {pg_i2} of {total_pages}", size=1.88, bold=True, mono=True, color=INK, align="right")
    c.showPage()

    # ---------------------------------------------------------
    # APPENDIX I, PART 3 (Page 104 / Final Page 108 of PDF): Full-Page 5 mm Dot-Grid Workspace
    # ---------------------------------------------------------
    pg_i3 = pg_i1 + 2  # Page 104
    p = CanvasPage(c, letter)
    p.text(
        margin,
        12.0,
        f"REFERENCE APPENDIX I (PART 3)  •  OPEN NUMBER LINE, RATIO TABLE & OPEN ARRAY DOT-GRID WORKSPACE",
        size=1.95,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
    )
    p.text(
        margin,
        18.0,
        f"Appendix I: Bridges Grade {grade_num} 5 mm Dot-Grid Modeling Workspace",
        size=3.85,
        bold=True,
        color=INK,
        max_w=uw,
    )
    p.line(margin, 21.2, margin + uw, 21.2, color=INK, width=0.45)

    p.rect(margin, 24.0, uw, 214.0, fill=WHITE, stroke=INK, r=1.0, line_w=0.28)
    p.rect(margin, 24.0, uw, 5.0, fill=BAND_HDR, stroke=INK, r=0.8, line_w=0.25)
    p.text(
        margin + 3.0,
        27.5,
        "PHOTOCOPIABLE 5 MM DOT-GRID WORKSPACE (SKETCH OPEN NUMBER LINES, 4-PART ARRAYS, RATIO TABLES & 3D PRISMS)",
        size=1.78,
        bold=True,
        mono=True,
        color=INK,
    )
    for gx_mm in range(int(margin + 6), int(margin + uw - 4), 5):
        for gy_mm in range(34, 234, 5):
            p.circle(float(gx_mm), float(gy_mm), 0.22, fill=BORDER, stroke=BORDER, line_w=0.05)

    p.text(
        margin,
        p.h - 8.2,
        f"THE STACKCALC LIBRARY  •  Bridges in Mathematics Grade {grade_num} Lab • Dot-Grid Modeling Workspace",
        size=1.88,
        mono=True,
        color=MUTED,
    )
    p.text(margin + uw, p.h - 8.2, f"Page {pg_i3} of {total_pages}", size=1.88, bold=True, mono=True, color=INK, align="right")
    c.showPage()


def configure_and_build_grade_book(dataset: Dict[str, Any]) -> None:
    """Configures the workbook engine for a specific grade dataset (35=3D Blocks Lab, 3, 4, or 5) and builds its 108-page Interior + KDP Cover."""
    grade_raw = dataset["grade_num"]
    meta = GRADE_BOOK_META[grade_raw]
    grade_num = "3–5" if grade_raw == 35 else grade_raw
    chapters = dataset["CHAPTERS_DATA"]
    clean_titles = dataset["CLEAN_TITLES"]
    starters = dataset["STARTER_SCAFFOLDS"]
    diag_map = dataset["DIAG_MAP"]

    def _clean_section_title(sec_num: str, raw_title: str) -> str:
        return clean_titles.get(sec_num, raw_title)

    def _clean_ex1_problem(sec_num: str, raw_prob: str) -> str:
        return raw_prob

    def _clean_ex1_ans(sec_num: str, raw_ans: str) -> str:
        return raw_ans

    def _clean_sheet_a_prompt(sec_num: str, prob_num: int, raw_prompt: str) -> str:
        return raw_prompt

    def _get_starter_scaffold(sec_num: str, sheet_type: str, prob_num: int) -> str:
        tup = starters.get(sec_num)
        if not tup:
            return ""
        if sheet_type == "A" and prob_num == 1:
            return tup[0]
        if sheet_type == "A" and prob_num == 2:
            return tup[1]
        if sheet_type == "B" and prob_num == 1:
            return tup[2]
        if sheet_type == "B" and prob_num == 2:
            return tup[3]
        return ""

    def _draw_organizer(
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
        d_key = diag_map.get(sec_num, "1.2")
        draw_bridges_workspace_organizer(p, sec_num, sheet_type, prob_num, px, py, col_w, row_h, prob_prompt, diag_key=d_key)

    def _draw_back_matter(c: canvas.Canvas, chs: List[Dict[str, Any]], start_page: int, total_pages: int) -> None:
        draw_bridges_back_matter(c, grade_raw, dataset, chs, start_page, total_pages)

    # Bind into bi_wb
    bi_wb.clean_manipulative_label = clean_bridges_manipulative_label
    bi_wb.CHAPTERS_DATA = chapters
    bi_wb.SECTION_PEDAGOGY = dataset["SECTION_PEDAGOGY"]
    bi_wb.UNIT_STORIES = dataset["UNIT_STORIES"]
    bi_wb.SECTION_STORY_PARAGRAPHS = dataset["SECTION_STORY_PARAGRAPHS"]
    bi_wb.SC6_SECTION_CHECK_GUIDE = dataset["SC6_SECTION_CHECK_GUIDE"]
    bi_wb.SHEET_B_PROBLEMS = dataset["SHEET_B_PROBLEMS"]
    bi_wb.MULTI_METHOD_BLOCK_NOTES = dataset["MULTI_METHOD_BLOCK_NOTES"]
    bi_wb.COMMON_TRAPS = dataset["COMMON_TRAPS"]
    bi_wb.SECTION_TEKS = dataset["SECTION_TEKS"]
    bi_wb.UNIT_QUIZZES_DATA = dataset["UNIT_QUIZZES_DATA"]
    bi_wb.UNIT_COACH_TRIAD = dataset["UNIT_COACH_TRIAD"]
    bi_wb.draw_section_concept_diagram = draw_bridges_concept_diagram
    bi_wb.draw_problem_workspace_organizer = _draw_organizer
    bi_wb.format_tutor_solution_step = format_tutor_solution_step
    bi_wb.parse_tutor_setup_and_keys = parse_tutor_setup_and_keys
    bi_wb.clean_ex1_problem = _clean_ex1_problem
    bi_wb.clean_ex1_ans = _clean_ex1_ans
    bi_wb.clean_section_title = _clean_section_title
    bi_wb.clean_sheet_a_prompt = _clean_sheet_a_prompt
    bi_wb.get_starter_scaffold = _get_starter_scaffold
    bi_wb.draw_workbook_front_matter = make_front_matter_drawer(grade_raw)
    bi_wb.draw_student_cover_page = make_index_page_drawer(grade_raw, clean_titles)
    bi_wb.draw_student_workbook_back_matter = _draw_back_matter

    # Generate 108-page PDF (4 roman front-matter pages + 104 numbered pages)
    KDP_OUT_DIR.mkdir(parents=True, exist_ok=True)
    interior_pdf = KDP_OUT_DIR / meta["interior_filename"]
    cover_pdf = KDP_OUT_DIR / meta["cover_filename"]

    c = canvas.Canvas(str(interior_pdf), pagesize=letter)
    c.setTitle(f"Bridges in Math Grade {grade_num} Lab: Section-by-Section Block & SC-6 Workbook")
    c.setAuthor("The StackCalc Library")

    total_secs = sum(len(ch["sections"]) for ch in chapters)  # 32 modules
    core_pages = 2 + len(chapters) + total_secs * 2  # 2 + 8 + 64 = 74 core pages
    total_pages = core_pages + 30  # + 30 back-matter pages (pp. 75–104) = 104 numbered pages (+ 4 front matter = 108 total)

    # Pages i–iv
    bi_wb.draw_workbook_front_matter(c, chapters, is_coach=False)

    # Page 1: Master 8-Unit & 32-Module Index
    p1 = bi_wb.CanvasPage(c, letter)
    bi_wb.draw_student_cover_page(p1, chapters)
    c.showPage()

    # Page 2: 100-Point Two-Method Scoring & SC-6 Work-Check Guide
    p2 = bi_wb.CanvasPage(c, letter)
    bi_wb.draw_token_scoring_guide_page(p2, chapters, page_label=f"Page 2 of {total_pages}")
    # Customize bottom half of Page 2 (y = 145.0 .. 267.0 mm) with Grade-Specific 8-Unit SC-6 Check Table & 32-Module Progress Log
    INK = bi_wb.INK
    SLATE = bi_wb.SLATE
    MUTED = bi_wb.MUTED
    LIGHT_BORDER = bi_wb.LIGHT_BORDER
    SUBTLE_HDR = bi_wb.SUBTLE_HDR
    BAND_HDR = bi_wb.BAND_HDR
    WHITE = bi_wb.WHITE
    TEAL_ACCENT = bi_wb.TEAL_ACCENT
    m2 = 11.0
    uw2 = p2.w - 2 * m2
    p2.rect(m2 - 1.0, 145.0, uw2 + 2.0, 122.5, fill=WHITE, stroke=None)
    tbl_y = 145.8
    p2.rect(m2, tbl_y, uw2, 4.6, fill=BAND_HDR, stroke=INK, r=0.7, line_w=0.25)
    p2.text(
        m2 + 2.4,
        tbl_y + 3.2,
        f"MASTER SC-6 CALCULATOR WORK-CHECK CHEAT SHEET (BRIDGES GRADE {grade_num} UNITS 1–8: SOLVE BY HAND FIRST!)",
        size=1.78,
        bold=True,
        mono=True,
        color=INK,
        max_w=uw2 - 4.8,
    )
    col_hdr_y = tbl_y + 4.6
    col_hdr_h = 3.8
    c1_w, c2_w, c3_w = 46.0, 44.0, 54.0
    c4_w = uw2 - c1_w - c2_w - c3_w
    p2.rect(m2, col_hdr_y, uw2, col_hdr_h, fill=SUBTLE_HDR, stroke=INK, line_w=0.22)
    p2.text(m2 + 1.8, col_hdr_y + 2.7, f"GRADE {grade_num} BRIDGES UNIT", size=1.55, bold=True, mono=True, color=INK)
    p2.text(m2 + c1_w + 1.8, col_hdr_y + 2.7, "BRIDGES VISUAL MODELS (2 WAYS)", size=1.55, bold=True, mono=True, color=INK)
    p2.text(m2 + c1_w + c2_w + 1.8, col_hdr_y + 2.7, "EXAMPLE SC-6 CHECK KEYS", size=1.55, bold=True, mono=True, color=TEAL_ACCENT)
    p2.text(m2 + c1_w + c2_w + c3_w + 1.8, col_hdr_y + 2.7, "WHAT TO VERIFY ON THE SC-6 STACK", size=1.55, bold=True, mono=True, color=INK)

    r_y0 = col_hdr_y + col_hdr_h
    r_h = 9.65
    unit_methods_map = meta["unit_methods_summary"]
    for u_idx, ch_u in enumerate(chapters):
        ry = r_y0 + u_idx * r_h
        r_bg = WHITE if u_idx % 2 == 0 else SUBTLE_HDR
        p2.rect(m2, ry, uw2, r_h, fill=r_bg, stroke=LIGHT_BORDER, line_w=0.18)
        p2.line(m2 + c1_w, ry, m2 + c1_w, ry + r_h, color=LIGHT_BORDER, width=0.18)
        p2.line(m2 + c1_w + c2_w, ry, m2 + c1_w + c2_w, ry + r_h, color=LIGHT_BORDER, width=0.18)
        p2.line(m2 + c1_w + c2_w + c3_w, ry, m2 + c1_w + c2_w + c3_w, ry + r_h, color=LIGHT_BORDER, width=0.18)

        u_num_c = ch_u["num"]
        sec0 = ch_u["sections"][0]
        snum0 = sec0["sec_num"]
        sc6_mode_entry = meta.get("unit_sc6_modes", {}).get(u_num_c)
        if sc6_mode_entry:
            u_keys = sc6_mode_entry[1]
            u_verify = sc6_mode_entry[2]
        else:
            u_keys = sec0["examples"][0]["keys"]
            u_verify = dataset["SC6_SECTION_CHECK_GUIDE"][snum0]["check_a"].split(": ", 1)[-1]
        p2.text(m2 + 1.6, ry + 5.6, f"Unit {u_num_c}: {ch_u['title']}", size=1.60, bold=True, color=INK, max_w=c1_w - 3.0)
        p2.text(m2 + c1_w + 1.6, ry + 5.6, clean_bridges_manipulative_label(unit_methods_map.get(u_num_c, "")), size=1.54, color=SLATE, max_w=c2_w - 3.0)
        p2.draw_keycap_sequence(u_keys, m2 + c1_w + c2_w + 1.6, ry + 3.1, max_w=c3_w - 3.0, h=3.0, gap=0.45)
        p2.para(
            m2 + c1_w + c2_w + c3_w + 1.6,
            ry + 3.2,
            u_verify,
            max_w=c4_w - 3.0,
            size=1.46,
            color=INK,
            leading=1.12,
            max_lines=2,
        )

    bot_y = 233.0
    bot_h = 33.5
    p2.rect(m2, bot_y, uw2, bot_h, fill=WHITE, stroke=INK, r=0.9, line_w=0.28)
    p2.rect(m2, bot_y, uw2, 4.5, fill=SUBTLE_HDR, stroke=INK, r=0.7, line_w=0.22)
    p2.text(
        m2 + 2.4,
        bot_y + 3.1,
        f"32-MODULE 100-POINT MASTERY PROGRESS LOG (CHECK OFF EACH MODULE 1.1–8.4 AS YOU EARN 100 POINTS!)",
        size=1.74,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
        max_w=uw2 - 10.0,
    )
    p2.draw_tutorial_keycap(m2 + uw2 - 5.5, bot_y + 0.45, w=4.0, h=3.5)

    u_col_w = (uw2 - 6.0) / 2.0
    u_row_h = 6.7
    for idx, ch_u in enumerate(chapters):
        uc = idx // 4
        ur = idx % 4
        ux = m2 + 2.2 + uc * (u_col_w + 1.6)
        uy = bot_y + 5.6 + ur * u_row_h
        p2.rect(ux, uy, u_col_w, u_row_h - 0.6, fill=SUBTLE_HDR if ur % 2 == 0 else WHITE, stroke=LIGHT_BORDER, r=0.4, line_w=0.16)
        p2.text(ux + 1.8, uy + 4.1, f"Unit {ch_u['num']}:", size=1.68, bold=True, color=INK)
        sec_checks = "    ".join(f"[ ] Mod {s['sec_num']}" for s in ch_u["sections"])
        p2.text(ux + 18.0, uy + 4.1, sec_checks, size=1.68, bold=True, mono=True, color=TEAL_ACCENT, max_w=u_col_w - 19.5)
    c.showPage()

    def _draw_unit_visual_showcase_card(p: Any, ch_num: int) -> None:
        """Draws a crisp 3-panel Bridges visual diagram showcase on the Unit Story page for visual/geometry/project units."""
        visual_showcase_units = {
            (5, 1): (
                "UNIT 1 VISUAL & STACK MODELS",
                [
                    ("1. 3D Prism Layers (V = B × h)", "Base B = 4 × 3 = 12 cubes/layer\nHeight h = 5 layers -> V = 60\nSC-6: 4 [ENTER] 3 [f][RECT]\n      5 [f][PRISM] -> X: 60"),
                    ("2. Grouping Symbols ( )", "Evaluate inside ( ) first:\n(15 - 3) × 4 = 12 × 4 = 48\nSC-6: 15 [ENTER] 3 [-] 4 [×]\nZero parentheses needed!"),
                    ("3. PRIME-01 Doubling & Ratio Div", "Doubling/Halving: 35×16 = 70×8\nRatio Table: 224 ÷ 8 = 20 + 8 = 28\nSC-6: 224 [ENTER] 8 [g][÷R]"),
                ],
            ),
            (5, 6): (
                "UNIT 6 VISUAL & STACK MODELS",
                [
                    ("1. Quadrant I Coordinate Grid", "Ordered pair (x, y) from (0, 0):\nMove x RIGHT, then y UP.\nCompare patterns: y = 3x"),
                    ("2. Polygon Hierarchy Tree", "Quadrilateral -> Trapezoid ->\nParallelogram -> Rectangle &\nRhombus -> Square (all traits!)"),
                    ("3. Composite Prism Volume", "Slice L-prism into V1 + V2:\nSC-6: l1 [ENTER] w1 [f][RECT]\n      h1 [f][PRISM] -> [+]"),
                ],
            ),
            (5, 8): (
                "UNIT 8 SOLAR HOUSE MODELS",
                [
                    ("1. Sun Angles & Blueprints", "Winter sun = 28° (warms floor)\nSummer sun = 75° (blocked!)\nCheck Area: L [ENTER] W [f][RECT]"),
                    ("2. 3D Cardboard House Volume", "Interior air volume V = B × h:\nl [ENTER] w [f][RECT] h [f][PRISM]\nWall + Roof insulation area"),
                    ("3. Line Plots & Solar kWh", "1/4°C temperature line plots,\nkW = Watts ÷ 1,000, kWh = kW × hr\nPayback = Cost ÷ Annual Savings"),
                ],
            ),
            (4, 5): (
                "UNIT 5 GEOMETRY & ANGLES",
                [
                    ("1. 360° Circle Clock Turns", "Full circle = 360°; 1/2 = 180°;\n1/4 turn = 90°; 1/12 hr = 30°\nProtractor check from 0° ray"),
                    ("2. Polygons & Fold Symmetry", "Parallel vs. perpendicular lines;\nRight, acute & obtuse triangles;\nFold lines of symmetry"),
                    ("3. Area, Perim & Angle Sums", "SC-6: L [ENTER] W [f][RECT]\n-> Y: Perimeter, X: Area!\nComp = 90°, Supp = 180°"),
                ],
            ),
            (3, 6): (
                "UNIT 6 GEOMETRY & AREA",
                [
                    ("1. Polygon & Quad Sort", "Square = 4 right angles + 4 equal\nsides (both rectangle & rhombus!)\nParallelogram = 2 parallel pairs"),
                    ("2. Same Perim vs. Same Area", "Same P=16: 4×4 (A=16) vs 6×2 (A=12)\nSC-6: L [ENTER] W [f][RECT]\n-> Y: Perimeter, X: Area"),
                    ("3. Fractional Shape Areas", "Partition 24-sq-unit rectangle\ninto 4 equal fourths -> 6 sq units\nModel on 84 mm FRAC-01 bars"),
                ],
            ),
            (3, 8): (
                "UNIT 8 BRIDGE DESIGN MODELS",
                [
                    ("1. Paper & Straw Truss Spans", "Folded U-channel side rails +\ntriangle trusses prevent sagging.\nSymmetrical piers: L + Span + R"),
                    ("2. Penny Load Ratio Tables", "PRIME-01 Ratio Table Lid:\n1 cup = 25 pennies ->\n8 cups = 200 pennies"),
                    ("3. 1/4-Inch Line Plots & Area", "Bridge spans to nearest 1/4 in.\nDeck Area & Guardrail Perim:\nSC-6: L [ENTER] W [f][RECT]"),
                ],
            ),
        }
        key = (grade_num, ch_num)
        if key not in visual_showcase_units:
            return
        hdr_txt, panels = visual_showcase_units[key]
        rc_x = 148.1
        rc_y = 29.8
        rc_w = 54.6
        rc_h = 87.2
        p.rect(rc_x, rc_y, rc_w, rc_h, fill=SUBTLE_HDR, stroke=INK, r=0.8, line_w=0.24)
        p.rect(rc_x, rc_y, rc_w, 4.8, fill=BAND_HDR, stroke=INK, r=0.6, line_w=0.22)
        p.text(rc_x + rc_w / 2.0, rc_y + 3.3, hdr_txt, size=1.52, bold=True, mono=True, color=INK, align="center", max_w=rc_w - 2.0)
        py_cur = rc_y + 6.2
        ph_card = 25.4
        for p_title, p_body in panels:
            p.rect(rc_x + 1.6, py_cur, rc_w - 3.2, ph_card, fill=WHITE, stroke=LIGHT_BORDER, r=0.6, line_w=0.20)
            p.rect(rc_x + 1.6, py_cur, rc_w - 3.2, 4.0, fill=bi_wb.M2_BG, stroke=TEAL_ACCENT, r=0.5, line_w=0.18)
            p.text(rc_x + 3.0, py_cur + 2.8, p_title, size=1.50, bold=True, color=TEAL_ACCENT, max_w=rc_w - 6.0)
            ly = py_cur + 6.8
            for ln in p_body.split("\n"):
                is_sc6 = "SC-6:" in ln or "[f]" in ln
                p.text(rc_x + 3.0, ly, ln, size=1.42, bold=is_sc6, mono=is_sc6, color=TEAL_ACCENT if is_sc6 else INK, max_w=rc_w - 6.0)
                ly += 4.3
            py_cur += ph_card + 1.6

    page_num = 3
    for ch in chapters:
        pu = bi_wb.CanvasPage(c, letter)
        bi_wb.draw_unit_story_page(pu, ch, page_num, total_pages)
        sc6_info = meta.get("unit_sc6_modes", {}).get(ch["num"])
        if sc6_info:
            sc6_short, sc6_keys, _ = sc6_info
            clean_tools = clean_bridges_manipulative_label(ch["kit_summary"])
            pu.rect(13.0, 118.2, 189.9, 4.8, fill=SUBTLE_HDR, stroke=LIGHT_BORDER, r=0.6, line_w=0.18)
            pu.text(
                14.6,
                121.5,
                f"Models: {clean_tools}  •  SC-6 Special Modes: {sc6_short}",
                size=1.48,
                bold=True,
                mono=True,
                color=TEAL_ACCENT,
                max_w=132.0,
            )
            pu.draw_keycap_sequence(sc6_keys, 148.5, 119.25, max_w=52.5, h=2.7, gap=0.35)
        _draw_unit_visual_showcase_card(pu, ch["num"])
        c.showPage()
        page_num += 1

        for sec in ch["sections"]:
            pa = bi_wb.CanvasPage(c, letter)
            bi_wb.draw_student_section_page_a(pa, ch, sec, page_num, total_pages)
            if dataset["SECTION_PEDAGOGY"][sec["sec_num"]].get("uses_blocks", True):
                clean_kit_lbl = clean_bridges_manipulative_label(sec["kit_name"]).upper()
                pa.rect(13.3, 55.4, 85.0, 3.3, fill=SUBTLE_HDR, stroke=None)
                pa.text(
                    14.5,
                    58.1,
                    f"BUILD AT BLOCK STATION OR SKETCH MODEL ({clean_kit_lbl}):",
                    size=1.60,
                    bold=True,
                    mono=True,
                    color=TEAL_ACCENT,
                    max_w=83.0,
                )
            c.showPage()
            page_num += 1

            pb = bi_wb.CanvasPage(c, letter)
            bi_wb.draw_student_section_page_b(pb, ch, sec, page_num, total_pages)
            c.showPage()
            page_num += 1

    # Pages 75–104: Complete Back Matter (Appendices A–I)
    bi_wb.draw_student_workbook_back_matter(c, chapters, page_num, total_pages)
    c.save()

    total_a = sum(len(sec["problems"]) for ch in chapters for sec in ch["sections"])
    total_b = sum(len(dataset["SHEET_B_PROBLEMS"][sec["sec_num"]]) for ch in chapters for sec in ch["sections"])
    total_q = sum(len(dataset["UNIT_QUIZZES_DATA"][ch["num"]]["problems"]) for ch in chapters)
    print(
        f"[OK] Built Bridges Grade {grade_num} Interior: {interior_pdf} "
        f"({interior_pdf.stat().st_size / 1024:.1f} KB, pp. i-iv + {total_pages} numbered pages = {total_pages + 4} total pages; "
        f"{len(chapters)} units, {total_secs} modules, {total_a + total_b} practice problems + {total_q} quiz problems)"
    )

    generate_kdp_full_wrap_cover_pdf(cover_pdf, meta["book_id"], interior_pdf_path=interior_pdf, default_pages=108)
    print(f"[OK] Built Bridges Grade {grade_num} KDP Cover: {cover_pdf} ({cover_pdf.stat().st_size / 1024:.1f} KB)")


def generate_5th_grade_teacher_preview_10pp() -> None:
    """
    Builds a ready-to-print 10-page 5th-Grade Teacher Preview & Classroom Work Place Station Sampler
    (Book-Bridges-5th-Grade-Teacher-Preview-10pp.pdf) designed to be printed on paper and sent with
    one physical set of blocks to a 5th-grade Bridges in Mathematics teacher:
      - Page 1: Dear 5th-Grade Bridges Teacher — How One Set of Blocks Works in a 30-Student Classroom
      - Page 2: 5th-Grade Bridges Module Crosswalk & Two-Way (+10 / +20) Work Place Station Guide
      - Page 3: Sample 5th-Grade Unit Story Opener (Unit 5: Primes, Tape Comparisons, Doubling/Halving & LCD)
      - Pages 4–5: Sample Lesson 1 Practice A & B (Prime Factor Towers — Doubling & Halving, Over ×99 & Half-of-Ten)
      - Pages 6–7: Sample Lesson 2 Practice A & B (5-Column Ratio Table Lid — Partial Quotients & Remainders)
      - Page 8: Sample Lesson 3 Practice A (Docked Decimal Place Value Tray — Decimal Give/Take & Placeholder 0s)
      - Page 9: Sample Lesson 4 Practice A (84 mm Fraction Bars & Comparator Lid — Mixed-Number Regrouping & LCD)
      - Page 10: Complete Teacher Answer Key, Worked Paper Setups, SC-6 Self-Check Keystrokes & 15-Min Trial Guide
    """
    dataset = BLOCKS_DATASET
    meta = GRADE_BOOK_META[35]
    chapters = dataset["CHAPTERS_DATA"]
    clean_titles = dataset["CLEAN_TITLES"]
    starters = dataset["STARTER_SCAFFOLDS"]
    diag_map = dataset["DIAG_MAP"]

    def _clean_section_title(sec_num: str, raw_title: str) -> str:
        return clean_titles.get(sec_num, raw_title)

    def _get_starter_scaffold(sec_num: str, sheet_type: str, prob_num: int) -> str:
        tup = starters.get(sec_num)
        if not tup:
            return ""
        if sheet_type == "A" and prob_num == 1:
            return tup[0]
        if sheet_type == "A" and prob_num == 2:
            return tup[1]
        if sheet_type == "B" and prob_num == 1:
            return tup[2]
        if sheet_type == "B" and prob_num == 2:
            return tup[3]
        return ""

    def _draw_organizer(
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
        d_key = diag_map.get(sec_num, "1.2")
        draw_bridges_workspace_organizer(p, sec_num, sheet_type, prob_num, px, py, col_w, row_h, prob_prompt, diag_key=d_key)

    # Bind BLOCKS_DATASET into bi_wb for rendering the sample pages
    bi_wb.clean_manipulative_label = clean_bridges_manipulative_label
    bi_wb.CHAPTERS_DATA = chapters
    bi_wb.SECTION_PEDAGOGY = dataset["SECTION_PEDAGOGY"]
    bi_wb.UNIT_STORIES = dataset["UNIT_STORIES"]
    bi_wb.SECTION_STORY_PARAGRAPHS = dataset["SECTION_STORY_PARAGRAPHS"]
    bi_wb.SC6_SECTION_CHECK_GUIDE = dataset["SC6_SECTION_CHECK_GUIDE"]
    bi_wb.SHEET_B_PROBLEMS = dataset["SHEET_B_PROBLEMS"]
    bi_wb.MULTI_METHOD_BLOCK_NOTES = dataset["MULTI_METHOD_BLOCK_NOTES"]
    bi_wb.COMMON_TRAPS = dataset["COMMON_TRAPS"]
    bi_wb.SECTION_TEKS = dataset["SECTION_TEKS"]
    bi_wb.UNIT_QUIZZES_DATA = dataset["UNIT_QUIZZES_DATA"]
    bi_wb.UNIT_COACH_TRIAD = dataset["UNIT_COACH_TRIAD"]
    bi_wb.draw_section_concept_diagram = draw_bridges_concept_diagram
    bi_wb.draw_problem_workspace_organizer = _draw_organizer
    bi_wb.format_tutor_solution_step = format_tutor_solution_step
    bi_wb.parse_tutor_setup_and_keys = parse_tutor_setup_and_keys
    bi_wb.clean_ex1_problem = lambda s, p: p
    bi_wb.clean_ex1_ans = lambda s, a: a
    bi_wb.clean_sheet_a_prompt = lambda s, n, p: p
    bi_wb.clean_section_title = _clean_section_title
    bi_wb.get_starter_scaffold = _get_starter_scaffold

    KDP_OUT_DIR.mkdir(parents=True, exist_ok=True)
    preview_pdf = KDP_OUT_DIR / "Book-Bridges-5th-Grade-Teacher-Preview-10pp.pdf"
    c = canvas.Canvas(str(preview_pdf), pagesize=letter)
    c.setTitle("Bridges in Mathematics Grade 5 — 10-Page Teacher Preview & 1-Kit Classroom Station Guide")

    CanvasPage = bi_wb.CanvasPage
    INK = bi_wb.INK
    SLATE = bi_wb.SLATE
    MUTED = bi_wb.MUTED
    BORDER = bi_wb.BORDER
    LIGHT_BORDER = bi_wb.LIGHT_BORDER
    SUBTLE_HDR = bi_wb.SUBTLE_HDR
    BAND_HDR = bi_wb.BAND_HDR
    M1_BG = bi_wb.M1_BG
    M2_BG = bi_wb.M2_BG
    WHITE = bi_wb.WHITE
    TEAL_ACCENT = bi_wb.TEAL_ACCENT
    ASSETS_MANUALS_DIR = bi_wb.ASSETS_MANUALS_DIR

    total_pages = 10
    margin = 12.0
    uw = (letter[0] / mm) - 2 * margin

    # =========================================================
    # PAGE 1 OF 10: DEAR 5TH-GRADE BRIDGES TEACHER — HOW 1 KIT WORKS IN YOUR CLASSROOM
    # =========================================================
    p1 = CanvasPage(c, letter)
    p1.text(
        margin,
        12.5,
        "BRIDGES IN MATHEMATICS GRADE 5  •  10-PAGE TEACHER PREVIEW & 1-KIT CLASSROOM STATION SAMPLER",
        size=2.05,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
    )
    p1.text(
        margin,
        18.8,
        "How One Set of Blocks Works in a 30-Student Bridges Classroom",
        size=4.15,
        bold=True,
        color=INK,
        max_w=uw,
    )
    p1.text(
        margin,
        23.2,
        "A colleague-to-colleague preview designed to be tested at a single Work Place station or under your document camera",
        size=1.88,
        bold=True,
        color=SLATE,
        max_w=uw,
    )
    p1.line(margin, 24.8, margin + uw, 24.8, color=INK, width=0.45)

    # Box 1: Why we built this & 3 ways to use 1 kit
    p1.rect(margin, 26.8, uw, 54.0, fill=WHITE, stroke=INK, r=1.0, line_w=0.28)
    p1.rect(margin, 26.8, uw, 5.0, fill=BAND_HDR, stroke=INK, r=0.8, line_w=0.24)
    p1.text(
        margin + 2.8,
        30.4,
        "1. YOU DO NOT NEED 30 BLOCK KITS — 3 WAYS TO USE THIS SINGLE SAMPLE KIT TOMORROW",
        size=1.82,
        bold=True,
        mono=True,
        color=INK,
    )
    intro_p = (
        "Every 5th-grade Bridges teacher knows the moment a visual model clicks for some students while others fall back on "
        "fragile shortcuts ('double both numbers in 35 × 16', 'drop the 6 down in 8.5 - 3.46', or 'borrow a 10 in 4 1/4 - 1 5/6'). "
        "We designed these worksheets around a 'Build It or Sketch It' structure so a single set of blocks serves your whole room:"
    )
    p1.para(margin + 3.0, 35.0, intro_p, max_w=uw - 6.0, size=1.82, color=INK, leading=1.20, max_lines=3)

    ways_3 = [
        (
            "A. 3-Min Document-Camera Launch",
            "Place 1 tray under your doc-cam during Problems & Investigations. Move one [2] block from 16 to 35 (70 × 8 = 560) so all 30 kids see the invariant before sketching on paper.",
        ),
        (
            "B. 4-Student Work Place Station",
            "Put the block kit at one Work Place table. The 4 students at the station build Way 1 with blocks while the other 26 students sketch Way 1 on the printed graphic organizers!",
        ),
        (
            "C. Tier 2 Small-Group Kidney Table",
            "Keep the kit at your small-group table for the 3–5 students who need to physically fill empty decimal sockets with [0] blocks or unbundle an 84 mm Whole bar into 12/12.",
        ),
    ]
    cw3 = (uw - 8.0) / 3.0
    for idx_w, (wt, wb) in enumerate(ways_3):
        wx = margin + 2.5 + idx_w * (cw3 + 1.5)
        p1.rect(wx, 48.0, cw3, 30.5, fill=SUBTLE_HDR, stroke=TEAL_ACCENT, r=0.8, line_w=0.22)
        p1.rect(wx, 48.0, cw3, 4.6, fill=M2_BG, stroke=TEAL_ACCENT, r=0.6, line_w=0.18)
        p1.text(wx + 2.2, 51.2, wt, size=1.68, bold=True, color=TEAL_ACCENT, max_w=cw3 - 4.4)
        p1.para(wx + 2.2, 56.0, wb, max_w=cw3 - 4.4, size=1.64, color=INK, leading=1.18, max_lines=6)

    # Box 2: Visual Showcase of the 3 Block Kits
    p1.rect(margin, 83.2, uw, 29.5, fill=SUBTLE_HDR, stroke=BORDER, r=1.0, line_w=0.24)
    p1.text(
        margin + 3.0,
        87.2,
        "2. HOW THE PHYSICAL BLOCK CONSTRAINTS MAKE 5TH-GRADE BRIDGES INVARIANTS TANGIBLE",
        size=1.82,
        bold=True,
        mono=True,
        color=INK,
    )
    showcase = [
        ("prime_studio_commutativity.png", "Prime Towers (Doubling/Halving)"),
        ("prime_lcm_gcd_venn.png", "5-Col Ratio & Tape Lid"),
        ("place_value_regrouping.png", "Whole & Docked Decimal Tray"),
        ("fraction_studio_common_denominator.png", "84 mm Fraction Bars (LCD)"),
        ("fraction_studio_twin_comparator.png", "Twin Comparator Lid"),
    ]
    sw_w = (uw - 10.0) / 5.0
    for idx, (png_name, cap) in enumerate(showcase):
        sx = margin + 2.0 + idx * sw_w
        p1.rect(sx + 1.0, 89.0, sw_w - 2.0, 18.2, fill=WHITE, stroke=LIGHT_BORDER, r=0.8, line_w=0.2)
        p1.image(ASSETS_MANUALS_DIR / png_name, sx + 2.0, 89.8, sw_w - 4.0, 16.6)
        p1.text(sx + sw_w / 2.0, 110.4, cap, size=1.58, bold=True, color=SLATE, align="center", max_w=sw_w - 1.0)

    # Box 3: 4 Classic 5th-Grade Misconceptions Fixed by Physical Invariants
    p1.rect(margin, 115.0, uw, 92.0, fill=WHITE, stroke=INK, r=1.0, line_w=0.28)
    p1.rect(margin, 115.0, uw, 5.0, fill=BAND_HDR, stroke=INK, r=0.8, line_w=0.24)
    p1.text(
        margin + 2.8,
        118.6,
        "3. FOUR CLASSIC 5TH-GRADE MISCONCEPTIONS THAT DISAPPEAR WHEN STUDENTS TOUCH THE BLOCKS",
        size=1.82,
        bold=True,
        mono=True,
        color=INK,
    )
    mis_rows = [
        (
            "Sample 1 (pp. 4–5)\nBridges G5 U1 M3 & U4 M1",
            "Doubling BOTH Factors:\nWriting 35 × 16 = 70 × 32",
            "Why the Prime Factor Towers Cure It: Students build 35 = [5][7] and 16 = [2][2][2][2] without reaching back into the box. To double 35 to 70, that [2] block MUST come off the top of 16 (leaving 8) -> 70 × 8 = 560!",
        ),
        (
            "Sample 2 (pp. 6–7)\nBridges G5 U1 M4 & U4 M4",
            "Long-Division Guesswork &\nDropping Remainder Context",
            "Why the 5-Column Ratio Lid Cures It: Students place (1 box, 16 books) in Col 1 and build friendly landmark columns (×10=160, ×20=320, ×5=80, ×4=64) across (A2,B2)..(A5,B5). Row A quotients stay locked above Row B products!",
        ),
        (
            "Sample 3 (p. 8)\nBridges G5 U3 M2–M4",
            "Dropping the 6 Straight Down\nin 8.5 - 3.46 -> 5.41",
            "Why the Docked Decimal Tray Cures It: Docking the Decimal Tray at the raised decimal point (•) puts [8].[5] above [3].[4][6]. The empty Hundredths socket above [6] visibly demands a placeholder [0] block (8.50 - 3.46 = 5.04)!",
        ),
        (
            "Sample 4 (p. 9)\nBridges G5 U2 M3 & U5 M4",
            "Borrowing Base-10 '10' in\n4 1/4 - 1 5/6 -> '3 13/12'",
            "Why the 84 mm Fraction Bars Cure It: Trading one 84.0 mm 1-Whole bar for twelfths physically yields twelve 7.0 mm (1/12) bars—so 4 3/12 visibly becomes 3 15/12 (never 3 13/12), and 3 15/12 - 1 10/12 = 2 5/12!",
        ),
    ]
    my = 122.0
    for s_tag, m_err, m_fix in mis_rows:
        p1.rect(margin + 2.5, my, uw - 5.0, 19.8, fill=SUBTLE_HDR if int(my) % 2 == 0 else WHITE, stroke=LIGHT_BORDER, r=0.6, line_w=0.20)
        p1.para(margin + 4.2, my + 4.5, s_tag, max_w=38.0, size=1.62, bold=True, mono=True, color=TEAL_ACCENT, leading=1.20, max_lines=3)
        p1.para(margin + 44.0, my + 4.5, m_err, max_w=44.0, size=1.68, bold=True, color=INK, leading=1.20, max_lines=3)
        p1.para(margin + 90.0, my + 4.2, m_fix, max_w=uw - 94.0, size=1.65, color=INK, leading=1.18, max_lines=4)
        my += 20.8

    # Box 4: Why the Calculator / Web Simulator is Strictly for Self-Check After Solving by Hand
    p1.rect(margin, 209.5, uw, 54.0, fill=M2_BG, stroke=TEAL_ACCENT, r=1.0, line_w=0.28)
    p1.text(
        margin + 3.2,
        214.5,
        "4. WHY THE CALCULATOR (OR FREE WEB SIMULATOR) IS STRICTLY FOR SELF-CHECK AFTER SOLVING BY HAND",
        size=1.82,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
    )
    calc_bullets = [
        "• Never a Shortcut Around Paper Thinking: Students earn points ONLY for their written Bridges models in the workspace boxes (+10 pts for 1 Way, +20 pts for 2 Ways). The calculator is used afterward to verify why their strategy worked.",
        "• Dedicated Bridges Verification Modes: Unlike a standard 1-line calculator (which turns 475 ÷ 16 into 29.6875), the SC-6 and free web simulator (https://stackcalc.io) include [g][÷R] Quotient & Remainder (Y=11, X=29), [f][LINE] Open Number Line jump animations, [g][a:b] Ratio Tables, [≠] Equality Balance tests (proving 35×16 = 70×8), and Two-Dot Fractions ([.]n[.]d).",
        "• What Is Inside This 10-Page Packet: Page 2 shows the Two-Way Station Guide; Page 3 shows a 5th-Grade Unit Story Opener; Pages 4–9 give 6 ready-to-photocopy 5th-grade worksheets across all 3 block types; Page 10 has the complete Teacher Answer Key!",
    ]
    cy_b = 219.5
    for cb in calc_bullets:
        cy_b = p1.para(margin + 3.2, cy_b, cb, max_w=uw - 6.4, size=1.68, color=INK, leading=1.18, max_lines=3)
        cy_b += 1.6

    p1.text(margin, p1.h - 8.2, "StackCalc Learning Lab  •  Bridges in Mathematics Grade 5 Teacher Preview & 1-Kit Classroom Guide", size=1.85, mono=True, color=MUTED)
    p1.text(margin + uw, p1.h - 8.2, f"Page 1 of {total_pages}", size=1.88, bold=True, mono=True, color=INK, align="right")
    c.showPage()

    # =========================================================
    # PAGE 2 OF 10: TWO-METHOD MASTERY SCORING & 5TH-GRADE BRIDGES WORK-CHECK GUIDE
    # =========================================================
    p2 = CanvasPage(c, letter)
    bi_wb.draw_token_scoring_guide_page(p2, chapters, page_label=f"Page 2 of {total_pages}")
    m2 = 11.0
    uw2 = p2.w - 2 * m2
    p2.rect(m2 - 1.0, 145.0, uw2 + 2.0, 122.5, fill=WHITE, stroke=None)
    tbl_y = 145.8
    tbl_h = 86.0
    p2.rect(m2, tbl_y, uw2, tbl_h, fill=WHITE, stroke=INK, r=0.9, line_w=0.28)
    p2.rect(m2, tbl_y, uw2, 4.8, fill=BAND_HDR, stroke=INK, r=0.7, line_w=0.25)
    p2.text(
        m2 + 2.4,
        tbl_y + 3.3,
        "MASTER SC-6 CALCULATOR WORK-CHECK CHEAT SHEET (BRIDGES GRADE 3–5 UNITS 1–8: SOLVE BY HAND FIRST!)",
        size=1.78,
        bold=True,
        mono=True,
        color=INK,
    )
    col1_x = m2 + 2.0
    col2_x = m2 + 52.0
    col3_x = m2 + 100.0
    col4_x = m2 + 154.0
    p2.rect(m2, tbl_y + 4.8, uw2, 3.8, fill=SUBTLE_HDR, stroke=LIGHT_BORDER, line_w=0.18)
    p2.text(col1_x, tbl_y + 7.4, "BRIDGES UNIT & GRADE 5 FOCUS", size=1.52, bold=True, mono=True, color=INK)
    p2.text(col2_x, tbl_y + 7.4, "BRIDGES VISUAL MODELS (2 WAYS)", size=1.52, bold=True, mono=True, color=INK)
    p2.text(col3_x, tbl_y + 7.4, "EXAMPLE SC-6 CHECK KEYS", size=1.52, bold=True, mono=True, color=INK)
    p2.text(col4_x, tbl_y + 7.4, "WHAT TO VERIFY ON THE SC-6 STACK", size=1.52, bold=True, mono=True, color=INK)

    row_y0 = tbl_y + 8.6
    row_h2 = (tbl_h - 8.6) / 8.0
    unit_sc6_modes = meta.get("unit_sc6_modes", {})
    for idx, ch_u in enumerate(chapters):
        ry = row_y0 + idx * row_h2
        p2.rect(m2, ry, uw2, row_h2, fill=WHITE if idx % 2 == 0 else SUBTLE_HDR, stroke=LIGHT_BORDER, line_w=0.16)
        p2.text(col1_x, ry + 5.8, f"Unit {ch_u['num']}: {ch_u['title']}", size=1.58, bold=True, color=INK, max_w=48.0)
        m_sum = clean_bridges_manipulative_label(meta["unit_methods_summary"].get(ch_u["num"], ""))
        p2.text(col2_x, ry + 5.8, m_sum, size=1.52, color=SLATE, max_w=46.0)
        sc6_info = unit_sc6_modes.get(ch_u["num"])
        ex_keys = sc6_info[1] if sc6_info else ch_u["sections"][0]["examples"][0]["keys"]
        p2.draw_keycap_sequence(ex_keys, col3_x, ry + 2.8, max_w=51.5, h=2.75, gap=0.40)
        chk_short = sc6_info[2] if sc6_info else ""
        p2.para(col4_x, ry + 2.4, chk_short, max_w=uw2 - 155.5, size=1.36, color=INK, leading=1.12, max_lines=2)

    bot_y = 233.0
    bot_h = 33.5
    p2.rect(m2, bot_y, uw2, bot_h, fill=WHITE, stroke=INK, r=0.9, line_w=0.28)
    p2.rect(m2, bot_y, uw2, 4.5, fill=SUBTLE_HDR, stroke=INK, r=0.7, line_w=0.22)
    p2.text(
        m2 + 2.4,
        bot_y + 3.1,
        "6 SAMPLE WORKSHEETS IN THIS PACKET (PAGES 4–9) — TEST ONE LESSON AT A WORK PLACE STATION!",
        size=1.74,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
        max_w=uw2 - 10.0,
    )
    sample_guide_rows = [
        ("Pages 4–5 (Sec 5.3 A & B):", "Prime Factor Towers — Doubling & Halving (35×16 = 70×8), Over Strategy (99×42) & Five-is-Half-of-Ten (Bridges G5 U1 M3 & U4 M1)"),
        ("Pages 6–7 (Sec 6.4 A & B):", "5-Column Ratio Table Lid — Multi-Digit Partial Quotients & Remainder Interpretation (475÷16 & 1,344÷28) (Bridges G5 U1 M4 & U4 M4)"),
        ("Page 8 (Sec 3.4 A):", "Docked Decimal Place Value Tray — Decimal Give & Take (4.98+3.65) & Equalizing Thousandths with [0] Blocks (8.50-3.46) (Bridges G5 U3 M3–M4)"),
        ("Page 9 (Sec 8.2 A) + Key (p. 10):", "84 mm Fraction Bars & Comparator Lid — Mixed-Number Regrouping (4 1/4 - 1 5/6) & Double Number Lines (Bridges G5 U2 M3) + Full Teacher Answer Key"),
    ]
    sy_g = bot_y + 6.0
    for s_lbl, s_desc in sample_guide_rows:
        p2.rect(m2 + 2.0, sy_g, uw2 - 4.0, 6.0, fill=SUBTLE_HDR if int(sy_g) % 2 == 0 else WHITE, stroke=LIGHT_BORDER, r=0.4, line_w=0.16)
        p2.text(m2 + 3.5, sy_g + 4.1, s_lbl, size=1.62, bold=True, color=INK)
        p2.text(m2 + 54.0, sy_g + 4.1, s_desc, size=1.55, color=TEAL_ACCENT, max_w=uw2 - 57.0)
        sy_g += 6.7
    c.showPage()

    # =========================================================
    # PAGE 3 OF 10: SAMPLE 5TH-GRADE UNIT STORY OPENER (UNIT 5)
    # =========================================================
    ch5 = next(ch for ch in chapters if ch["num"] == 5)
    p3 = CanvasPage(c, letter)
    bi_wb.draw_unit_story_page(p3, ch5, 3, total_pages)
    sc6_info5 = meta["unit_sc6_modes"][5]
    clean_tools5 = clean_bridges_manipulative_label(ch5["kit_summary"])
    p3.rect(13.0, 118.2, 189.9, 4.8, fill=SUBTLE_HDR, stroke=LIGHT_BORDER, r=0.6, line_w=0.18)
    p3.text(
        14.6,
        121.5,
        f"Models: {clean_tools5}  •  SC-6 Special Modes: {sc6_info5[0]}",
        size=1.48,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
        max_w=132.0,
    )
    p3.draw_keycap_sequence(sc6_info5[1], 148.5, 119.25, max_w=52.5, h=2.7, gap=0.35)
    c.showPage()

    # Helper to find (chapter, section) by sec_num
    def _find_ch_sec(snum: str):
        for ch_cur in chapters:
            for sec_cur in ch_cur["sections"]:
                if sec_cur["sec_num"] == snum:
                    return ch_cur, sec_cur
        raise KeyError(snum)

    # =========================================================
    # PAGES 4–5: SAMPLE LESSON 1 — SECTION 5.3 PRACTICE A & PRACTICE B (PRIME FACTOR TOWERS)
    # PAGES 6–7: SAMPLE LESSON 2 — SECTION 6.4 PRACTICE A & PRACTICE B (5-COLUMN RATIO TABLE LID)
    # PAGE 8:    SAMPLE LESSON 3 — SECTION 3.4 PRACTICE A (DOCKED DECIMAL PLACE VALUE TRAY)
    # PAGE 9:    SAMPLE LESSON 4 — SECTION 8.2 PRACTICE A (84 MM FRACTION BARS & COMPARATOR LID)
    # =========================================================
    sample_pages_spec = [
        ("5.3", "A", 4),
        ("5.3", "B", 5),
        ("6.4", "A", 6),
        ("6.4", "B", 7),
        ("3.4", "A", 8),
        ("8.2", "A", 9),
    ]
    for snum, side, pg_cur in sample_pages_spec:
        ch_cur, sec_cur = _find_ch_sec(snum)
        ps = CanvasPage(c, letter)
        if side == "A":
            bi_wb.draw_student_section_page_a(ps, ch_cur, sec_cur, pg_cur, total_pages)
            clean_kit_lbl = clean_bridges_manipulative_label(sec_cur["kit_name"]).upper()
            ps.rect(13.3, 55.4, 85.0, 3.3, fill=SUBTLE_HDR, stroke=None)
            ps.text(
                14.5,
                58.1,
                f"BUILD AT BLOCK STATION OR SKETCH MODEL ({clean_kit_lbl}):",
                size=1.60,
                bold=True,
                mono=True,
                color=TEAL_ACCENT,
                max_w=83.0,
            )
        else:
            bi_wb.draw_student_section_page_b(ps, ch_cur, sec_cur, pg_cur, total_pages)
        c.showPage()

    # =========================================================
    # PAGE 10 OF 10: COMPLETE TEACHER ANSWER KEY & WORKED SETUPS FOR PAGES 4–9
    # =========================================================
    p10 = CanvasPage(c, letter)
    m10 = 10.0
    uw10 = p10.w - 2 * m10
    p10.text(
        m10,
        11.6,
        "TEACHER PREVIEW ANSWER KEY  •  COMPLETE WORKED SETUPS & SC-6 SELF-CHECK KEYSTROKES (PAGES 4–9)",
        size=2.0,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
    )
    p10.text(
        m10,
        17.2,
        "Teacher Answer Key: Worked Paper Setups & Station Check Guide",
        size=4.0,
        bold=True,
        color=INK,
        max_w=uw10,
    )
    p10.text(
        m10,
        21.2,
        "Complete answers, paper strategy setups, and SC-6 verification keystrokes for all 6 sample worksheets (60 problems)",
        size=1.82,
        bold=True,
        color=SLATE,
        max_w=uw10,
    )
    p10.line(m10, 22.6, m10 + uw10, 22.6, color=INK, width=0.45)

    # 3 Bands:
    # Band 1: Sec 5.3 Practice A (p.4) & Practice B (p.5)
    # Band 2: Sec 6.4 Practice A (p.6) & Practice B (p.7)
    # Band 3: Sec 3.4 Practice A (p.8) & Sec 8.2 Practice A (p.9)
    bands_spec = [
        (
            "SAMPLE LESSON 1 (PP. 4–5): SEC 5.3 — DOUBLING & HALVING, OVER (×99) & HALF-OF-TEN (PRIME FACTOR TOWERS)",
            ("5.3", "A", "PRACTICE A (p.4): KEY IDEAS (#1-#10)"),
            ("5.3", "B", "PRACTICE B (p.5): REAL LIFE (#1-#10)"),
        ),
        (
            "SAMPLE LESSON 2 (PP. 6–7): SEC 6.4 — MULTI-DIGIT DIVISION & PARTIAL QUOTIENTS (5-COLUMN RATIO TABLE LID)",
            ("6.4", "A", "PRACTICE A (p.6): KEY IDEAS (#1-#10)"),
            ("6.4", "B", "PRACTICE B (p.7): REAL LIFE (#1-#10)"),
        ),
        (
            "SAMPLE LESSONS 3 & 4 (PP. 8–9): SEC 3.4 DECIMALS (PLACE VALUE TRAY) & SEC 8.2 FRACTIONS (84 MM BARS)",
            ("3.4", "A", "SEC 3.4 PRACTICE A (p.8): DECIMALS (#1-#10)"),
            ("8.2", "A", "SEC 8.2 PRACTICE A (p.9): FRACTIONS (#1-#10)"),
        ),
    ]

    band_h = 68.0
    band_gap = 2.2
    half_w10 = uw10 / 2.0
    qcol_w10 = half_w10 / 2.0

    for b_idx, (band_title, left_spec, right_spec) in enumerate(bands_spec):
        sy = 24.5 + b_idx * (band_h + band_gap)
        p10.rect(m10, sy, uw10, band_h, fill=WHITE, stroke=INK, r=0.8, line_w=0.28)
        p10.rect(m10, sy, uw10, 4.6, fill=BAND_HDR, stroke=INK, r=0.6, line_w=0.25)
        p10.text(m10 + 2.0, sy + 3.2, band_title, size=1.70, bold=True, mono=True, color=INK, max_w=uw10 - 4.0)

        sub_y = sy + 4.6
        sub_h = 3.4
        p10.rect(m10, sub_y, half_w10, sub_h, fill=M1_BG, stroke=LIGHT_BORDER, line_w=0.18)
        p10.rect(m10 + half_w10, sub_y, half_w10, sub_h, fill=M2_BG, stroke=LIGHT_BORDER, line_w=0.18)

        l_snum, l_side, l_hdr = left_spec
        r_snum, r_side, r_hdr = right_spec
        _, l_sec = _find_ch_sec(l_snum)
        _, r_sec = _find_ch_sec(r_snum)

        l_probs = l_sec["problems"][:10] if l_side == "A" else dataset["SHEET_B_PROBLEMS"][l_snum][:10]
        r_probs = r_sec["problems"][:10] if r_side == "A" else dataset["SHEET_B_PROBLEMS"][r_snum][:10]
        l_ex_ans = l_sec["examples"][0]["ans"] if l_side == "A" else dataset["SECTION_PEDAGOGY"][l_snum]["ex2"]["ans"]
        r_ex_ans = r_sec["examples"][0]["ans"] if r_side == "A" else dataset["SECTION_PEDAGOGY"][r_snum]["ex2"]["ans"]

        p10.text(m10 + 1.8, sub_y + 2.45, l_hdr, size=1.50, bold=True, mono=True, color=INK, max_w=52.0)
        p10.text(m10 + half_w10 - 1.8, sub_y + 2.45, f"Ex: {l_ex_ans}", size=1.45, bold=True, mono=True, color=TEAL_ACCENT, align="right", max_w=42.0)
        p10.text(m10 + half_w10 + 1.8, sub_y + 2.45, r_hdr, size=1.50, bold=True, mono=True, color=TEAL_ACCENT, max_w=52.0)
        p10.text(m10 + uw10 - 1.8, sub_y + 2.45, f"Ex: {r_ex_ans}", size=1.45, bold=True, mono=True, color=INK, align="right", max_w=42.0)

        grid_y = sub_y + sub_h
        grid_h = band_h - 8.0
        row_h = grid_h / 5.0
        p10.line(m10 + half_w10, sy + 4.6, m10 + half_w10, sy + band_h, color=INK, width=0.3)
        p10.line(m10 + qcol_w10, grid_y, m10 + qcol_w10, sy + band_h, color=LIGHT_BORDER, width=0.18)
        p10.line(m10 + half_w10 + qcol_w10, grid_y, m10 + half_w10 + qcol_w10, sy + band_h, color=LIGHT_BORDER, width=0.18)

        for r in range(5):
            cy = grid_y + r * row_h
            if r > 0:
                p10.line(m10, cy, m10 + uw10, cy, color=LIGHT_BORDER, width=0.16)
            for c_i in range(2):
                p_idx = r * 2 + c_i
                # Left side cell
                lp = l_probs[p_idx]
                ax = m10 + c_i * qcol_w10
                l_setup, l_keys = parse_tutor_setup_and_keys(l_snum, lp)
                l_line1 = f"{l_side}{lp['num']}: {lp['ans']}"
                if l_setup and l_setup != lp["ans"] and len(lp["ans"]) + len(l_setup) <= 56:
                    l_line1 = f"{l_side}{lp['num']}: {lp['ans']} ({l_setup})"
                p10.text(ax + 1.3, cy + row_h * 0.43, l_line1, size=1.60, bold=True, color=INK, max_w=qcol_w10 - 2.4)
                p10.text(ax + 1.3, cy + row_h * 0.82, f"Check: {l_keys.replace('[ENTER]', '[ENT]')}", size=1.36, mono=True, color=SLATE, max_w=qcol_w10 - 2.4)

                # Right side cell
                rp = r_probs[p_idx]
                bx = m10 + half_w10 + c_i * qcol_w10
                r_setup, r_keys = parse_tutor_setup_and_keys(r_snum, rp)
                r_line1 = f"{r_side}{rp['num']}: {rp['ans']}"
                if r_setup and r_setup != rp["ans"] and len(rp["ans"]) + len(r_setup) <= 56:
                    r_line1 = f"{r_side}{rp['num']}: {rp['ans']} ({r_setup})"
                p10.text(bx + 1.3, cy + row_h * 0.43, r_line1, size=1.60, bold=True, color=INK, max_w=qcol_w10 - 2.4)
                p10.text(bx + 1.3, cy + row_h * 0.82, f"Check: {r_keys.replace('[ENTER]', '[ENT]')}", size=1.36, mono=True, color=SLATE, max_w=qcol_w10 - 2.4)

    # Bottom Quick-Start Trial Card
    trial_y = 235.5
    p10.rect(m10, trial_y, uw10, 29.5, fill=M2_BG, stroke=TEAL_ACCENT, r=0.9, line_w=0.28)
    p10.text(
        m10 + 3.0,
        trial_y + 4.8,
        "15-MINUTE CLASSROOM TRIAL CHECKLIST — TRY THIS WITH ONE SET OF BLOCKS TOMORROW!",
        size=1.80,
        bold=True,
        mono=True,
        color=TEAL_ACCENT,
    )
    p10.text(
        m10 + 3.0,
        trial_y + 10.5,
        "1. Pick ONE sample worksheet from Pages 4–9 that matches your current or upcoming Bridges unit (e.g., Page 4 for Doubling & Halving or Page 8 for Decimals).",
        size=1.68,
        color=INK,
        max_w=uw10 - 6.0,
    )
    p10.text(
        m10 + 3.0,
        trial_y + 16.0,
        "2. Model the Worked Example under your document camera with the blocks in 3 minutes (or place the blocks at a 4-student Work Place table).",
        size=1.68,
        color=INK,
        max_w=uw10 - 6.0,
    )
    p10.text(
        m10 + 3.0,
        trial_y + 21.5,
        "3. Let students solve any 5 problems in 2 Ways (+20 pts each = 100 pts!) and self-check at the SC-6 or free web simulator (https://stackcalc.io).",
        size=1.68,
        bold=True,
        color=INK,
        max_w=uw10 - 6.0,
    )
    p10.text(
        m10 + 3.0,
        trial_y + 26.8,
        "Full 108-Page Workbooks (32 Lessons, 640 Problems & 8 Paper Unit Quizzes per Book): Bridges 3D Blocks Lab + Grade 3, Grade 4 & Grade 5 Editions.",
        size=1.58,
        mono=True,
        color=TEAL_ACCENT,
        max_w=uw10 - 6.0,
    )

    p10.text(m10, p10.h - 8.2, "StackCalc Learning Lab  •  Bridges in Mathematics Grade 5 Teacher Preview — Complete Sample Answer Key", size=1.85, mono=True, color=MUTED)
    p10.text(m10 + uw10, p10.h - 8.2, f"Page 10 of {total_pages}", size=1.88, bold=True, mono=True, color=INK, align="right")
    c.showPage()
    c.save()
    print(f"[OK] Built 10-Page 5th-Grade Teacher Preview PDF: {preview_pdf} ({preview_pdf.stat().st_size / 1024:.1f} KB, 10 pages)")


def main() -> None:
    for ds in (BLOCKS_DATASET, G3_DATASET, G4_DATASET, G5_DATASET):
        configure_and_build_grade_book(ds)
    generate_5th_grade_teacher_preview_10pp()


if __name__ == "__main__":
    main()
