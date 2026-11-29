#!/usr/bin/env python3
"""
Compiler & Diagram Dispatcher for the 3-Book Bridges in Mathematics Series (Grades 3, 4, and 5).
Each book covers all 8 Official Bridges Units × 4 Modules per Unit = 32 Sections (1.1–8.4)
in exact Bridges unit and module order.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Tuple

from bridges_sc6_diagrams import (
    draw_problem_workspace_organizer as _base_draw_organizer,
    draw_section_concept_diagram as _base_draw_diagram,
    format_tutor_solution_step as _base_format_tutor_step,
    parse_tutor_setup_and_keys as _base_parse_tutor_keys,
)


def scrub_sku_jargon(text: str) -> str:
    """Removes internal catalog SKU codes (PLACE-01, PRIME-01, FRAC-01) from student-facing text while preserving natural block names."""
    if not text or not isinstance(text, str):
        return text
    s = text
    replacements = [
        ("PLACE-01 Decimal Tray", "Decimal Place Value Tray"),
        ("PLACE-01 Whole-Number Tray", "Place Value Tray"),
        ("PLACE-01 6-Col Tray", "6-Column Place Value Tray"),
        ("PLACE-01 Tray", "Place Value Tray"),
        ("PLACE-01 tray", "Place Value tray"),
        ("PLACE-01 Blocks", "Place Value Blocks"),
        ("PLACE-01 blocks", "Place Value blocks"),
        ("PLACE-01 regrouping", "place-value regrouping"),
        ("PLACE-01 Constant Difference", "Tray Constant Difference"),
        ("PLACE-01 Tens-Socket", "Tray Tens-Socket"),
        ("PLACE-01 Socket Shift", "Tray Socket Shift"),
        ("PLACE-01 Docked Decimal Tray", "Docked Decimal Tray"),
        ("PRIME-01 Ratio Table Lid", "5-Column Ratio Table Lid"),
        ("PRIME-01 Ratio Table lid", "5-Column Ratio Table lid"),
        ("PRIME-01 Tape Lid", "Tape Diagram Lid"),
        ("PRIME-01 lid", "Factor & Ratio Lid"),
        ("PRIME-01 Lid", "Factor & Ratio Lid"),
        ("PRIME-01 Venn Tray", "Venn Factor Tray"),
        ("PRIME-01 tray", "Prime Factor tray"),
        ("PRIME-01 Tray", "Prime Factor Tray"),
        ("PRIME-01 Tower", "Prime Factor Tower"),
        ("PRIME-01 Factor", "Prime Factor"),
        ("PRIME-01 Blocks", "Prime Factor Blocks"),
        ("PRIME-01 blocks", "Prime Factor blocks"),
        ("PRIME-01 5-Column Ratio Table Lid", "5-Column Ratio Table Lid"),
        ("FRAC-01 Comparator Lid", "Fraction Comparator Lid"),
        ("FRAC-01 comparator lid", "Fraction Comparator lid"),
        ("FRAC-01 Lid", "Fraction Comparator Lid"),
        ("FRAC-01 lid", "Fraction Comparator lid"),
        ("FRAC-01 tray", "Fraction Bar tray"),
        ("FRAC-01 Tray", "Fraction Bar Tray"),
        ("FRAC-01 Tower", "Fraction Bar Tower"),
        ("FRAC-01 tower", "fraction bar tower"),
        ("FRAC-01 Blocks", "84 mm Fraction Bars"),
        ("FRAC-01 blocks", "84 mm fraction bars"),
        ("FRAC-01 bar", "84 mm fraction bar"),
        ("FRAC-01 bars", "84 mm fraction bars"),
        ("FRAC-01 eighth-blocks", "1/8 fraction bars"),
        ("FRAC-01 fifth-blocks", "1/5 fraction bars"),
        ("FRAC-01", "84 mm Fraction Bars"),
        ("PRIME-01", "Prime Factor Towers"),
        ("PLACE-01", "Place Value Tray"),
    ]
    for old, new in replacements:
        s = s.replace(old, new)
    s = re.sub(r"\s*\((?:Place Value Tray|Prime Factor Towers|84 mm Fraction Bars)\)", "", s)
    return s


def parse_tutor_setup_and_keys(sec_num: str, prob: Dict[str, Any]) -> tuple[str, str]:
    """Returns accurate (paper_setup, sc6_keys) for Appendix H, fixing rounding and RPN stack-duplication cases."""
    raw_keys = str(prob.get("keys", "")).strip()
    prompt = str(prob.get("prompt", ""))
    p_low = prompt.lower()

    # 1. Fix rounding problems that previously used "350 [ENTER] 347 [-]" distance checks
    if "round" in p_low and "[-]" in raw_keys and "give" not in p_low and "estimate" not in p_low and "subtract" not in p_low:
        m_sub = re.match(r"^([0-9.]+)\s*\[ENTER\]\s*([0-9.]+)\s*\[-\]$", raw_keys)
        if m_sub:
            a_str, b_str = m_sub.group(1), m_sub.group(2)
            # Determine which number is the original unrounded number from the prompt
            orig = b_str if b_str in prompt.replace(",", "") else a_str
            target = a_str if orig == b_str else b_str
            if "." in orig:
                dec_part = target.split(".")[1] if "." in target else "0"
                places = len(dec_part)
                new_keys = f"{orig} [g][FIX] {places} [g][RND]"
                return (f"Round {orig} -> {target}", new_keys)
            else:
                return (f"Round {orig} -> {target}", f"{orig} [ENTER] {target} [≠]")

    # 2. Fix RPN stack-duplication keystrokes like "6 [ENTER] [+] 1 [+]" or "24 [ENTER] [+]"
    norm_keys = re.sub(r"(\b\d+(?:\.\d+)?)\s+\[ENTER\]\s+\[(\+|×)\]", r"\1 [ENTER] \1 [\2]", raw_keys)
    if norm_keys != raw_keys:
        prob_copy = dict(prob)
        prob_copy["keys"] = norm_keys
        setup_str, _ = _base_parse_tutor_keys(sec_num, prob_copy)
        return (setup_str, norm_keys)

    return _base_parse_tutor_keys(sec_num, prob)


def format_tutor_solution_step(sec_num: str, prob: Dict[str, Any]) -> str:
    """Converts a problem's key sequence into a clear paper-and-pencil setup + SC-6 check."""
    setup_str, keys_str = parse_tutor_setup_and_keys(sec_num, prob)
    if not setup_str:
        return ""
    if keys_str == "Mental / Table Check":
        return f"Setup: {setup_str}"
    return f"Setup: {setup_str}  |  SC-6: {keys_str}"


