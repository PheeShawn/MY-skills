#!/usr/bin/env python3
"""Write the 今日决策 sheet in the 2026-11-11 Pilot typography.

The Pilot workbook is the standing visual standard: column widths, type
hierarchy, header/zebra colors, merged narrative rows, and row heights.
Later rounds keep that layout and only change the day's content.
"""
from __future__ import annotations


from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.worksheet import Worksheet
from openpyxl.worksheet.datavalidation import DataValidation
from lib.suggest_apply import DECISION_HEADERS, GROUPS, fixed
from lib.decision_ux import relink_decision_ids
from lib.mark_colors import apply_to_workbook as apply_mark_colors

# --- Pilot typography ---
COL_WIDTHS = {"A": 16, "B": 32, "C": 44, "D": 28, "E": 20, "F": 12, "G": 22, "H": 48, "I": 13, "J": 32}
DECISION_LAST_COL = 10
NAVY = "FF1B365D"
INK = "FF1A1A1A"
WHITE = "FFFFFFFF"
LINK_BLUE = "FF0563C1"
GREEN = "FFE8F5EE"
ZEBRA = "FFF4F7FB"
ORANGE = "FFFFF4E5"
GRID = "FFD0D7DE"
FONT_NAME = "Calibri"

thin = Border(
    left=Side(style="thin", color=GRID),
    right=Side(style="thin", color=GRID),
    top=Side(style="thin", color=GRID),
    bottom=Side(style="thin", color=GRID),
)


def _font(size, bold=False, color=INK):
    return Font(name=FONT_NAME, size=size, bold=bold, color=color)


def _fill(rgb):
    return PatternFill(start_color=rgb, end_color=rgb, fill_type="solid")


def _align(horizontal="left", vertical="center"):
    return Alignment(wrap_text=True, horizontal=horizontal, vertical=vertical)


def clear_sheet(ws: Worksheet) -> None:
    for rng in list(ws.merged_cells.ranges):
        ws.unmerge_cells(str(rng))
    if ws.max_row:
        ws.delete_rows(1, ws.max_row)
    for key in list(ws.row_dimensions.keys()):
        del ws.row_dimensions[key]
    ws.data_validations.dataValidation.clear()


def apply_frame(ws: Worksheet) -> None:
    for col, width in COL_WIDTHS.items():
        ws.column_dimensions[col].width = width
    ws.freeze_panes = "D5"
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = 110
    ws.print_title_rows = "1:2"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    if ws.sheet_properties.pageSetUpPr is None:
        from openpyxl.worksheet.properties import PageSetupProperties
        ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    else:
        ws.sheet_properties.pageSetUpPr.fitToPage = True


def _merge_row(ws: Worksheet, row: int, last="H") -> None:
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=DECISION_LAST_COL)


def write_merged(
    ws: Worksheet,
    row: int,
    text: str,
    *,
    height: float,
    font: Font,
    fill: PatternFill | None = None,
    horizontal="left",
) -> None:
    cell = ws.cell(row, 1)
    fixed(cell, text)
    cell.font = font
    cell.alignment = _align(horizontal)
    if fill is not None:
        cell.fill = fill
    for col in range(2, DECISION_LAST_COL + 1):
        c = ws.cell(row, col, None)
        c.font = font
        c.alignment = _align(horizontal)
        if fill is not None:
            c.fill = fill
    _merge_row(ws, row)
    ws.row_dimensions[row].height = height


def write_title(ws, row, text):
    write_merged(ws, row, text, height=28, font=_font(16, True, NAVY))


def write_conclusion(ws, row, text):
    write_merged(ws, row, text, height=36, font=_font(11, False, INK), fill=_fill(GREEN))


def write_context(ws, row, text, height=52):
    write_merged(ws, row, text, height=height, font=_font(11, False, INK))


def write_heading(ws, row, text):
    write_merged(ws, row, text, height=24, font=_font(12, True, NAVY))


def write_body(ws, row, text, height=28):
    write_merged(ws, row, text, height=height, font=_font(11, False, INK))


def write_callout(ws, row, text, height=40):
    write_merged(ws, row, text, height=height, font=_font(11, False, INK), fill=_fill(ORANGE))


def write_blank(ws, row):
    ws.row_dimensions[row].height = 10


def write_header(ws, row, headers):
    for i, title in enumerate(headers, 1):
        cell = ws.cell(row, i, title)
        cell.font = _font(10, True, WHITE)
        cell.fill = _fill(NAVY)
        cell.alignment = _align("center", "center")
        cell.border = thin
    ws.row_dimensions[row].height = 22


def write_data_row(ws, row, values, *, zebra: bool, height=28):
    fill = _fill(ZEBRA) if zebra else _fill(WHITE)
    for i, val in enumerate(values, 1):
        cell = ws.cell(row, i)
        fixed(cell, val)
        cell.font = _font(10, False, LINK_BLUE if i == 1 else INK)
        cell.fill = fill
        cell.alignment = _align("left", "center")
        cell.border = thin
    ws.row_dimensions[row].height = height


def render(ws: Worksheet, doc: dict, groups: dict) -> None:
    """Render user-facing groups already produced by suggest_apply."""
    clear_sheet(ws)
    apply_frame(ws)
    write_title(ws, 1, doc['title'])
    write_conclusion(ws, 2, doc['conclusion'])
    write_context(ws, 3, doc['context'], height=54)
    r = 5
    dv = DataValidation(type='list',formula1='"已投,待定,放弃"',allow_blank=True,showErrorMessage=True)
    ws.add_data_validation(dv)
    for group in GROUPS:
        write_heading(ws, r, group)
        r += 1
        if not groups[group]:
            write_body(ws, r, '本组无岗位。'); r += 2
            continue
        write_header(ws,r,DECISION_HEADERS); r += 1
        start = r
        for i,row in enumerate(groups[group]):
            write_data_row(ws,r,row,zebra=bool(i%2),height=56 if any(len(str(v or ''))>38 for v in row) else 32)
            if row[-1]:
                ws.cell(r,10).font = _font(10,color='FFFF0000')
            r += 1
        dv.add(f'I{start}:I{r-1}')
        r += 1
    if doc.get('closed_rows'):
        write_heading(ws,r,'本轮确认下架'); r += 1
        closed_headers = ['ID','公司','岗位','地点','依据']
        write_header(ws,r,closed_headers); r += 1
        for i,row in enumerate(doc['closed_rows']):
            values = [row.get(key) for key in closed_headers] if isinstance(row, dict) else row
            if len(values) != len(closed_headers):
                raise ValueError('closed_rows 每行必须包含 ID、公司、岗位、地点、依据五列')
            write_data_row(ws,r,values,zebra=bool(i%2),height=56); r += 1
        r += 1
    write_body(ws,r,doc.get('next_step') or '可在本页或在招全表标记，改完回传；请勿修改投递建议。',height=36)
    relink_decision_ids(ws.parent)
    apply_mark_colors(ws.parent)
