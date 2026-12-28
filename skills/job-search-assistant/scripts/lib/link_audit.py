#!/usr/bin/env python3
"""Bind and audit inventory hyperlinks by job ID.

openpyxl's Worksheet.delete_rows() moves cell values but does not shift
hyperlinks. After any insert/delete/sort, rebind links from job-ids.md
instead of trusting existing hrefs.
"""
from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

from openpyxl.utils import get_column_letter
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill

ROOT = Path.cwd()
IDS_PATH = ROOT / "job-ids.md"

LINK_FONT = Font(name="微软雅黑", size=10, color="0563C1", underline="single")
BODY_ALIGN = Alignment(vertical="center", wrap_text=True)
THIN = Border(
    left=Side(style="thin", color="D0D7DE"),
    right=Side(style="thin", color="D0D7DE"),
    top=Side(style="thin", color="D0D7DE"),
    bottom=Side(style="thin", color="D0D7DE"),
)

# Official-host hints for a company-name vs URL sanity check.
# Third-party boards (Liepin etc.) are allowed for any company.
HOST_HINTS = [
    ("礼来", ("lilly",)),
    ("Lilly", ("lilly",)),
    ("Veeva", ("veeva",)),
    ("辉瑞", ("pfizer", "tupu360")),
    ("Pfizer", ("pfizer", "tupu360")),
    ("武田", ("takeda",)),
    ("Takeda", ("takeda",)),
    ("罗氏", ("roche",)),
    ("Roche", ("roche",)),
    ("艾伯维", ("abbvie",)),
    ("AbbVie", ("abbvie",)),
    ("诺和诺德", ("novonordisk", "novo-nordisk")),
    ("阿斯利康", ("astrazeneca",)),
    ("赛诺菲", ("sanofi",)),
    ("强生", ("jnj", "janssen", "johnson", "jj.wd", "its.jnj")),
    ("GSK", ("gsk", "mokahr")),
    ("默沙东", ("msd", "merck", "ajinga")),
    ("吉利德", ("gilead",)),
    ("百时美", ("bms", "bristol")),
    ("勃林格", ("boehringer",)),
    ("拜耳", ("bayer", "mokahr")),
    ("美敦力", ("medtronic",)),
    ("诺华", ("novartis", "moseeker")),
    ("安进", ("amgen",)),
    ("复星", ("fosun", "moseeker")),
    ("泰格", ("tigermed", "zhiye.com")),
    ("GE HealthCare", ("gehc", "gehealthcare", "ge.com")),
    ("丹纳赫", ("danaher",)),
    ("Abbott", ("abbott",)),
    ("雅培", ("abbott",)),
    ("欧加隆", ("organon", "zhiye")),
    ("IQVIA", ("iqvia",)),
    ("艾昆纬", ("iqvia",)),
    ("药明", ("wuxi", "wuxiapptec", "zhiye")),
]
THIRD_PARTY = ("liepin.com", "linkedin.com", "zhipin.com", "51job.com", "zhaopin.com")


def norm_url(url: str | None) -> str:
    u = urlparse(url or '')
    q = [(k,v) for k,v in parse_qsl(u.query, keep_blank_values=True) if not k.lower().startswith('utm_')]
    return urlunparse((u.scheme.lower(),u.netloc.lower(),u.path.rstrip('/'),u.params,urlencode(q),u.fragment))


def load_job_id_urls(path: Path | None = None) -> dict[str, str]:
    text = (path or IDS_PATH).read_text()
    out: dict[str, str] = {}
    for line in text.splitlines():
        m = re.match(r"\|\s*(JD\d+)\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|", line)
        if not m:
            continue
        jid, _co, _title, _status, url = [x.strip() for x in m.groups()]
        if url.startswith("http"):
            out[jid] = url
    return out


def _cell_url(cell) -> str | None:
    if cell.hyperlink and cell.hyperlink.target:
        return cell.hyperlink.target
    val = cell.value
    if isinstance(val, str) and val.startswith("http"):
        return val
    return None


