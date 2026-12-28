"""今日决策 ID 跳转、用户标记与在招全表固定值对齐、全表行高。

内部跳转必须用 Hyperlink(location=...)，不能把 "#'工作表'!A1"
赋给 cell.hyperlink（那会写入 target，Excel/WPS 点击往往无反应）。
"""
from __future__ import annotations

import math
import unicodedata
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.hyperlink import Hyperlink

LINK_FONT = Font(name="Microsoft YaHei", size=10, color="0563C1", underline="single")
BODY_TOP = Alignment(wrap_text=True, horizontal="left", vertical="top")


def _units(text: str) -> float:
    n = 0.0
    for ch in str(text or ""):
        if ch in "\n\r":
            continue
        n += 2.0 if unicodedata.east_asian_width(ch) in ("W", "F") else 1.0
    return n


def clear_cell_hyperlink(ws, cell) -> None:
    coord = cell.coordinate
    if hasattr(ws, "_hyperlinks"):
        ws._hyperlinks = [h for h in ws._hyperlinks if getattr(h, "ref", None) != coord]
    cell.hyperlink = None


def set_internal_jump(cell, sheet_name: str, row: int, col_letter: str = "B", display=None) -> None:
    ws = cell.parent
    display = cell.value if display is None else display
    clear_cell_hyperlink(ws, cell)
    cell.value = display
    location = f"'{sheet_name}'!{col_letter}{row}"
    cell.hyperlink = Hyperlink(
        ref=cell.coordinate,
        location=location,
        display=str(display) if display is not None else None,
        tooltip=f"跳到{sheet_name}",
    )
    cell.font = LINK_FONT


def inventory_id_rows(wb, sheet_name: str = "在招全表") -> dict[str, int]:
    if sheet_name not in wb.sheetnames:
        return {}
    ws = wb[sheet_name]
    headers = [c.value for c in next(ws.iter_rows(min_row=1, max_row=1))]
    if "ID" not in headers:
        return {}
    idx = headers.index("ID") + 1
    letter = get_column_letter(idx)
    out: dict[str, tuple[int, str]] = {}
    for r in range(2, ws.max_row + 1):
        jid = ws.cell(r, idx).value
        if isinstance(jid, str) and jid.startswith("JD"):
            out[jid] = (r, letter)
    return out


def relink_decision_ids(wb) -> int:
    """今日决策（及下架/未核实表中的）ID 跳到在招全表同一岗位的 ID 单元格。"""
    if "今日决策" not in wb.sheetnames:
        return 0
    id_rows = inventory_id_rows(wb, "在招全表")
    # 已下架的 ID 跳到已确认下架
    closed_rows = inventory_id_rows(wb, "已确认下架")
    stale_rows = inventory_id_rows(wb, "因上线过久忽略")
    ws = wb["今日决策"]
    n = 0
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row, max_col=1):
        cell = row[0]
        jid = cell.value
        if not (isinstance(jid, str) and jid.startswith("JD")):
            continue
        if jid in id_rows:
            r, letter = id_rows[jid]
            set_internal_jump(cell, "在招全表", r, letter, display=jid)
            n += 1
        elif jid in closed_rows:
            r, letter = closed_rows[jid]
            set_internal_jump(cell, "已确认下架", r, letter, display=jid)
            n += 1
        elif jid in stale_rows:
            r, letter = stale_rows[jid]
            set_internal_jump(cell, "因上线过久忽略", r, letter, display=jid)
            n += 1
    return n


def _decision_mark_cells(ws) -> dict[str, str]:
    """每个岗位 ID 只保留今日决策里第一次出现的用户标记单元格（如 F10）。"""
    found: dict[str, str] = {}
    for r in range(1, ws.max_row + 1):
        vals = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
        if not (vals and vals[0] == "ID" and "用户标记" in vals):
            continue
        mark_col = vals.index("用户标记") + 1
        for rr in range(r + 1, ws.max_row + 1):
            v = ws.cell(rr, 1).value
            if not v or v == "ID":
                break
            if isinstance(v, str) and v.startswith("JD") and v not in found:
                found[v] = f"'{ws.title}'!{get_column_letter(mark_col)}{rr}"
    return found


def _parse_sheet_cell_ref(ref: str):
    """Parse "'今日决策'!F10" or "今日决策!F10" -> (col_1based, row)."""
    letter_row = ref.split("!")[-1].replace("$", "")
    col = 0
    num = ""
    for ch in letter_row:
        if ch.isalpha():
            col = col * 26 + (ord(ch.upper()) - 64)
        else:
            num += ch
    return col, int(num)


_REF_RE = __import__("re").compile(
    r"(?:'([^']+)'|([A-Za-z0-9_\u4e00-\u9fff]+))!\$?([A-Za-z]{1,3})\$?(\d+)"
)


def _literal_from_formula(wb, formula: str, depth: int = 0):
    """Resolve a mark/score formula to the referenced cell's fixed value.

    Returns (resolved, value). resolved is False when the formula cannot be
    turned into a literal without guessing; the caller must then leave it.
    """
    if depth > 4 or not isinstance(formula, str) or not formula.startswith("="):
        return False, None
    refs = _REF_RE.findall(formula)
    if not refs:
        return False, None
    values = []
    for quoted, bare, col, row in refs:
        sheet = quoted or bare
        if sheet not in wb.sheetnames:
            return False, None
        cell = wb[sheet][f"{col}{row}"]
        val = cell.value
        if isinstance(val, str) and val.startswith("="):
            ok, val = _literal_from_formula(wb, val, depth + 1)
            if not ok:
                return False, None
        values.append(val)
    nonempty = [v for v in values if v not in (None, "")]
    if not nonempty:
        return True, None
    uniq = []
    for v in nonempty:
        if v not in uniq:
            uniq.append(v)
    if len(uniq) != 1:
        return False, None
    return True, uniq[0]


