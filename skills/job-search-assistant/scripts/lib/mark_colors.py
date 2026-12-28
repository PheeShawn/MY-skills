#!/usr/bin/env python3
"""Standing fills for 「用户标记」and 「投递状态」状态 (2026-12-02 标记颜色).

Displayed values:

- 已投: green background
- 待定: amber background
- 放弃 (and 投递状态 「不投」, including 「随」 variants): gray background

Never use FFFF0000 here — that red is reserved for 用户备注 font.
Coloring is done with conditional formatting so dropdowns follow the
displayed value. 用户标记本身必须是固定文本，不得使用公式。

Call apply_to_workbook() whenever a workbook is rebuilt or marks are merged.
"""
from __future__ import annotations

from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.cell_range import MultiCellRange

# Saturated enough to read on white or on a pale New-row green, but
# light enough that slate / ink text stays readable.
FILL_APPLIED = "FFC8E6C9"  # green
FILL_PENDING = "FFFFE0B2"  # amber
FILL_ABANDON = "FFE0E0E0"  # gray
USER_NOTE_RED = "FFFF0000"  # must never be used as a mark fill

APPLIED_FILL = PatternFill(start_color=FILL_APPLIED, end_color=FILL_APPLIED, fill_type="solid")
PENDING_FILL = PatternFill(start_color=FILL_PENDING, end_color=FILL_PENDING, fill_type="solid")
ABANDON_FILL = PatternFill(start_color=FILL_ABANDON, end_color=FILL_ABANDON, fill_type="solid")

MARK_VALUES = {
    "已投": APPLIED_FILL,
    "待定": PENDING_FILL,
    "放弃": ABANDON_FILL,
}

OUR_TOKENS = ("已投", "待定", "放弃", "不投")


def _rule_text(rule) -> str:
    parts: list[str] = []
    formula = getattr(rule, "formula", None)
    if formula:
        if isinstance(formula, (list, tuple)):
            parts.extend(str(x) for x in formula)
        else:
            parts.append(str(formula))
    for attr in ("dxf", "fill"):
        obj = getattr(rule, attr, None)
        fill = getattr(obj, "fill", obj) if obj is not None else None
        fg = getattr(getattr(fill, "fgColor", None), "rgb", None) if fill is not None else None
        if fg:
            parts.append(str(fg).upper())
    return " ".join(parts)


def _is_our_rule(rule) -> bool:
    text = _rule_text(rule)
    if any(rgb in text for rgb in (FILL_APPLIED, FILL_PENDING, FILL_ABANDON)):
        return True
    return any(tok in text for tok in OUR_TOKENS)


def _iter_cf_items(ws):
    cf = ws.conditional_formatting
    rules_map = getattr(cf, "_cf_rules", None)
    if isinstance(rules_map, dict):
        return list(rules_map.items())
    return [(sqref, cf[sqref]) for sqref in list(cf)]


def _clear_our_rules(ws, sqref: str | None = None) -> None:
    """Drop previously applied mark-color rules, optionally limited to a range."""
    cf = ws.conditional_formatting
    rules_map = getattr(cf, "_cf_rules", None)
    if not isinstance(rules_map, dict):
        return
    target = MultiCellRange(sqref) if sqref else None
    for key in list(rules_map.keys()):
        if target is not None:
            try:
                current = MultiCellRange(str(key))
            except Exception:
                current = None
            if current is not None and not any(
                cr.issuperset(tr) or tr.issuperset(cr) or cr.issubset(tr)
                for cr in current.ranges
                for tr in target.ranges
            ):
                # Keep rules on unrelated ranges.
                overlap = False
                for cr in current.ranges:
                    for tr in target.ranges:
                        if cr.bottom < tr.top or tr.bottom < cr.top:
                            continue
                        if cr.right < tr.left or tr.right < cr.left:
                            continue
                        overlap = True
                if not overlap:
                    continue
        kept = [rule for rule in list(rules_map[key]) if not _is_our_rule(rule)]
        if kept:
            rules_map[key] = kept
        else:
            del rules_map[key]


