#!/usr/bin/env python3
"""Standing 在招全表 / 今日决策 note-column layout (2026-12-02 备注拆列).

「备注」has been split into adjacent columns:
  用户标记、标记日期、扫描备注、用户备注、岗位简要介绍…

- 扫描备注: system / scan text, slate #2C3E50. Never red.
- 用户备注: user-authored text only, font color FFFF0000.

Historical text in an old 备注 column stays in 扫描备注 unless the user adds a separate note.

Future scan / merge scripts must call ensure_open_note_columns() and
write system notes to 扫描备注 only. Never fold the two columns back,
and never overwrite 用户备注 with scan text.
"""
from __future__ import annotations

from openpyxl.cell.rich_text import CellRichText, TextBlock
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

SLATE = "FF2C3E50"
USER_RED = "FFFF0000"
NAVY = "FF1B365D"
WHITE = "FFFFFFFF"
GRID = "FFD0D7DE"
YAHEI = "Microsoft YaHei"

OPEN_HEADERS = [
    "状态", "ID", "公司", "岗位", "企业分类", "地点", "上线日期", "薪资范围",
    "匹配度", "账本分区", "投递建议", "用户标记", "标记日期", "扫描备注", "用户备注",
    "岗位简要介绍", "标签", "岗位来源", "官网链接", "猎聘链接",
]

SCAN_NOTE = "扫描备注"
USER_NOTE = "用户备注"
LEGACY_NOTE = "备注"

DECISION_PENDING_HEADERS = [
    "ID", "公司", "岗位", "地点", "匹配度", "用户标记", "扫描备注", "用户备注",
]

THIN = Border(
    left=Side(style="thin", color=GRID),
    right=Side(style="thin", color=GRID),
    top=Side(style="thin", color=GRID),
    bottom=Side(style="thin", color=GRID),
)
HEADER_FONT = Font(name="Calibri", size=10, bold=True, color=WHITE)
HEADER_FILL = PatternFill("solid", fgColor=NAVY)
HEADER_ALIGN = Alignment(wrap_text=True, horizontal="center", vertical="center")
BODY_ALIGN_TOP = Alignment(wrap_text=True, horizontal="left", vertical="top")


def header_map(ws) -> dict[str, int]:
    return {c.value: i + 1 for i, c in enumerate(ws[1]) if c.value}


def is_formula(value) -> bool:
    return isinstance(value, str) and value.startswith("=")


def font_rgb(color) -> str | None:
    if color is None:
        return None
    rgb = getattr(color, "rgb", None)
    if rgb is None:
        return None
    return str(rgb).upper()


def is_red_rgb(rgb: str | None) -> bool:
    if not rgb:
        return False
    return str(rgb).upper().endswith("FF0000")


def extract_red_user_note(cell) -> str | None:
    """Return only the red-font portion of a 备注 cell. Preserve wording."""
    value = cell.value
    if value is None or value == "":
        return None
    if isinstance(value, CellRichText):
        parts: list[str] = []
        for part in value:
            if isinstance(part, TextBlock):
                rgb = font_rgb(part.font.color if part.font else None)
                if is_red_rgb(rgb) and part.text:
                    parts.append(part.text)
        text = "".join(parts)
        return text if text else None
    rgb = font_rgb(cell.font.color if cell.font else None)
    if is_red_rgb(rgb):
        return str(value)
    return None


def scan_font() -> Font:
    return Font(name=YAHEI, size=10, bold=False, color=SLATE)


def user_note_font(*, name: str = YAHEI) -> Font:
    return Font(name=name, size=10, bold=False, color=USER_RED)


def apply_scan_note(cell, text) -> None:
    if text in (None, ""):
        cell.value = None
    else:
        cell.value = text
    cell.font = scan_font()
    cell.alignment = BODY_ALIGN_TOP


def apply_user_note(cell, text, *, font_name: str = YAHEI) -> None:
    if text in (None, ""):
        cell.value = None
        cell.font = user_note_font(name=font_name)
    else:
        cell.value = text
        cell.font = user_note_font(name=font_name)
    cell.alignment = BODY_ALIGN_TOP