def draw_bridges_concept_diagram(
    p: Any,
    sec_num: str,
    sec: Dict[str, Any],
    ped: Dict[str, Any],
    x: float,
    y: float,
    w: float,
    h: float,
) -> None:
    """Dispatches to the visual model diagram keyed by sec['diagram_type'] (one of the 45 Bridges visual models)."""
    diag_key = sec.get("diagram_type", "1.1")
    _base_draw_diagram(p, diag_key, sec, ped, x, y, w, h)


def draw_bridges_workspace_organizer(
    p: Any,
    sec_num: str,
    sheet_type: str,
    prob_num: int,
    px: float,
    py: float,
    col_w: float,
    row_h: float,
    prob_prompt: str = "",
    diag_key: str = "1.2",
) -> None:
    """Draws an authentic, section-specific Bridges graphic organizer inside Problems #1-#4 (and two-way workspace in #5-#10)."""
    STROKE_FAINT = "#94A3B8"
    TEXT_FAINT = "#475569"
    WHITE = "#FFFFFF"
    FILL_SOFT = "#F8FAFC"

    org_y = py + row_h - 16.0
    org_x = px + col_w - 44.0
    org_w = 41.0

    has_right_org = (prob_num <= 4)
    left_x1 = px + 3.0
    if has_right_org:
        left_x2 = org_x - 3.0
        p.text(left_x1, org_y + 1.4, "Way 1 (Build or Sketch):", size=1.38, bold=True, color=TEXT_FAINT)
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
        return

    # 1. Pair-Wise 10-Frame Organizer (1.1)
    if sec_num == "1.1" or diag_key == "1.1":
        p.text(org_x + org_w / 2.0, org_y + 1.1, "Pair-Wise 10-Frames (Shade to Make 10):", size=1.12, color=TEXT_FAINT, align="center")
        for f_idx in range(2):
            fx = org_x + 1.5 + f_idx * 20.0
            fy = org_y + 2.2
            cw_f, rh_f = 3.5, 3.6
            for r_i in range(2):
                for c_i in range(5):
                    p.rect(fx + c_i * cw_f, fy + r_i * rh_f, cw_f, rh_f, fill=WHITE, stroke=STROKE_FAINT, line_w=0.18)
        return

    # 2. Open Number Line / Double Number Line (1.2, 2.2, 4.2, 7.2, 8.2)
    if sec_num in ("1.2", "2.2", "7.2", "8.2") or diag_key in ("1.2", "1.5", "8.2"):
        lbl = "Double Number Line:" if sec_num in ("7.2", "8.2") else "Open Number Line (Show Jumps):"
        ly = org_y + 6.5
        lx1, lx2 = org_x + 1.5, org_x + org_w - 1.5
        p.text(org_x + org_w / 2.0, org_y + 1.8, lbl, size=1.18, color=TEXT_FAINT, align="center")
        p.line(lx1, ly, lx2, ly, color=STROKE_FAINT, width=0.28)
        for t_i in range(5):
            tx = lx1 + t_i * ((lx2 - lx1) / 4.0)
            p.line(tx, ly - 1.1, tx, ly + 1.1, color=STROKE_FAINT, width=0.2)
        return

    # 3. 2-Row Place-Value & Give/Take Tray (1.3, 1.4, 2.1, 2.3)
    if sec_num in ("1.3", "1.4", "2.1", "2.3"):
        p.text(org_x + org_w / 2.0, org_y + 1.1, "2-Row Place-Value Tray (Row A & B):", size=1.12, color=TEXT_FAINT, align="center")
        cols = ["Th", "H", "T", "O"] if sec_num != "2.1" else ["HTh", "TTh", "Th", "H", "T", "O"]
        n_c = len(cols)
        cw_p = (org_w - 8.0) / n_c
        tx0 = org_x + 7.0
        for c_i, cl in enumerate(cols):
            cx = tx0 + c_i * cw_p
            p.rect(cx, org_y + 2.0, cw_p, 2.2, fill=FILL_SOFT, stroke=STROKE_FAINT, line_w=0.16)
            p.text(cx + cw_p / 2.0, org_y + 3.6, cl, size=1.02, bold=True, color=TEXT_FAINT, align="center")
            p.rect(cx, org_y + 4.2, cw_p, 2.9, fill=WHITE, stroke=STROKE_FAINT, line_w=0.18)
            p.rect(cx, org_y + 7.1, cw_p, 2.9, fill=WHITE, stroke=STROKE_FAINT, line_w=0.18)
        p.text(org_x + 1.0, org_y + 6.1, "Row A", size=1.0, bold=True, color=TEXT_FAINT)
        p.text(org_x + 1.0, org_y + 9.0, "Row B", size=1.0, bold=True, color=TEXT_FAINT)
        return

    # 4. Docked Decimal Place-Value Chart (3.1, 3.2, 3.3, 3.4)
    if sec_num in ("3.1", "3.2", "3.3", "3.4") or diag_key in ("5.4", "9.1"):
        p.text(org_x + org_w / 2.0, org_y + 1.1, "Decimal Place-Value Tray (Fill 0s):", size=1.12, color=TEXT_FAINT, align="center")
        cols = [("O", 7.2), ("•", 3.2), ("Tth", 9.2), ("Hth", 9.2), ("Ths", 9.2)]
        cx = org_x + 1.5
        for cl, cw_d in cols:
            p.rect(cx, org_y + 2.0, cw_d, 2.2, fill=FILL_SOFT, stroke=STROKE_FAINT, line_w=0.16)
            p.text(cx + cw_d / 2.0, org_y + 3.6, cl, size=1.02, bold=True, color=TEXT_FAINT, align="center")
            p.rect(cx, org_y + 4.2, cw_d, 2.9, fill=FILL_SOFT if cl == "•" else WHITE, stroke=STROKE_FAINT, line_w=0.18)
            p.rect(cx, org_y + 7.1, cw_d, 2.9, fill=FILL_SOFT if cl == "•" else WHITE, stroke=STROKE_FAINT, line_w=0.18)
            if cl == "•":
                p.text(cx + cw_d / 2.0, org_y + 6.2, "•", size=1.3, bold=True, color=TEXT_FAINT, align="center")
                p.text(cx + cw_d / 2.0, org_y + 9.1, "•", size=1.3, bold=True, color=TEXT_FAINT, align="center")
            cx += cw_d
        return

    # 5. Open Array / Factor-Transfer Split Box (2.4, 4.2, 4.3, 5.3, 6.2)
    if sec_num in ("2.4", "4.2", "4.3", "5.3", "6.2"):
        lbl = "Factor-Transfer / Open Array:" if sec_num in ("5.3", "6.2") else "Open Array (Split Factors):"
        p.text(org_x + 1.0, org_y + 1.1, lbl, size=1.12, color=TEXT_FAINT)
        ax, ay, aw, ah = org_x + 3.5, org_y + 2.2, 34.0, 7.6
        p.rect(ax, ay, aw, ah, fill=FILL_SOFT, stroke=STROKE_FAINT, line_w=0.22)
        p.line(ax + 20.0, ay, ax + 20.0, ay + ah, color=STROKE_FAINT, width=0.2, dashed=True)
        if sec_num == "6.2":
            p.line(ax, ay + 3.8, ax + aw, ay + 3.8, color=STROKE_FAINT, width=0.2, dashed=True)
        return

    # 6. Equal Groups / Factor Pairs & Prime Tower Sockets (4.1, 4.4, 5.1)
    if sec_num in ("4.1", "4.4", "5.1"):
        lbl = "Prime Tower & Factor Pairs:" if sec_num == "5.1" else "Equal Groups / Fact Family Lid:"
        p.text(org_x + 1.0, org_y + 1.1, lbl, size=1.12, color=TEXT_FAINT)
        for i in range(5):
            p.rect(org_x + 1.5 + i * 7.6, org_y + 2.2, 6.8, 3.8, fill=WHITE, stroke=STROKE_FAINT, r=0.4, line_w=0.18)
        p.text(org_x + 1.5, org_y + 8.8, "Eq / Factors: _____________________", size=1.10, mono=True, color=TEXT_FAINT)
        return

    # 7. Multiplicative Comparison Tape Diagram (5.2)
    if sec_num == "5.2" or diag_key in ("4.2", "10.1"):
        p.text(org_x + 1.0, org_y + 1.1, "Comparison Tape Model (A vs. B):", size=1.12, color=TEXT_FAINT)
        p.text(org_x + 0.8, org_y + 4.6, "A:", size=1.08, bold=True, color=TEXT_FAINT)
        for i in range(4):
            p.rect(org_x + 5.5 + i * 7.2, org_y + 2.2, 6.8, 3.5, fill=WHITE, stroke=STROKE_FAINT, line_w=0.2)
        p.text(org_x + 0.8, org_y + 8.8, "B:", size=1.08, bold=True, color=TEXT_FAINT)
        p.rect(org_x + 5.5, org_y + 6.4, 6.8, 3.5, fill=FILL_SOFT, stroke=STROKE_FAINT, line_w=0.2)
        p.text(org_x + 14.5, org_y + 8.8, "1 Base = _______", size=1.08, mono=True, color=TEXT_FAINT)
        return

    # 8. GCF / LCM Venn Factor Overlap (5.4)
    if sec_num == "5.4":
        p.text(org_x + org_w / 2.0, org_y + 1.1, "Venn Prime Overlap (GCF & LCM):", size=1.12, color=TEXT_FAINT, align="center")
        p.rect(org_x + 1.5, org_y + 2.3, 18.0, 5.2, fill=WHITE, stroke=STROKE_FAINT, r=1.2, line_w=0.2)
        p.rect(org_x + 13.5, org_y + 2.3, 18.0, 5.2, fill=WHITE, stroke=STROKE_FAINT, r=1.2, line_w=0.2)
        p.rect(org_x + 13.5, org_y + 2.3, 6.0, 5.2, fill=FILL_SOFT, stroke=STROKE_FAINT, line_w=0.2)
        p.text(org_x + 7.0, org_y + 5.4, "A", size=1.05, color=TEXT_FAINT, align="center")
        p.text(org_x + 16.5, org_y + 5.4, "GCF", size=0.95, bold=True, color=TEXT_FAINT, align="center")
        p.text(org_x + 25.5, org_y + 5.4, "B", size=1.05, color=TEXT_FAINT, align="center")
        p.text(org_x + 1.5, org_y + 9.6, "GCF: _______   LCM/LCD: _______", size=1.05, mono=True, color=TEXT_FAINT)
        return

    # 9. 4-Column Bridges Ratio Table (6.1, 6.3, 6.4)
    if sec_num in ("6.1", "6.3", "6.4") or diag_key in ("2.3", "4.3", "7.3", "7.5", "9.2"):
        p.text(org_x + 1.0, org_y + 1.0, "Bridges Ratio Table (Scale Columns):", size=1.12, color=TEXT_FAINT)
        cw_cell, rh_cell = 8.0, 4.1
        for r_i in range(2):
            for c_i in range(5):
                p.rect(
                    org_x + c_i * cw_cell,
                    org_y + 1.8 + r_i * rh_cell,
                    cw_cell,
                    rh_cell,
                    fill=FILL_SOFT if c_i == 0 else WHITE,
                    stroke=STROKE_FAINT,
                    line_w=0.2,
                )
        p.text(org_x + 4.0, org_y + 4.3, "Grp", size=0.98, bold=True, color=TEXT_FAINT, align="center")
        p.text(org_x + 4.0, org_y + 8.4, "Tot", size=0.98, bold=True, color=TEXT_FAINT, align="center")
        return

    # 10. Twin Fraction Bar Comparator Track (7.1, 7.3, 7.4, 8.1, 8.3, 8.4)
    if sec_num in ("7.1", "7.3", "7.4", "8.1", "8.3", "8.4"):
        p.text(org_x + org_w / 2.0, org_y + 1.1, "Fraction Bar Comparator (1 Whole):", size=1.12, color=TEXT_FAINT, align="center")
        bx = org_x + 1.5
        bw = org_w - 3.0
        p.rect(bx, org_y + 2.0, bw, 2.4, fill=FILL_SOFT, stroke=STROKE_FAINT, line_w=0.2)
        p.text(bx + bw / 2.0, org_y + 3.6, "1 Whole Bar", size=0.98, bold=True, color=TEXT_FAINT, align="center")
        p.rect(bx, org_y + 4.6, bw, 2.6, fill=WHITE, stroke=STROKE_FAINT, line_w=0.2)
        p.rect(bx, org_y + 7.4, bw, 2.6, fill=WHITE, stroke=STROKE_FAINT, line_w=0.2)
        for t_i in range(1, 4):
            tx = bx + t_i * (bw / 4.0)
            p.line(tx, org_y + 4.6, tx, org_y + 10.0, color="#E2E8F0", width=0.16, dashed=True)
        return

    _base_draw_organizer(p, diag_key, sheet_type, prob_num, px, py, col_w, row_h, prob_prompt)


