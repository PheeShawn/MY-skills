#!/usr/bin/env python3
"""Liepin listing / job-page parsers used by the canonical discover scanner.

Effective 2026-12-01 (Asia/Shanghai). Fixes the systematic miss of headhunter
article pages (``/a/{id}.shtml``, often ``job_kind=1``) and anonymous employers.
"""
from __future__ import annotations

import json
import re
from urllib.parse import urljoin, urlparse, urlunparse

LIEPIN_ORIGIN = "https://www.liepin.com"
LIEPIN_PATH_RE = re.compile(r"^/(job|a)/(\d+)\.shtml$", re.I)
LIEPIN_URL_RE = re.compile(
    r"(?:https?:)?(?://(?:www\.)?liepin\.com)?(/(?:job|a)/\d+\.shtml)",
    re.I,
)
HREF_JOB_RE = re.compile(
    r'href=["\']((?:https?:)?(?://(?:www\.)?liepin\.com)?/(?:job|a)/\d+\.shtml)(?:\?[^"\']*)?["\'][^>]*>(.*?)</a>',
    re.S | re.I,
)
JOB_KIND_RE = re.compile(
    r'["\']?job[_-]?Kind["\']?\s*[:=]\s*["\']?(\d+)',
    re.I,
)
HEADHUNTER_MARK_RE = re.compile(
    r"猎头顾问|猎头职位|猎头代招|代招职位|猎头发布",
    re.I,
)
# 「某成都制药上市公司」「某医疗科技企业」etc. Do not treat a normal 公司 name as anonymous.
ANON_ORG_RE = re.compile(
    r"保密|未披露|公司名隐藏|匿名雇主|雇主隐藏|"
    r"某[\u4e00-\u9fffA-Za-z0-9]{0,20}(?:公司|企业|集团|药业|制药|医院|机构)",
)
RELATED_SEPS = ("相关职位", "看了又看", "热门公司招聘", "喜欢该职位的人还喜欢")
# Global cap for related-recommendation deep reads in one discover run.
RELATED_REC_GLOBAL_CAP = 40
HEADHUNTER_KINDS = {"1", "6"}


def normalize_liepin_url(url: str) -> str:
    """Strip query/fragment and force https://www.liepin.com/(job|a)/{id}.shtml."""
    raw = (url or "").strip()
    if not raw:
        return ""
    if raw.startswith("//"):
        raw = "https:" + raw
    elif raw.startswith("/"):
        raw = urljoin(LIEPIN_ORIGIN, raw)
    parts = urlparse(raw)
    path_m = LIEPIN_URL_RE.search(raw) or LIEPIN_URL_RE.search(parts.path or "")
    if path_m:
        path = path_m.group(1)
    else:
        path = parts.path or ""
    if not LIEPIN_PATH_RE.match(path):
        # still return a cleaned URL if it was a liepin link of another shape
        return urlunparse(("https", "www.liepin.com", path.rstrip("/"), "", "", ""))
    return f"{LIEPIN_ORIGIN}{path}"


def liepin_url_parts(url: str) -> tuple[str, str] | None:
    """Return ('job'|'a', id) or None."""
    n = normalize_liepin_url(url)
    m = re.search(r"/(job|a)/(\d+)\.shtml$", n, re.I)
    if not m:
        return None
    return m.group(1).lower(), m.group(2)


def liepin_raw_stem(url: str) -> str | None:
    """Filename stem for a deep-link raw dump (job_123 or a_82471839)."""
    parts = liepin_url_parts(url)
    if not parts:
        return None
    kind, jid = parts
    return f"{kind}_{jid}"