def note_texts_for_row(ws, row: int, idx: dict[str, int] | None = None) -> tuple[object, object]:
    """Return (扫描备注, 用户备注), accepting a legacy 备注 column."""
    idx = idx or header_map(ws)
    scan = None
    user = None
    if SCAN_NOTE in idx:
        scan = ws.cell(row, idx[SCAN_NOTE]).value
    elif LEGACY_NOTE in idx:
        scan = ws.cell(row, idx[LEGACY_NOTE]).value
    if USER_NOTE in idx:
        user = ws.cell(row, idx[USER_NOTE]).value
    return scan, user


def combined_notes(*texts) -> str | None:
    parts = [str(t) for t in texts if t not in (None, "")]
    return "；".join(parts) if parts else None


def remap_open_values(values: dict) -> dict:
    """Map a legacy 「备注」key onto 扫描备注. Do not invent 用户备注."""
    out = dict(values)
    if LEGACY_NOTE in out and SCAN_NOTE not in out:
        out[SCAN_NOTE] = out.pop(LEGACY_NOTE)
    elif LEGACY_NOTE in out:
        # Prefer explicit 扫描备注; drop leftover 备注 so it is not written
        # into a disappeared column.
        out.pop(LEGACY_NOTE)
    return out



def _link_url(cell) -> str | None:
    if cell.hyperlink and getattr(cell.hyperlink, "target", None):
        return cell.hyperlink.target
    if isinstance(cell.value, str) and cell.value.startswith("http"):
        return cell.value
    return None


def snapshot_open_links(ws) -> dict[str, dict]:
    idx = header_map(ws)
    out: dict[str, dict] = {}
    for r in range(2, ws.max_row + 1):
        jid = ws.cell(r, idx["ID"]).value
        rec = {}
        for h in ("官网链接", "猎聘链接"):
            if h in idx:
                rec[h] = _link_url(ws.cell(r, idx[h]))
        out[jid] = rec
    return out


def rebind_open_links(ws, links: dict[str, dict] | None = None) -> int:
    """Put 打开链接 + href back on 官网链接/猎聘链接 after insert_cols.

    openpyxl insert_cols shifts values but leaves hyperlink refs on the old
    columns, so callers must rebind by job ID.
    """
    from lib.decision_ux import clear_cell_hyperlink

    idx = header_map(ws)
    if "ID" not in idx:
        return 0
    if links is None:
        links = snapshot_open_links(ws)
    link_cols = {idx[h] for h in ("官网链接", "猎聘链接") if h in idx}
    # Drop stray hyperlinks left on shifted columns (e.g. 岗位来源).
    for r in range(2, ws.max_row + 1):
        for c in range(1, ws.max_column + 1):
            cell = ws.cell(r, c)
            if cell.hyperlink and c not in link_cols:
                clear_cell_hyperlink(ws, cell)
    n = 0
    link_font = Font(name="微软雅黑", size=10, color="FF0563C1", underline="single")
    link_align = Alignment(wrap_text=True, horizontal="left", vertical="center")
    for r in range(2, ws.max_row + 1):
        jid = ws.cell(r, idx["ID"]).value
        rec = links.get(jid) or {}
        for h in ("官网链接", "猎聘链接"):
            if h not in idx:
                continue
            cell = ws.cell(r, idx[h])
            clear_cell_hyperlink(ws, cell)
            url = rec.get(h)
            if url:
                cell.value = "打开链接"
                cell.hyperlink = url
                cell.font = link_font
                cell.alignment = link_align
                n += 1
            else:
                cell.value = None
    return n


