#!/usr/bin/env python3
"""Validate (and optionally repair) a job-list workbook before sending it to the user.

Catches Excel "file needs repair" issues seen on 2026-11-11:
- freeze panes with leftover/duplicate selections that don't match xSplit/ySplit
- styled blank cells marked t="n" with no value
- AutoFilter / _FilterDatabase ranges that don't cover the sheet dimension
- first fill missing patternType="none"
- workbook relationship targets written as absolute /xl/... paths

Usage:
  python3 /path/to/scripts/validate_workbook.py --repair path.xlsx
Exit 0 only when the file is valid (after repair if requested). Otherwise exit 1.
A file that still fails after repair must not be sent to the user.
Also fails when inventory hyperlinks do not match job-ids.md (company/link mismatches).

Semantic checks (must fail delivery):
- formulas in 用户标记 / 投递建议 / 匹配度
- illegal 投递建议 values (only current decision groups or blank)
- 今日决策 ID jumps that do not land on the same ID
- hidden rows on 今日决策 / 在招全表
- optional --previous workbook: user marks rewritten vs prior return
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, date
from lib.suggest_apply import DECISION_HEADERS, GROUPS, ID_RE, MARKS, OPEN_HEADERS, group
import sys
import zipfile
from io import BytesIO
from pathlib import Path

from lxml import etree

NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


def q(tag: str) -> str:
    return f"{{{NS}}}{tag}"


def tostring(root) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def iter_sheet_xml(names):
    for name in names:
        if (
            name.startswith("xl/worksheets/sheet")
            and name.endswith(".xml")
            and "/_rels/" not in name
        ):
            yield name


def inspect(path: Path, previous: Path | None = None, expected: Path | None = None) -> list[str]:
    problems: list[str] = []
    if not path.exists():
        return [f"missing file: {path}"]
    try:
        zf = zipfile.ZipFile(path)
    except Exception as exc:
        return [f"not a zip/xlsx: {exc}"]
    bad = zf.testzip()
    if bad:
        zf.close()
        return [f"corrupt zip member: {bad}"]

    names = zf.namelist()
    if "xl/workbook.xml" not in names:
        zf.close()
        return ["missing xl/workbook.xml"]

    # workbook rels
    rels = etree.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
    for rel in rels:
        tgt = rel.get("Target") or ""
        typ = rel.get("Type") or ""
        if typ.endswith("/worksheet") and tgt.startswith("/"):
            problems.append(f"absolute workbook rel {rel.get('Id')} Target={tgt}")

    wb = etree.fromstring(zf.read("xl/workbook.xml"))
    prot = wb.find(q("workbookProtection"))
    if prot is not None and not prot.attrib and len(prot) == 0:
        problems.append("empty workbookProtection element")

    filter_names: dict[str, str] = {}
    for dn in wb.findall(f".//{q('definedName')}"):
        if dn.get("name") == "_xlnm._FilterDatabase":
            text = (dn.text or "").strip()
            # '投递状态'!$A$1:$H$3
            if "!" in text:
                sheet, rng = text.split("!", 1)
                sheet = sheet.strip("'")
                filter_names[sheet] = rng.replace("$", "")

    if "xl/styles.xml" in names:
        styles = etree.fromstring(zf.read("xl/styles.xml"))
        fills = styles.find(q("fills"))
        if fills is not None and len(fills):
            pf = fills[0].find(q("patternFill"))
            if pf is not None and pf.get("patternType") is None:
                problems.append("first fill is missing patternType=none")

    sheet_ids = {}
    for i, sh in enumerate(wb.findall(f"{q('sheets')}/{q('sheet')}")):
        sheet_ids[f"sheet{i+1}.xml"] = sh.get("name")

    for name in iter_sheet_xml(names):
        root = etree.fromstring(zf.read(name))
        short = name.rsplit("/", 1)[-1]
        title = sheet_ids.get(short, short)

        sv = root.find(q("sheetViews"))
        if sv is not None:
            for view in sv.findall(q("sheetView")):
                pane = view.find(q("pane"))
                if pane is None:
                    continue
                has_x = pane.get("xSplit") not in (None, "0")
                has_y = pane.get("ySplit") not in (None, "0")
                panes = [sel.get("pane") for sel in view.findall(q("selection")) if sel.get("pane")]
                if len(panes) != len(set(panes)):
                    problems.append(f"{title}: duplicate freeze-pane selections {panes}")
                if has_y and not has_x:
                    invalid = [p for p in panes if p not in (None, "bottomLeft")]
                    if invalid or pane.get("activePane") not in (None, "bottomLeft"):
                        problems.append(
                            f"{title}: ySplit-only freeze has leftover panes {panes} activePane={pane.get('activePane')}"
                        )
                if has_x and not has_y:
                    invalid = [p for p in panes if p not in (None, "topRight")]
                    if invalid:
                        problems.append(f"{title}: xSplit-only freeze has leftover panes {panes}")

        empty_n = 0
        for c in root.findall(f".//{q('c')}"):
            t = c.get("t")
            v = c.find(q("v"))
            if t == "n" and (v is None or v.text is None or str(v.text).strip() == ""):
                empty_n += 1
        if empty_n:
            problems.append(f"{title}: {empty_n} empty cells marked as numeric")

        dim = root.find(q("dimension"))
        af = root.find(q("autoFilter"))
        dim_ref = dim.get("ref") if dim is not None else None
        af_ref = af.get("ref") if af is not None else None
        if dim_ref and af_ref and dim_ref != af_ref:
            problems.append(f"{title}: AutoFilter {af_ref} != dimension {dim_ref}")
        if title in filter_names and dim_ref and filter_names[title] != dim_ref:
            problems.append(
                f"{title}: FilterDatabase {filter_names[title]} != dimension {dim_ref}"
            )

    zf.close()

    try:
        problems.extend(inspect_semantics(path, previous=previous, expected=expected))
    except Exception as exc:
        problems.append(f"semantic audit failed: {exc}")

    # Hyperlinks must follow job IDs. openpyxl delete_rows() can leave values
    # shifted while hrefs stay put; do not ship a workbook with that split.
    try:
        from lib.link_audit import audit_workbook
        problems.extend(audit_workbook(path, path.with_name("job-ids.md")))
    except Exception as exc:
        problems.append(f"link audit failed: {exc}")
    return problems


REQUIRED_SHEETS = ('使用说明','今日决策','在招全表','已确认下架','投递状态')
TRACK = ('用户标记','标记日期','用户备注')


def rows_by_id(ws):
    heads = [v.value for v in ws[1]]
    if 'ID' not in heads:
        raise ValueError(f'{ws.title} 缺 ID 列')
    out = {}
    for r, cells in enumerate(ws.iter_rows(min_row=2), 2):
        raw = tuple(c.value for c in cells)
        if not any(v not in (None, '') for v in raw):
            continue
        vals = dict(zip(heads,raw)); jid = vals['ID']
        if not ID_RE.fullmatch(str(jid)) or jid in out:
            raise ValueError(f'{ws.title}!{r}: 缺少有效 ID 或重复 {jid!r}')
        out[jid] = (r, vals)
    return out


def workbook_counts(wb):
    opened = [v for _,v in rows_by_id(wb['在招全表']).values()]
    return {'在招合计':len(opened), **{k:sum(v['账本分区']==k for v in opened) for k in ('主表','观察')},
            '已确认下架':len(rows_by_id(wb['已确认下架'])),
            **{k:sum(v['投递建议']==k for v in opened) for k in GROUPS}}


def norm(v):
    if isinstance(v, datetime):
        return v.date().isoformat() if v.time() == datetime.min.time() else v.isoformat()
    return v.isoformat() if isinstance(v,date) else (None if v in (None,'') else v)


def inspect_semantics(path: Path, previous: Path | None = None, expected: Path | None = None) -> list[str]:
    import openpyxl
    from openpyxl.utils.cell import coordinate_to_tuple
    problems = []
    wb = openpyxl.load_workbook(path, data_only=False)
    try:
        absent = [s for s in REQUIRED_SHEETS if s not in wb.sheetnames]
        if absent:
            return [f'缺工作表：{absent}']
        ds, inv, cls, st = (wb[n] for n in ('今日决策','在招全表','已确认下架','投递状态'))
        for ws in wb:
            if ws.title in REQUIRED_SHEETS and (ws.sheet_state != 'visible' or any(d.hidden for d in ws.row_dimensions.values())):
                problems.append(f'{ws.title}: 存在隐藏表或隐藏行')
            for cells in ws:
                for c in cells:
                    if c.data_type == 'f':
                        problems.append(f'{ws.title}!{c.coordinate}: 不得将发布快照写成公式')
        if [v.value for v in inv[1]] != OPEN_HEADERS:
            return problems + ['在招全表不符合新版列序']
        opened, closed, history = map(rows_by_id,(inv,cls,st))
        if opened.keys() & closed.keys():
            problems.append('同一 ID 同时在招与下架')
        grouped = {}
        for jid, (_,row) in opened.items():
            if row['账本分区'] not in ('主表','观察'):
                problems.append(f'{jid}: 非法分区')
            outcome = group(row)
            if (row['投递建议'] or '') != outcome or (outcome and not row['决策依据']):
                problems.append(f'{jid}: 建议不符合业务规则或缺决策依据')
            if outcome:
                grouped[jid] = outcome
        found = {}
        current_section = None
        for r, cells in enumerate(ds.iter_rows(),1):
            cell = cells[0]; jid = cell.value
            if jid in (*GROUPS,'本轮确认下架'):
                current_section = jid
            if not ID_RE.fullmatch(str(jid)):
                continue
            h = cell.hyperlink
            loc = h.location if h and h.location and not h.target else ''
            m = re.fullmatch(r"'([^']+)'!([A-Z]+[1-9][0-9]*)",loc)
            is_closed = current_section == '本轮确认下架'
            table, candidates = (cls,closed) if is_closed else (inv,opened)
            if jid not in candidates or not m or m[1] != table.title:
                problems.append(f'今日决策 {jid} 第 {r} 行：缺正确跳转')
            else:
                rownum,col = coordinate_to_tuple(m[2]); expected_col = [v.value for v in table[1]].index('ID')+1
                if (rownum,col) != (candidates[jid][0],expected_col):
                    problems.append(f'今日决策 {jid} 第 {r} 行：跳转未落同一 ID')
            if not is_closed:
                if jid in found:
                    problems.append(f'今日决策重复 {jid}')
                found[jid] = current_section
                if jid in opened:
                    vals = opened[jid][1]
                    if any(norm(ds.cell(r,i).value) != norm(vals[k]) for i,k in enumerate(DECISION_HEADERS,1)):
                        problems.append(f'今日决策 {jid} 与在招全表数据不一致')
        if found != grouped:
            problems.append('今日决策岗位与全表建议不一一对应')
        stats = workbook_counts(wb)
        info = wb['使用说明']
        if not any(word in str(info['A2'].value) for word in ('完整扫描','部分核查','指定范围','初始合并','标记更新')):
            problems.append('使用说明 A2 缺发布范围')
        for key,n in stats.items():
            values = [info.cell(r,2).value for r in range(1,info.max_row+1) if info.cell(r,1).value == key]
            if len(values) != 1 or type(values[0]) is not int or values[0] != n:
                problems.append(f'使用说明 {key} 应为 {n}，实际 {values}')
        if expected is not None:
            marks = json.loads(expected.read_text(encoding='utf-8'))
            for jid in set(opened) | set(history):
                state = opened[jid][1] if jid in opened else history[jid][1]
                mark_key, note_key = ('用户标记','用户备注') if jid in opened else ('状态','备注')
                if (state.get(mark_key) not in (None,'') or (jid in opened and state.get(note_key) not in (None,''))) and jid not in marks:
                    problems.append(f'{jid}: 有用户标记或备注但缺权威预期')
            for jid, fields in marks.items():
                if not fields or set(fields)-set(TRACK) or (jid not in opened and jid not in history):
                    problems.append(f'{jid}: 权威字段无效或记录丢失'); continue
                state = opened[jid][1] if jid in opened else history[jid][1]
                aliases = {} if jid in opened else dict(zip(TRACK,('状态','日期','备注')))
                for k,v in fields.items():
                    actual = state.get(aliases.get(k,k))
                    if norm(actual) != norm(v):
                        problems.append(f'{jid}: {k} 与权威值不同')
        if previous is not None:
            prior = openpyxl.load_workbook(previous,data_only=False)
            try:
                for jid, (_,row) in rows_by_id(prior['在招全表']).items():
                    if not any(row.get(k) not in (None,'') for k in ('用户标记','用户备注')):
                        continue
                    if jid in opened:
                        actual = opened[jid][1]
                        if any(row.get(k) not in (None,'') and norm(row[k]) != norm(actual.get(k)) for k in TRACK):
                            problems.append(f'{jid}: 用户字段相对 --previous 被改写')
                    elif jid not in history:
                        problems.append(f'{jid}: --previous 用户标记没有保留在投递历史')
            finally:
                prior.close()
    finally:
        wb.close()
    return problems


def repair_sheet(data: bytes) -> bytes:
    root = etree.fromstring(data)
    sv = root.find(q("sheetViews"))
    if sv is not None:
        for view in sv.findall(q("sheetView")):
            pane = view.find(q("pane"))
            if pane is None:
                continue
            has_x = pane.get("xSplit") not in (None, "0")
            has_y = pane.get("ySplit") not in (None, "0")
            selections = view.findall(q("selection"))
            if has_y and not has_x:
                pane.set("activePane", "bottomLeft")
                if not pane.get("topLeftCell"):
                    pane.set("topLeftCell", "A2")
                for sel in selections:
                    view.remove(sel)
                sel = etree.SubElement(view, q("selection"))
                sel.set("pane", "bottomLeft")
                sel.set("activeCell", "A2")
                sel.set("sqref", "A2")
            elif has_x and not has_y:
                pane.set("activePane", "topRight")
                for sel in selections:
                    view.remove(sel)
                sel = etree.SubElement(view, q("selection"))
                sel.set("pane", "topRight")
                sel.set("activeCell", "B1")
                sel.set("sqref", "B1")
            elif has_x and has_y:
                seen: set[str] = set()
                for sel in list(selections):
                    p = sel.get("pane")
                    if p in seen or p not in {"topRight", "bottomLeft", "bottomRight"}:
                        view.remove(sel)
                    else:
                        seen.add(p)

    for c in root.findall(f".//{q('c')}"):
        t = c.get("t")
        v = c.find(q("v"))
        if t == "n" and (v is None or v.text is None or str(v.text).strip() == ""):
            if "t" in c.attrib:
                del c.attrib["t"]
            if v is not None:
                c.remove(v)

    dim = root.find(q("dimension"))
    af = root.find(q("autoFilter"))
    if dim is not None and af is not None:
        dim_ref = dim.get("ref")
        af_ref = af.get("ref")
        if dim_ref and af_ref and dim_ref != af_ref:
            if dim_ref.startswith("A1:") and af_ref.startswith("A1:"):
                af.set("ref", dim_ref)
    return tostring(root)


def repair_workbook(data: bytes, sheet_dims: dict[str, str]) -> bytes:
    root = etree.fromstring(data)
    for el in list(root):
        if el.tag == q("workbookProtection") and not el.attrib and len(el) == 0:
            root.remove(el)
    for dn in root.findall(f".//{q('definedName')}"):
        text = dn.text or ""
        if dn.get("name") != "_xlnm._FilterDatabase" or "!" not in text:
            continue
        sheet = text.split("!", 1)[0].strip("'")
        dim = sheet_dims.get(sheet)
        if dim:
            def abs_ref(ref: str) -> str:
                parts = []
                for cell in ref.split(":"):
                    col = "".join(ch for ch in cell if ch.isalpha())
                    row = "".join(ch for ch in cell if ch.isdigit())
                    parts.append(f"${col}${row}")
                return ":".join(parts)
            dn.text = f"'{sheet}'!{abs_ref(dim)}"
    return tostring(root)


def repair_workbook_rels(data: bytes) -> bytes:
    root = etree.fromstring(data)
    for rel in root:
        tgt = rel.get("Target") or ""
        typ = rel.get("Type") or ""
        if typ.endswith("/worksheet") and tgt.startswith("/xl/worksheets/"):
            rel.set("Target", "worksheets/" + tgt.rsplit("/", 1)[-1])
        elif typ.endswith(("/styles", "/theme")) and tgt.startswith("/xl/"):
            rel.set("Target", tgt[len("/xl/"):])
    return tostring(root)


def repair_styles(data: bytes) -> bytes:
    root = etree.fromstring(data)
    fills = root.find(q("fills"))
    if fills is not None and len(fills):
        pf = fills[0].find(q("patternFill"))
        if pf is not None and pf.get("patternType") is None:
            pf.set("patternType", "none")
    return tostring(root)


def sheet_dimensions(src: zipfile.ZipFile, workbook_xml: bytes) -> dict[str, str]:
    wb = etree.fromstring(workbook_xml)
    names = {}
    for i, sh in enumerate(wb.findall(f"{q('sheets')}/{q('sheet')}")):
        names[f"xl/worksheets/sheet{i+1}.xml"] = sh.get("name")
    dims = {}
    for part, title in names.items():
        if part not in src.namelist():
            continue
        root = etree.fromstring(src.read(part))
        dim = root.find(q("dimension"))
        if dim is not None and dim.get("ref"):
            dims[title] = dim.get("ref")
    return dims


def repair(path: Path) -> None:
    src = zipfile.ZipFile(path)
    dims = sheet_dimensions(src, src.read("xl/workbook.xml"))
    out_buf = BytesIO()
    with zipfile.ZipFile(out_buf, "w", compression=zipfile.ZIP_DEFLATED) as out:
        for info in src.infolist():
            data = src.read(info.filename)
            name = info.filename
            if name.startswith("xl/worksheets/sheet") and name.endswith(".xml") and "/_rels/" not in name:
                data = repair_sheet(data)
            elif name == "xl/workbook.xml":
                data = repair_workbook(data, dims)
                # After sheet repairs, AutoFilter may have changed; recompute dims from repaired sheets
            elif name == "xl/_rels/workbook.xml.rels":
                data = repair_workbook_rels(data)
            elif name == "xl/styles.xml":
                data = repair_styles(data)
            new_info = zipfile.ZipInfo(filename=name, date_time=info.date_time)
            new_info.compress_type = zipfile.ZIP_DEFLATED
            new_info.external_attr = info.external_attr
            out.writestr(new_info, data)
    src.close()
    # Second pass: FilterDatabase should use post-repair AutoFilter/dimension
    tmp = BytesIO(out_buf.getvalue())
    src2 = zipfile.ZipFile(tmp)
    dims2 = sheet_dimensions(src2, src2.read("xl/workbook.xml"))
    # Also update dims from repaired autoFilter if we expanded them — dimension is already used
    out_buf2 = BytesIO()
    with zipfile.ZipFile(out_buf2, "w", compression=zipfile.ZIP_DEFLATED) as out:
        for info in src2.infolist():
            data = src2.read(info.filename)
            if info.filename == "xl/workbook.xml":
                data = repair_workbook(data, dims2)
            new_info = zipfile.ZipInfo(filename=info.filename, date_time=info.date_time)
            new_info.compress_type = zipfile.ZIP_DEFLATED
            new_info.external_attr = info.external_attr
            out.writestr(new_info, data)
    src2.close()
    path.write_bytes(out_buf2.getvalue())


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate or repair a JD workbook before sending.")
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--repair", action="store_true", help="Repair in place, then re-validate.")
    parser.add_argument(
        "--previous",
        type=Path,
        default=None,
        help="Optional prior returned workbook; fail if 用户标记 were rewritten.",
    )
    parser.add_argument("--expected-marks", type=Path, default=None)
    args = parser.parse_args()
    exit_code = 0
    for path in args.paths:
        problems = inspect(path, previous=args.previous, expected=args.expected_marks)
        if problems and args.repair:
            print(f"{path}: {len(problems)} issue(s), repairing:")
            for p in problems:
                print(f"  - {p}")
            try:
                repair(path)
            except Exception as exc:
                print(f"{path}: repair failed: {exc}", file=sys.stderr)
                exit_code = 1
                continue
            problems = inspect(path, previous=args.previous, expected=args.expected_marks)
            if problems:
                print(f"{path}: still invalid after repair:", file=sys.stderr)
                for p in problems:
                    print(f"  - {p}", file=sys.stderr)
                exit_code = 1
            else:
                print(f"{path}: repaired and valid")
        elif problems:
            print(f"{path}: invalid:")
            for p in problems:
                print(f"  - {p}")
            exit_code = 1
        else:
            print(f"{path}: valid")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