def _add_cell_is_rules(ws, sqref: str, mapping: dict[str, PatternFill]) -> None:
    _clear_our_rules(ws, sqref)
    for value, fill in mapping.items():
        ws.conditional_formatting.add(
            sqref,
            CellIsRule(operator="equal", formula=[f'"{value}"'], fill=fill),
        )


def apply_open_mark_colors(ws) -> str | None:
    """Conditional formatting on 在招全表 「用户标记」."""
    headers = [c.value for c in ws[1]]
    if "用户标记" not in headers:
        return None
    col = get_column_letter(headers.index("用户标记") + 1)
    last = max(ws.max_row, 2)
    sqref = f"{col}2:{col}{last}"
    _add_cell_is_rules(ws, sqref, MARK_VALUES)
    return sqref


def _pending_mark_ranges(ws) -> list[str]:
    ranges: list[str] = []
    r = 1
    max_row = ws.max_row
    max_col = ws.max_column
    while r <= max_row:
        vals = [ws.cell(r, c).value for c in range(1, max_col + 1)]
        if vals and vals[0] == "ID" and "用户标记" in vals:
            letter = get_column_letter(vals.index("用户标记") + 1)
            start = r + 1
            end = start - 1
            for rr in range(start, max_row + 1):
                v = ws.cell(rr, 1).value
                if not (isinstance(v, str) and v.startswith("JD")):
                    break
                end = rr
            if end >= start:
                ranges.append(f"{letter}{start}:{letter}{end}")
            r = end + 1 if end >= start else r + 1
            continue
        r += 1
    return ranges


def apply_decision_mark_colors(ws) -> list[str]:
    """Conditional formatting on 今日决策 pending-table 「用户标记」."""
    ranges = _pending_mark_ranges(ws)
    for sqref in ranges:
        _add_cell_is_rules(ws, sqref, MARK_VALUES)
    return ranges


def _status_starts_with(value, prefix: str) -> bool:
    return isinstance(value, str) and value.startswith(prefix)


def apply_status_colors(ws) -> str | None:
    """Conditional formatting + static fallback on 投递状态 「状态」.

    「不投」and「不投（随 …）」use the same gray as 放弃;
    「已投」and「已投（随 …）」use the same green.
    """
    headers = [c.value for c in ws[1]]
    if "状态" not in headers:
        return None
    col_idx = headers.index("状态") + 1
    col = get_column_letter(col_idx)
    last = max(ws.max_row, 2)
    sqref = f"{col}2:{col}{last}"
    _clear_our_rules(ws, sqref)
    first = f"{col}2"
    ws.conditional_formatting.add(
        sqref,
        FormulaRule(formula=[f'LEFT({first},2)="已投"'], fill=APPLIED_FILL),
    )
    ws.conditional_formatting.add(
        sqref,
        FormulaRule(formula=[f'LEFT({first},2)="不投"'], fill=ABANDON_FILL),
    )
    for r in range(2, last + 1):
        cell = ws.cell(r, col_idx)
        if _status_starts_with(cell.value, "已投"):
            cell.fill = APPLIED_FILL
        elif _status_starts_with(cell.value, "不投"):
            cell.fill = ABANDON_FILL
    return sqref


def apply_to_workbook(wb) -> dict:
    """Apply standing mark colors to the three user-facing sheets that need them."""
    applied: dict[str, object] = {}
    if "在招全表" in wb.sheetnames:
        applied["在招全表"] = apply_open_mark_colors(wb["在招全表"])
    if "今日决策" in wb.sheetnames:
        applied["今日决策"] = apply_decision_mark_colors(wb["今日决策"])
    if "投递状态" in wb.sheetnames:
        applied["投递状态"] = apply_status_colors(wb["投递状态"])
    return applied