def ensure_open_note_columns(ws) -> dict[str, int]:
    """Split a legacy 备注 column, or confirm the standing two-column layout.

    Returns the header map after the change. Does not move or rewrite
    existing 用户备注 values. Legacy 备注 text is renamed in place to
    扫描备注 (same cells, same wording).
    """
    if ws.title != "在招全表":
        raise ValueError(f"ensure_open_note_columns 只用于在招全表，收到 {ws.title}")
    idx = header_map(ws)
    if SCAN_NOTE in idx and USER_NOTE in idx:
        # already split; just make sure order is 标记日期, 扫描备注, 用户备注
        if "标记日期" in idx:
            if not (idx["标记日期"] + 1 == idx[SCAN_NOTE] and idx[SCAN_NOTE] + 1 == idx[USER_NOTE]):
                raise ValueError(
                    f"在招全表 note columns out of order: headers={[c.value for c in ws[1]]}"
                )
        _fix_open_filter(ws)
        return header_map(ws)
    if LEGACY_NOTE not in idx or "标记日期" not in idx:
        raise ValueError(
            f"在招全表缺少「备注」或「标记日期」，无法拆列: headers={[c.value for c in ws[1]]}"
        )
    note_col = idx[LEGACY_NOTE]
    if idx["标记日期"] + 1 != note_col:
        raise ValueError(
            f"在招全表「备注」未紧挨「标记日期」: headers={[c.value for c in ws[1]]}"
        )
    # Insert 用户备注 after the existing 备注, then rename 备注 → 扫描备注.
    # Snapshot hrefs first: insert_cols shifts values but not hyperlink refs.
    saved_links = snapshot_open_links(ws)
    insert_at = note_col + 1
    ws.insert_cols(insert_at, 1)
    header_note = ws.cell(1, note_col)
    header_note.value = SCAN_NOTE
    header_user = ws.cell(1, insert_at, USER_NOTE)
    header_user.font = header_note.font.copy() if header_note.has_style else HEADER_FONT
    header_user.fill = header_note.fill.copy() if header_note.has_style else HEADER_FILL
    header_user.alignment = header_note.alignment.copy() if header_note.has_style else HEADER_ALIGN
    header_user.border = header_note.border.copy() if header_note.has_style else THIN
    # Shifted widths: 扫描备注 keeps 36; 用户备注 36; restore 简介 onwards.
    ws.column_dimensions[get_column_letter(note_col)].width = 36
    ws.column_dimensions[get_column_letter(insert_at)].width = 36
    shifted = [
        (insert_at + 1, 52),  # 岗位简要介绍
        (insert_at + 2, 36),  # 标签
        (insert_at + 3, 14),  # 岗位来源
        (insert_at + 4, 12),  # 官网链接
        (insert_at + 5, 12),  # 猎聘链接
    ]
    for col, width in shifted:
        ws.column_dimensions[get_column_letter(col)].width = width
    last = ws.max_row
    template = ws.cell(2, note_col) if last >= 2 else None
    for r in range(2, last + 1):
        dest = ws.cell(r, insert_at)
        dest.value = None
        dest.font = user_note_font()
        dest.alignment = BODY_ALIGN_TOP
        if template is not None and template.has_style:
            dest.border = template.border.copy()
            dest.fill = template.fill.copy()
            dest.number_format = template.number_format or "General"
        else:
            dest.border = THIN
        # Keep existing 扫描备注 wording; force slate (never red).
        scan_cell = ws.cell(r, note_col)
        if scan_cell.value not in (None, ""):
            scan_cell.font = scan_font()
        scan_cell.alignment = BODY_ALIGN_TOP
    rebind_open_links(ws, saved_links)
    _fix_open_filter(ws)
    return header_map(ws)


def _fix_open_filter(ws) -> None:
    last_col = ws.max_column
    last_row = ws.max_row
    ws.auto_filter.ref = f"A1:{get_column_letter(last_col)}{last_row}"
    idx = header_map(ws)
    if "用户标记" not in idx:
        return
    mark_col = get_column_letter(idx["用户标记"])
    want = f"{mark_col}2:{mark_col}{max(2, last_row)}"
    updated = False
    if ws.data_validations:
        for dv in ws.data_validations.dataValidation:
            formula = str(dv.formula1 or "")
            if "已投" in formula and "待定" in formula:
                dv.sqref = want
                updated = True
    if not updated:
        dv = DataValidation(type="list", formula1='"已投,放弃,待定"', allow_blank=True)
        dv.sqref = want
        ws.add_data_validation(dv)