def strip_html(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = re.sub(r"&nbsp;", " ", s)
    s = re.sub(r"&amp;", "&", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def split_main_and_related(html: str) -> tuple[str, str]:
    """Cut listing HTML at the first related-recommendation marker.

    Main results are official hits for that query/company page. The tail is
    only a supplemental candidate pool and must not be written into a job
    fingerprint.
    """
    text = html or ""
    cut = len(text)
    for sep in RELATED_SEPS:
        i = text.find(sep)
        if i != -1:
            cut = min(cut, i)
    return text[:cut], text[cut:]


def extract_listing_jobs(html: str) -> list[tuple[str, str, str]]:
    """Return (canonical_url, title, loc_snip) for /job/ and /a/ anchors.

    Query strings are stripped before dedupe. Bare URLs in the HTML that are
    not inside an <a> are also collected, with an empty title/loc (the caller
    may fill them from a later deep read).
    """
    out: list[tuple[str, str, str]] = []
    seen: set[str] = set()

    def add(url: str, title: str, loc: str) -> None:
        n = normalize_liepin_url(url)
        if not n or not liepin_url_parts(n) or n in seen:
            return
        seen.add(n)
        out.append((n, title, loc))

    for m in HREF_JOB_RE.finditer(html or ""):
        inner = strip_html(m.group(2))
        title, loc = inner, ""
        mm = re.match(r"(.+?)\s*【\s*(.+?)\s*】", inner)
        if mm:
            title = mm.group(1).strip()
            loc = mm.group(2).strip()
        else:
            title = inner.split("  ")[0].strip()[:80]
        if not title or len(title) < 2:
            # keep the URL even if the anchor text is empty; title may come later
            title = title or ""
        add(m.group(1), title, loc)

    for m in LIEPIN_URL_RE.finditer(html or ""):
        add(m.group(1), "", "")

    return out


def is_anonymous_org(org: str) -> bool:
    o = (org or "").strip()
    if not o:
        return True
    return bool(ANON_ORG_RE.search(o))


def is_headhunter_job(html: str = "", url: str = "", job_kind: str | None = None) -> bool:
    """True for Liepin headhunter / agency posts.

    jobKind / job_kind 1 (article / headhunter) and 6 (classic headhunter),
    a /a/{id}.shtml URL, or an explicit 猎头顾问 / 代招 mark on the page.
    """
    parts = liepin_url_parts(url or "")
    if parts and parts[0] == "a":
        return True
    kinds: set[str] = set()
    if job_kind is not None and str(job_kind) != "":
        kinds.add(str(job_kind))
    for m in JOB_KIND_RE.finditer(html or ""):
        kinds.add(m.group(1))
    # also honour job_kind in the URL query
    if url:
        for m in re.finditer(r"job_kind=(\d+)", url, re.I):
            kinds.add(m.group(1))
    if kinds & HEADHUNTER_KINDS:
        return True
    if HEADHUNTER_MARK_RE.search(html or ""):
        return True
    return False


def parse_job(html: str, url: str = "") -> dict:
    """Parse a Liepin job or article page. Always sets headhunter for /a/,
    jobKind/job_kind 1 or 6, and explicit headhunter marks."""
    out = {
        "paused": "该职位已暂停招聘" in (html or ""),
        "title": "",
        "org": "",
        "loc": "",
        "date": "",
        "salary": "—",
        "desc": "",
        "headhunter": False,
        "job_kind": "",
        "anonymous_org": False,
    }
    mcfg = re.search(r"var \$CONFIG\s*=\s*(\{.*?\});\s*</script>", html or "", re.S)
    if mcfg:
        mk = JOB_KIND_RE.search(mcfg.group(1))
        if mk:
            out["job_kind"] = mk.group(1)
    if not out["job_kind"]:
        mk = JOB_KIND_RE.search(html or "")
        if mk:
            out["job_kind"] = mk.group(1)
    for m in re.finditer(
        r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        html or "",
        re.S,
    ):
        try:
            d = json.loads(m.group(1))
        except Exception:
            continue
        if not isinstance(d, dict) or d.get("@type") != "JobPosting":
            continue
        out["title"] = d.get("title") or ""
        out["date"] = (d.get("datePosted") or "")[:10] or "—"
        org = d.get("hiringOrganization") or {}
        out["org"] = org.get("name") or ""
        loc = d.get("jobLocation") or {}
        if isinstance(loc, list):
            loc = loc[0] if loc else {}
        if isinstance(loc, dict) and "address" in loc:
            loc = loc["address"]
        if isinstance(loc, dict):
            parts = [
                loc.get("addressLocality") or "",
                loc.get("addressRegion") or "",
                loc.get("streetAddress") or "",
            ]
            out["loc"] = " ".join(p for p in parts if p).strip() or (
                loc.get("addressLocality") or loc.get("addressRegion") or ""
            )
        out["desc"] = d.get("description") or ""
        bs = d.get("baseSalary") or {}
        if isinstance(bs, dict):
            val = bs.get("value") or {}
            if isinstance(val, dict):
                mn, mx = val.get("minValue"), val.get("maxValue")
                unit = (val.get("unitText") or "").upper()
                if mn or mx:
                    try:
                        mn_i = int(float(mn)) if mn is not None else None
                        mx_i = int(float(mx)) if mx is not None else None
                    except Exception:
                        mn_i = mx_i = None
                    if mn_i and mx_i:
                        if unit == "MONTH":
                            out["salary"] = f"{mn_i//1000}-{mx_i//1000}k"
                        elif unit == "YEAR":
                            out["salary"] = f"{mn_i}-{mx_i}"
                        else:
                            out["salary"] = f"{mn_i}-{mx_i}"
                    elif mx_i:
                        out["salary"] = str(mx_i)
        break
    if not out["title"]:
        mt = re.search(r"<title[^>]*>【([^】]+)", html or "")
        if mt:
            out["title"] = mt.group(1)
    out["headhunter"] = is_headhunter_job(html or "", url=url, job_kind=out["job_kind"] or None)
    out["anonymous_org"] = is_anonymous_org(out["org"])
    return out


def tag_headhunter_or_anon(info: dict) -> bool:
    """Whether the parsed job should carry the「猎头／代招」tag (and not be dropped)."""
    return bool(info.get("headhunter") or info.get("anonymous_org") or is_anonymous_org(info.get("org") or ""))