def _clear_col_hyperlinks(ws, col_idx: int) -> None:
    letter = get_column_letter(col_idx)
    if hasattr(ws, "_hyperlinks"):
        kept = []
        for h in ws._hyperlinks:
            ref = str(getattr(h, "ref", "") or "")
            if ref.split(":")[0].rstrip("0123456789") == letter:
                continue
            kept.append(h)
        ws._hyperlinks = kept


def is_liepin(url: str | None) -> bool:
    return bool(url) and "liepin.com" in url.lower()


def load_job_id_linkmap(path: Path | None = None) -> dict[str, dict[str, str]]:
    """Parse job-ids.md. Primary URL is column 5; any extra https on the line
    is kept as the other channel (官网 vs 猎聘)."""
    text = (path or IDS_PATH).read_text()
    out: dict[str, dict[str, str]] = {}
    for line in text.splitlines():
        m = re.match(r"\|\s*(JD\d+)\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|", line)
        if not m:
            continue
        jid, _co, _title, _status, url_cell = [x.strip() for x in m.groups()]
        if jid in out:
            raise ValueError(f"job-ids 明细编号重复：{jid}")
        urls = re.findall(r"https?://[^\s|]+", line)
        official = next((u for u in urls if not is_liepin(u)), "")
        liepin = next((u for u in urls if is_liepin(u)), "")
        primary = ""
        if url_cell.startswith("http"):
            primary = url_cell.split()[0].strip()
        else:
            primary = official or liepin
        out[jid] = {"primary": primary, "official": official, "liepin": liepin}
    return out


def _bind_link_cell(cell, url: str | None) -> None:
    cell.hyperlink = None
    if url:
        cell.value = "打开链接"
        cell.hyperlink = url
        cell.font = LINK_FONT
        cell.alignment = BODY_ALIGN
        cell.border = THIN
    else:
        cell.value = None


def rebind_sheet(ws, url_by_id: dict[str, str], linkmap: dict[str, dict[str, str]] | None = None) -> int:
    """Rewrite link column(s) from job-ids. Supports legacy 「链接」 and
    2026-12-02 「官网链接」/「猎聘链接」."""
    headers = [c.value for c in ws[1]]
    if "ID" not in headers:
        return 0
    i_id = headers.index("ID")
    n = 0
    linkmap = linkmap or {jid: {"primary": u, "official": "" if is_liepin(u) else u, "liepin": u if is_liepin(u) else ""} for jid, u in url_by_id.items()}
    if "官网链接" in headers and "猎聘链接" in headers:
        i_off = headers.index("官网链接")
        i_lp = headers.index("猎聘链接")
        _clear_col_hyperlinks(ws, i_off + 1)
        _clear_col_hyperlinks(ws, i_lp + 1)
        for row in ws.iter_rows(min_row=2):
            jid = row[i_id].value
            rec = linkmap.get(jid) or {}
            _bind_link_cell(row[i_off], rec.get("official") or None)
            _bind_link_cell(row[i_lp], rec.get("liepin") or None)
            if rec.get("official") or rec.get("liepin"):
                n += 1
        return n
    if "链接" not in headers:
        return 0
    i_link = headers.index("链接")
    _clear_col_hyperlinks(ws, i_link + 1)
    for row in ws.iter_rows(min_row=2):
        jid = row[i_id].value
        rec = linkmap.get(jid) or {}
        url = rec.get("primary") or url_by_id.get(jid) if jid else None
        _bind_link_cell(row[i_link], url)
        if url:
            n += 1
    return n


def company_host_ok(company: str | None, url: str | None) -> bool:
    if not url:
        return False
    if any(t in url.lower() for t in THIRD_PARTY):
        return True
    host = (urlparse(url).netloc + " " + url).lower()
    c = company or ""
    for key, kws in HOST_HINTS:
        if key.lower() in c.lower():
            return any(k in host for k in kws)
    return True  # no mapping: don't fail unknown employers