def split_decision_pending_notes(ws) -> None:
    """Rename 本轮备注／备注 → 扫描备注 and add 用户备注 on 今日决策.

    Narrative merges expand from A:G to A:H. Other tables stay 7 columns.
    """
    if ws.title != "今日决策":
        raise ValueError(f"split_decision_pending_notes 只用于今日决策，收到 {ws.title}")
    # Find the pending header row
    header_row = None
    note_col = None
    for r in range(1, ws.max_row + 1):
        if ws.cell(r, 1).value == "ID" and ws.cell(r, 6).value == "用户标记":
            seventh = ws.cell(r, 7).value
            eighth = ws.cell(r, 8).value
            if seventh in ("本轮备注", LEGACY_NOTE, SCAN_NOTE) or seventh is None:
                header_row = r
                note_col = 7
                if eighth == USER_NOTE and seventh == SCAN_NOTE:
                    _expand_decision_merges(ws)
                    return
                break
    if header_row is None:
        # No pending table; still expand merges if the sheet is 7-col.
        _expand_decision_merges(ws)
        return
    # Add column H if needed
    if ws.cell(header_row, 8).value != USER_NOTE:
        g = ws.cell(header_row, 7)
        h = ws.cell(header_row, 8, USER_NOTE)
        if g.has_style:
            h.font = g.font.copy()
            h.fill = g.fill.copy()
            h.alignment = g.alignment.copy()
            h.border = g.border.copy()
        else:
            h.font = HEADER_FONT
            h.fill = HEADER_FILL
            h.alignment = HEADER_ALIGN
            h.border = THIN
    ws.cell(header_row, 7).value = SCAN_NOTE
    ws.column_dimensions["G"].width = ws.column_dimensions["G"].width or 22
    ws.column_dimensions["H"].width = 28
    # Style empty H body cells in the pending block only
    for r in range(header_row + 1, ws.max_row + 1):
        v = ws.cell(r, 1).value
        if v == "ID" or (isinstance(v, str) and v and not v.startswith("JD") and v != "ID"):
            break
        if not (isinstance(v, str) and v.startswith("JD")):
            break
        src = ws.cell(r, 7)
        dest = ws.cell(r, 8)
        if dest.value in (None, ""):
            dest.value = None
        dest.font = user_note_font(name="Calibri")
        dest.alignment = src.alignment.copy() if src.has_style else BODY_ALIGN_TOP
        dest.border = src.border.copy() if src.has_style else THIN
        dest.fill = src.fill.copy() if src.has_style else PatternFill()
    _expand_decision_merges(ws)


def _expand_decision_merges(ws) -> None:
    """Expand A:G narrative merges to A:H; leave already-A:H ranges alone."""
    ranges = list(ws.merged_cells.ranges)
    to_expand = []
    for rng in ranges:
        if rng.min_row == rng.max_row and rng.min_col == 1 and rng.max_col == 7:
            to_expand.append(rng.min_row)
    for row in to_expand:
        ws.unmerge_cells(start_row=row, start_column=1, end_row=row, end_column=7)
        # Copy fill/font from A into H so the merge looks continuous
        a = ws.cell(row, 1)
        h = ws.cell(row, 8)
        h.value = None
        if a.has_style:
            h.font = a.font.copy()
            h.fill = a.fill.copy()
            h.alignment = a.alignment.copy()
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=8)


def normalize_pending_row(row) -> list:
    """Pad a pending-table tuple to 8 columns (scan note + user note)."""
    vals = list(row)
    raw = list(row)
    if len(raw) <= 6:
        raw = raw + [""] * (6 - len(raw))
        return [raw[0], raw[1], raw[2], raw[3], raw[4], "", raw[5], ""]
    if len(raw) == 7:
        return raw + [""]
    return raw[:8]