def compile_grade_dataset(grade_num: int, units_spec: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Compiles a compact 8-Unit / 32-Module Bridges Grade specification into all dictionaries
    consumed by the workbook rendering engine.
    """
    chapters_data: List[Dict[str, Any]] = []
    section_pedagogy: Dict[str, Dict[str, Any]] = {}
    unit_stories: Dict[int, Dict[str, Any]] = {}
    section_story_paragraphs: Dict[str, str] = {}
    sc6_section_check_guide: Dict[str, Dict[str, str]] = {}
    sheet_b_problems: Dict[str, List[Dict[str, Any]]] = {}
    multi_method_block_notes: Dict[str, Dict[str, str]] = {}
    starter_scaffolds: Dict[str, Tuple[str, str, str, str]] = {}
    common_traps: Dict[str, str] = {}
    section_teks: Dict[str, str] = {}
    unit_quizzes_data: Dict[int, Dict[str, Any]] = {}
    unit_coach_triad: Dict[int, Dict[str, str]] = {}
    clean_titles: Dict[str, str] = {}
    diag_map: Dict[str, str] = {}

    day_counter = 1
    for u in units_spec:
        u_num = int(u["num"])
        u_title = u["title"]
        g_lbl = "3–5" if grade_num == 35 else str(grade_num)
        u_book = u.get("bridges_unit", f"Bridges in Mathematics Grade {g_lbl} — Unit {u_num}")
        unit_stories[u_num] = {
            "story_title": u["story_title"],
            "paragraphs": u["story_paragraphs"],
        }
        raw_triad = u["triad"]
        if isinstance(raw_triad, (tuple, list)):
            unit_coach_triad[u_num] = {
                "concept": scrub_sku_jargon(raw_triad[0]),
                "blocks": scrub_sku_jargon(raw_triad[1]),
                "calc": scrub_sku_jargon(raw_triad[2]),
            }
        else:
            unit_coach_triad[u_num] = {k: scrub_sku_jargon(v) for k, v in raw_triad.items()}

        q_probs: List[Dict[str, Any]] = []
        for idx_q, qp in enumerate(u.get("quiz_problems", u.get("quiz", [])), start=1):
            sec_s, q_prompt, q_ans = qp[0], scrub_sku_jargon(qp[1]), scrub_sku_jargon(qp[2])
            tag_p = "CORE FLUENCY" if idx_q <= 6 else ("REAL LIFE" if idx_q <= 9 else "MASTERY CHALLENGE")
            q_probs.append({
                "num": idx_q,
                "tag": f"{tag_p} (MOD {sec_s})",
                "prompt": q_prompt,
                "ans": q_ans,
            })
        unit_quizzes_data[u_num] = {
            "ccss": u["ccss"],
            "teks": u["teks"],
            "best": u["best"],
            "contest": f"Bridges Grade {g_lbl} Unit {u_num}: {u_title}",
            "problems": q_probs,
        }

        compiled_sections: List[Dict[str, Any]] = []
        for mod_idx, m in enumerate(u["modules"], start=1):
            snum = m["sec_num"]
            mtitle = m["title"]
            clean_titles[snum] = mtitle
            diag_k = m["diagram_key"]
            diag_map[snum] = diag_k
            section_teks[snum] = m["teks"]
            common_traps[snum] = scrub_sku_jargon(m["trap"])
            section_story_paragraphs[snum] = scrub_sku_jargon(m["story_para"])

            w1_name, w2_name, w3_name = [scrub_sku_jargon(w) for w in m["methods"]]
            bi_method_str = f"Way 1: {w1_name} | Way 2: {w2_name} | Way 3: {w3_name}"

            ex1_prob, ex1_ans, ex1_keys, ex1_w1, ex1_w2, ex1_w3, check_a = m["ex1"]
            ex2_title, ex2_prob, ex2_ans, ex2_keys, ex2_w1, ex2_w2, ex2_w3, check_b = m["ex2"]
            ex1_prob = scrub_sku_jargon(ex1_prob)
            ex1_w1, ex1_w2, ex1_w3 = scrub_sku_jargon(ex1_w1), scrub_sku_jargon(ex1_w2), scrub_sku_jargon(ex1_w3)
            ex2_prob = scrub_sku_jargon(ex2_prob)
            ex2_w1, ex2_w2, ex2_w3 = scrub_sku_jargon(ex2_w1), scrub_sku_jargon(ex2_w2), scrub_sku_jargon(ex2_w3)
            check_a, check_b = scrub_sku_jargon(check_a), scrub_sku_jargon(check_b)

            sc6_section_check_guide[snum] = {
                "check_a": check_a if ": " in check_a else f"SC-6 Check: {check_a}",
                "check_b": check_b if ": " in check_b else f"SC-6 Real-Life Check: {check_b}",
            }

            uses_blocks = bool(m.get("uses_blocks", True))

            section_pedagogy[snum] = {
                "unit_name": f"Unit {u_num}: {u_title}",
                "uses_blocks": uses_blocks,
                "key_vocab": m["vocab"],
                "big_ideas_method": bi_method_str,
                "block_steps": [ex1_w1, ex1_w2, ex1_w3],
                "ex1_m1_title": f"WAY 1: {w1_name}",
                "ex1_m1_steps": ex1_w1,
                "ex1_m2_title": f"WAY 2: {w2_name}",
                "ex1_m2_steps": ex1_w2,
                "ex1_m3_title": f"WAY 3: {w3_name}",
                "ex1_m3_steps": ex1_w3,
                "ex2": {
                    "title": f"Modeling Real Life: {ex2_title}",
                    "problem": ex2_prob,
                    "m1_title": f"WAY 1: {w1_name}",
                    "m1_steps": ex2_w1,
                    "m2_title": f"WAY 2: {w2_name}",
                    "m2_steps": ex2_w2,
                    "m3_title": f"WAY 3: {w3_name}",
                    "m3_steps": ex2_w3,
                    "keys": ex2_keys,
                    "ans": ex2_ans,
                },
            }

            kit_id_cur = m["kit_id"]
            if "block_setup" in m and "block_action" in m:
                b_m1 = scrub_sku_jargon(m["block_setup"])
                b_m2 = scrub_sku_jargon(m["block_action"])
            elif uses_blocks:
                if kit_id_cur == "PLACE-01":
                    b_m1 = "1. Place Value Tray Setup: Place Digit Blocks [0]–[9] in Row A and Row B of the 6×2 Whole/Decimal Trays (docked at the raised decimal point • when using decimals)."
                    b_m2 = "2. Hands-On Action -> Bridges Model: Slide digits to compensate (Give & Take / Constant Difference) or snap a Gold [+1] Carry Token 1 column left whenever a column reaches 10!"
                elif kit_id_cur == "PRIME-01":
                    b_m1 = "1. Prime Factor Towers Setup: Build numbers from logarithmic prime blocks ([2]=7 mm, [3]=11.09 mm, [5]=16.25 mm, [7]=19.65 mm) or place towers into the A1..A6 / B1..B5 Lid sockets."
                    b_m2 = "2. Hands-On Action -> Bridges Model: Transfer a [2] block between towers to Double & Halve, stack identical multiplier blocks across columns for a Ratio Table, or overlap primes in the Venn Tray!"
                else:
                    b_m1 = "1. 84 mm Fraction Bars Setup: Stand the 84.0 mm 1-Whole bar in Track A of the Comparator Lid and stack unit fraction bars (1/2=42 mm, 1/3=28 mm, 1/4=21 mm, 1/6=14 mm, 1/8=10.5 mm, 1/12=7 mm) in Track B."
                    b_m2 = "2. Hands-On Action -> Bridges Model: Compare physical heights side-by-side, trade bars for dead-flush common denominators, or unbundle an 84 mm Whole bar into b/b unit blocks!"
            else:
                b_m1 = f"Bridges {w1_name}: {ex1_w1}"
                b_m2 = f"Bridges {w2_name}: {ex1_w2}"

            multi_method_block_notes[snum] = {
                "block_m1": b_m1,
                "block_m2": b_m2,
                "block_compare": (f"Hands-On {w3_name}: {ex1_w3}" if uses_blocks else f"Bridges {w3_name}: {ex1_w3}"),
                "ex2_block_m1": ex2_w1,
                "ex2_block_m2": ex2_w2,
            }

            starter_scaffolds[snum] = tuple(scrub_sku_jargon(st) for st in m["starters"])

            probs_a_list: List[Dict[str, Any]] = []
            for p_idx, (p_prompt, p_keys, p_ans) in enumerate(m["probs_a"], start=1):
                part_l = "A" if p_idx <= 4 else ("B" if p_idx <= 8 else "C")
                probs_a_list.append({
                    "num": p_idx,
                    "part": part_l,
                    "prompt": scrub_sku_jargon(p_prompt),
                    "keys": p_keys,
                    "yx": scrub_sku_jargon(p_ans),
                    "ans": scrub_sku_jargon(p_ans),
                })

            probs_b_list: List[Dict[str, Any]] = []
            for p_idx, (p_prompt, p_keys, p_ans) in enumerate(m["probs_b"], start=1):
                probs_b_list.append({
                    "num": p_idx,
                    "prompt": scrub_sku_jargon(p_prompt),
                    "keys": p_keys,
                    "ans": scrub_sku_jargon(p_ans),
                })
            sheet_b_problems[snum] = probs_b_list

            compiled_sections.append({
                "day_num": day_counter,
                "sec_num": snum,
                "title": mtitle,
                "big_ideas_ref": m.get("bridges_ref", f"Bridges Grade {grade_num}, Unit {u_num}, Module {mod_idx}"),
                "ccss": m["ccss"],
                "kit_id": m["kit_id"],
                "kit_name": m["kit_name"],
                "asset_png": m["asset_png"],
                "diagram_type": diag_k,
                "diagram_data": {},
                "concept": m["concept"],
                "examples": [
                    {
                        "title": f"Example 1: {mtitle}",
                        "problem": ex1_prob,
                        "block_step": ex1_w3,
                        "keys": ex1_keys,
                        "stack_y": "",
                        "stack_x": ex1_ans,
                        "ans": ex1_ans,
                        "note": ex1_w2,
                    },
                    {
                        "title": f"Example 2: {ex2_title}",
                        "problem": ex2_prob,
                        "block_step": ex2_w3,
                        "keys": ex2_keys,
                        "stack_y": "",
                        "stack_x": ex2_ans,
                        "ans": ex2_ans,
                        "note": ex2_w2,
                    },
                ],
                "problems": probs_a_list,
            })
            day_counter += 1

        chapters_data.append({
            "num": u_num,
            "title": u_title,
            "big_ideas_book": u_book,
            "subtitle": u["subtitle"],
            "kit_summary": u["kit_summary"],
            "hero_png": u["hero_png"],
            "coach_misconception": u["coach_misconception"],
            "coach_remediation": u["coach_remediation"],
            "sections": compiled_sections,
        })

    return {
        "grade_num": grade_num,
        "CHAPTERS_DATA": chapters_data,
        "SECTION_PEDAGOGY": section_pedagogy,
        "UNIT_STORIES": unit_stories,
        "SECTION_STORY_PARAGRAPHS": section_story_paragraphs,
        "SC6_SECTION_CHECK_GUIDE": sc6_section_check_guide,
        "SHEET_B_PROBLEMS": sheet_b_problems,
        "MULTI_METHOD_BLOCK_NOTES": multi_method_block_notes,
        "STARTER_SCAFFOLDS": starter_scaffolds,
        "COMMON_TRAPS": common_traps,
        "SECTION_TEKS": section_teks,
        "UNIT_QUIZZES_DATA": unit_quizzes_data,
        "UNIT_COACH_TRIAD": unit_coach_triad,
        "CLEAN_TITLES": clean_titles,
        "DIAG_MAP": diag_map,
    }