def audit_sheet(ws, url_by_id: dict[str, str], sheet_name: str, linkmap: dict[str, dict[str, str]] | None = None) -> list[str]:
    headers = [c.value for c in ws[1]]
    if "ID" not in headers:
        return []
    i_id = headers.index("ID")
    i_co = headers.index("公司") if "公司" in headers else None
    linkmap = linkmap or {jid: {"primary": u, "official": "" if is_liepin(u) else u, "liepin": u if is_liepin(u) else ""} for jid, u in url_by_id.items()}
    problems: list[str] = []
    dual = "官网链接" in headers and "猎聘链接" in headers
    i_off = headers.index("官网链接") if dual else None
    i_lp = headers.index("猎聘链接") if dual else None
    i_link = headers.index("链接") if "链接" in headers else None
    if not dual and i_link is None:
        return []
    for i, row in enumerate(ws.iter_rows(min_row=2), start=2):
        jid = row[i_id].value
        company = row[i_co].value if i_co is not None else None
        rec = linkmap.get(jid) or {}
        if jid and not rec:
            problems.append(f"{sheet_name} {jid}：未在 job-ids 登记")
        if dual:
            href_o = _cell_url(row[i_off])
            href_l = _cell_url(row[i_lp])
            if not jid:
                if href_o or href_l:
                    problems.append(f"{sheet_name} 第{i}行：无 ID 却有链接")
                continue
            if not href_o and not href_l:
                problems.append(f"{sheet_name} {jid}：官网链接与猎聘链接均为空")
                continue
            want_o = rec.get("official") or ""
            want_l = rec.get("liepin") or ""
            if want_o and norm_url(href_o) != norm_url(want_o):
                problems.append(f"{sheet_name} {jid}：官网链接与 job-ids 不一致")
            if want_l and norm_url(href_l) != norm_url(want_l):
                problems.append(f"{sheet_name} {jid}：猎聘链接与 job-ids 不一致")
            if href_o and want_o == "" and not is_liepin(href_o) and rec.get("primary") and norm_url(href_o) != norm_url(rec["primary"]) and is_liepin(rec["primary"]):
                # official cell filled but registry has no official URL
                problems.append(f"{sheet_name} {jid}：官网链接未在 job-ids 登记")
            if href_o and not company_host_ok(company, href_o):
                problems.append(f"{sheet_name} {jid}：官网链接域名与公司「{company}」不符：{href_o}")
            if href_l and not company_host_ok(company, href_l):
                problems.append(f"{sheet_name} {jid}：猎聘链接域名与公司「{company}」不符：{href_l}")
            continue
        href = _cell_url(row[i_link])
        if not jid:
            if href:
                problems.append(f"{sheet_name} 第{i}行：无 ID 却有链接 {href}")
            continue
        want = rec.get("primary") or url_by_id.get(jid)
        if not href:
            problems.append(f"{sheet_name} {jid}：缺少链接")
            continue
        if want and norm_url(href) != norm_url(want):
            problems.append(f"{sheet_name} {jid}：链接与 job-ids 不一致")
        if not company_host_ok(company, href):
            problems.append(f"{sheet_name} {jid}：链接域名与公司「{company}」不符：{href}")
    return problems


def audit_workbook(path: Path, ids_path: Path | None = None) -> list[str]:
    from openpyxl import load_workbook

    url_by_id = load_job_id_urls(ids_path)
    linkmap = load_job_id_linkmap(ids_path)
    wb = load_workbook(path)
    problems: list[str] = []
    for name in ("在招全表", "已确认下架", "因上线过久忽略"):
        if name in wb.sheetnames:
            problems.extend(audit_sheet(wb[name], url_by_id, name, linkmap=linkmap))
    wb.close()
    return problems


def rebind_workbook(path: Path, dest: Path | None = None, ids_path: Path | None = None) -> int:
    from openpyxl import load_workbook

    url_by_id = load_job_id_urls(ids_path)
    linkmap = load_job_id_linkmap(ids_path)
    wb = load_workbook(path)
    n = 0
    for name in ("在招全表", "已确认下架", "因上线过久忽略"):
        if name in wb.sheetnames:
            n += rebind_sheet(wb[name], url_by_id, linkmap=linkmap)
    out = dest or path
    wb.save(out)
    return n