def materialize_mark_formulas(wb, sheet_names: tuple[str, ...] = ("在招全表", "今日决策")) -> int:
    """Turn 用户标记 / 投递建议 / 匹配度 formulas into the referenced fixed text.

    Never blank a formula that cannot be resolved: leaving it lets validation
    fail instead of silently dropping a user mark. Delivery must never contain
    '=IF(...' style mark sync formulas.
    Returns the number of cells materialized.
    """
    n = 0
    target_headers = ("用户标记", "投递建议", "匹配度")

    def convert(cell) -> bool:
        val = cell.value
        if not (isinstance(val, str) and val.startswith("=")):
            return False
        ok, literal = _literal_from_formula(wb, val)
        if not ok:
            return False
        cell.value = literal
        return True

    for name in sheet_names:
        if name not in wb.sheetnames:
            continue
        ws = wb[name]
        if name == "今日决策":
            mark_cols = set()
            for r in range(1, ws.max_row + 1):
                for c in range(1, ws.max_column + 1):
                    if ws.cell(r, c).value in target_headers:
                        mark_cols.add(c)
            for r in range(1, ws.max_row + 1):
                for c in mark_cols:
                    if convert(ws.cell(r, c)):
                        n += 1
            continue
        headers = [c.value for c in next(ws.iter_rows(min_row=1, max_row=1))]
        for h in target_headers:
            if h not in headers:
                continue
            col = headers.index(h) + 1
            for r in range(2, ws.max_row + 1):
                if convert(ws.cell(r, col)):
                    n += 1
    return n


def resolve_return_field(*, original_inventory, original_decision, returned_inventory,
                         returned_decision, authoritative):
    """Resolve one fixed, non-formula field after independently verifying identity.

    Pass None for a missing row or unedited blank. Explicit clears are handled
    separately and must be user-confirmed. Never infer order from sheet position.
    """
    from dataclasses import dataclass

    @dataclass(frozen=True)
    class Result:
        value: str | None
        changed: bool
        conflict: bool

    pairs = ((original_inventory, returned_inventory), (original_decision, returned_decision))
    edits = [(before or None, new) for before, new in pairs if new not in (None, '') and new != before]
    current = authoritative or None
    if not edits:
        return Result(current,False,False)
    proposal = edits[0][1]
    if any(new != proposal for _,new in edits) or (current != proposal and any(current != before for before,_ in edits)):
        return Result(current,False,True)
    return Result(proposal,proposal != current,False)


def estimate_row_height(values_by_header: dict, widths: dict, min_ht: float = 24, max_ht: float = 120) -> float:
    max_lines = 1.0
    for h, text in values_by_header.items():
        if text is None:
            continue
        w = float(widths.get(h) or 16)
        paras = str(text).splitlines() or [""]
        lines = 0.0
        for para in paras:
            u = _units(para)
            lines += max(1.0, math.ceil(u / max(4.0, w * 0.95))) if para else 1.0
        max_lines = max(max_lines, lines)
    return min(max_ht, max(min_ht, 15.0 * max_lines + 6.0))


OPEN_WIDTHS = {
    "状态": 12,
    "ID": 10,
    "公司": 28,
    "岗位": 42,
    "企业分类": 12,
    "地点": 22,
    "上线日期": 12,
    "薪资范围": 16,
    "匹配度": 20,
    "账本分区": 10,
    "投递建议": 10,
    "用户标记": 12,
    "标记日期": 12,
    "扫描备注": 36,
    "用户备注": 36,
    "备注": 36,
    "岗位简要介绍": 52,
    "标签": 36,
    "岗位来源": 14,
    "官网链接": 12,
    "猎聘链接": 12,
}

FIT_HEADERS = ("公司", "岗位", "地点", "匹配度", "扫描备注", "用户备注", "备注", "岗位简要介绍", "标签")


def autofit_open_sheet(ws) -> None:
    headers = [c.value for c in next(ws.iter_rows(min_row=1, max_row=1))]
    widths = {}
    for i, h in enumerate(headers, 1):
        w = OPEN_WIDTHS.get(h) or ws.column_dimensions[get_column_letter(i)].width or 16
        ws.column_dimensions[get_column_letter(i)].width = w
        widths[h] = w
    ws.row_dimensions[1].height = 32
    for r in range(2, ws.max_row + 1):
        vals = {}
        for i, h in enumerate(headers, 1):
            cell = ws.cell(r, i)
            if h in ("官网链接", "猎聘链接"):
                continue
            vals[h] = cell.value
            if h in FIT_HEADERS or h in ("公司", "岗位", "地点", "扫描备注", "用户备注", "备注", "岗位简要介绍", "标签"):
                cell.alignment = BODY_TOP
            elif cell.alignment:
                cell.alignment = Alignment(
                    wrap_text=True,
                    horizontal=cell.alignment.horizontal or "left",
                    vertical="top",
                )
        ws.row_dimensions[r].height = estimate_row_height(vals, widths)
