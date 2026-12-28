#!/usr/bin/env python3
"""Shared title-screening rules for official, domestic and Liepin scans.

2026-11-12: after AIT Value & Performance Lead (4966408) was found on
Pfizer's official list from 2026-11-06 onward but never entered deep
review, senior AI / AIT / technology-strategy titles are kept for body
review even when the title does not say Product or Enablement.
The same day, AI / AIT / digital-transformation program operations,
PMO and coordination titles were also required to enter the list and be
scored (score may be lower); they must not be dropped only because they
are not product roles.

2026-12-01: Python 3 treats CJK as word characters, so \\bAI\\b missed
titles such as「AI应用与变革负责人」and「科伦总部-AI应用与变革专家/高级经理/副总监」.
AI / AIT are now matched with Latin-letter boundaries. Chinese senior
titles in AI应用 / 变革 / 赋能 / 转型 / 采用 are kept (负责人 / 专家 /
总监 / 副总监 / 高级经理 — not bare「经理」). Engineering titles such as
「AI应用工程师」are still dropped. Dropped China-area senior AI / 变革
titles must be documented, never silently discarded.

2026-12-02 (user confirmed): two-layer screening. Titles that can be
hard-excluded (medical reps, CRA, MSL, pure engineering, and other
existing EXCL / engineering items) are dropped without reading the
body. All remaining official-list postings must be judged by the job
body: include if the work is related to product, digitalization, AI or
enablement, even when those words are absent from the title. Liepin and
wide-keyword scans may still coarse-filter by title, but ambiguous
titles (at least: 工具, 解决方案, 中心, 平台, 业务规划) must be
body-read. Do not dump bare「解决方案经理」or all marketing-function
roles into the table. Do not tag frontline digital-tool roles as
观察·售前 unless the body is actually presales.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path.cwd()
EXCLUSIONS_PATH = ROOT / "explicit-exclusions.md"

# Latin-letter boundaries: "AI应用" / "AI变革" / "AI Innovation" match;
# "PAID" / "EMAIL" / "WAIT" do not. Do not use \\b — CJK is \\w in Python 3.
AI_TOKEN = r"(?<![A-Za-z])(?:AI|AIT)(?![A-Za-z])"

EN_SENIOR = r"(?:Lead(?! Analyst)|Head|Director|Managers?|Owner|Principal)"
# 高级经理, not bare 经理. 总监 also covers 副总监.
CN_SENIOR = r"(?:负责人|专家|副总监|总监|高级经理)"
# 「应用」only as the compound AI应用, not bare 应用负责人.
CN_TOPIC = r"(?:变革|赋能|转型|采用)"

# Senior AI / technology-transformation titles that the older Product /
# Enablement keyword list missed. "Lead Analyst" is not treated as Lead.
AI_SENIOR_KEEP_RE = re.compile(
    r"Technology (?:Strategy|Adoption)|"
    r"Engagement (?:&|and) Transformation|"
    r"人工智能|"
    r"技术策略|技术采用|"
    rf"{AI_TOKEN}.{{0,60}}{EN_SENIOR}|"
    rf"{EN_SENIOR}.{{0,60}}{AI_TOKEN}|"
    rf"(?:{AI_TOKEN}|人工智能|数字化转型|数字化).{{0,60}}{CN_SENIOR}|"
    rf"{CN_SENIOR}.{{0,60}}(?:{AI_TOKEN}|人工智能|数字化转型|数字化)|"
    rf"(?:{AI_TOKEN}\s*应用|AI应用).{{0,60}}{CN_SENIOR}|"
    rf"{CN_SENIOR}.{{0,60}}(?:{AI_TOKEN}\s*应用|AI应用)|"
    rf"{CN_TOPIC}.{{0,60}}{CN_SENIOR}|"
    rf"{CN_SENIOR}.{{0,60}}{CN_TOPIC}|"
    rf"(?:{AI_TOKEN}|人工智能|数字化转型|Digital Transformation).{{0,60}}(?:\bPMO\b|项目运营|项目协调|Program (?:&|and) Operations?)|"
    rf"(?:\bPMO\b|项目运营|项目协调|Program (?:&|and) Operations?).{{0,60}}(?:{AI_TOKEN}|人工智能)",
    re.I,
)

# Titles that may contain AI / Digital but are known engineering or FDE
# tracks and should not enter the in-recruitment table from the title alone.
# Chinese 工程师 covers AI应用工程师 / AI算法工程师 / 开发工程师, and does
# not match 产品/变革 负责人、专家、总监、高级经理.
ENGINEERING_EXCL_RE = re.compile(
    r"Infrastructure (?:& |and )?Platform Engineer|Platform Engineer|"
    r"\bData Engineers?\b|Data Engineering|"
    r"Enterprise Engineering|"
    r"Forward Deployment|"
    r"Lead Analyst|"
    r"Software Engineer|Infrastructure Engineer|"
    r"算法工程师|开发工程师|软件工程师|研发工程师|数据工程师|"
    r"程序员|开发者|"
    r"工程师",
    re.I,
)

DOCUMENT_IF_DROPPED_RE = re.compile(
    rf"{AI_TOKEN}|人工智能|数字化|Digital|Transformation|"
    r"Technology (?:Strategy|Adoption)|技术策略|技术采用|"
    r"AI应用|变革|赋能",
    re.I,
)
SENIOR_LEVEL_RE = re.compile(
    r"Lead(?! Analyst)|Head|Director|Managers?|Owner|Principal|"
    r"总监|副总监|负责人|总监级|专家|高级经理",
    re.I,
)


def hits_ai_senior(title: str) -> bool:
    return bool(AI_SENIOR_KEEP_RE.search(title or ""))


def is_engineering_title(title: str) -> bool:
    return bool(ENGINEERING_EXCL_RE.search(title or ""))


def should_document_if_dropped(title: str) -> bool:
    """True when a dropped China-area title must be written to
    explicit-exclusions (or 待审), never silently discarded."""
    t = title or ""
    return bool(DOCUMENT_IF_DROPPED_RE.search(t) and SENIOR_LEVEL_RE.search(t))


def title_keep_extra(title: str) -> tuple[bool, str]:
    """Extra keep/drop on top of each channel's existing keyword list."""
    t = title or ""
    if is_engineering_title(t):
        return False, "engineering_excl"
    if hits_ai_senior(t):
        return True, "ai_senior"
    return False, "no_keep"


def load_explicit_exclusion_ids(path: Path | None = None) -> set[str]:
    """Requisition / job ids listed in explicit-exclusions.md."""
    p = path or EXCLUSIONS_PATH
    if not p.exists():
        return set()
    ids: set[str] = set()
    for m in re.findall(r"\b(\d{7,})\b", p.read_text()):
        ids.add(m)
    for m in re.findall(r"\b(R-?\d{5,})\b", p.read_text(), re.I):
        ids.add(m.upper())
    return ids


def is_explicitly_excluded(req_or_url: str, path: Path | None = None) -> bool:
    ids = load_explicit_exclusion_ids(path)
    text = req_or_url or ""
    for i in ids:
        if i and i in text:
            return True
    return False


# ---------------------------------------------------------------------------
# 2026-12-02 two-layer screen: title hard-exclude, then body relevance
# ---------------------------------------------------------------------------

from dataclasses import dataclass, field

DROP = "drop"
KEEP = "keep"
NEED_BODY = "need_body"

# Digital / product / AI / enablement in the title is a clear keep, except
# when the title is only an ambiguous "solution / platform / center / tools /
# business-planning" label without those theme words.
CLEAR_KEEP_RE = re.compile(
    r"Product Manager|Product Owner|Product Director|Head of Product|Head of Digital|"
    r"VP Product|Vice President.?Product|Technical Product|Digital Health|"
    r"Digital Enablement|Digital Capability|Digital Customer|Digital Platform|"
    r"Digital Solutions? Manager|AI (?:& |and )?Technology Product|AI Product|"
    r"AI Agent|Platform Product|Senior Product Manager|Sr\.? Product Manager|"
    r"Associate Product Manager|Digital Transformation|Business Technology|"
    r"Digital\s*(?:&|and)\s*Technology|"
    r"产品经理|产品总监|产品负责人|数据产品|平台产品|数字化|数字健康|"
    r"Digital Lab|Clinical AI|Applied AI|Unified Experience|Digital HCP|"
    r"Patient Product Solution|DPS APAC Digital|AI Transformation|AI Commercial|"
    r"AI应用|AI变革|AI赋能|变革负责人|技术采用|数字化转型|"
    r"信息化负责人|信息化产品|数字产品|数字解决方案|"
    r"Enablement|Head of Digital|Service Delivery|"
    r"实施交付|"
    r"Solution Consultant|Solutions? Consultant|售前|Pre-Sales|Presales",
    re.I,
)

# Existing EXCL / sales / CRA / MSL / intern / brand-PM tracks that can be
# dropped from the title alone. A title that also names product / digital /
# AI / enablement is not hard-excluded here (body or clear-keep will decide).
HARD_EXCL_RE = re.compile(
    r"(?<![A-Za-z])(?:CRA|MSL|SMO)(?![A-Za-z])|Clinical Research Associate|Medical Science Liaison|"
    r"Sales Representative|Medical Representative|医药代表|销售代表|"
    r"医学信息沟通|信息沟通专员|Medical Infocomm|Professional Medical Representative|"
    r"Brand Manager|品牌经理|Therapy Area|治疗领域|"
    r"Marketing Manager(?!.*Digital)|Senior Brand|Brand Strategy|"
    r"Software Engineer|Data Scientist|ML Engineer|Machine Learning Engineer|"
    r"算法工程师|开发工程师|全栈|前端|后端|测试工程师|"
    r"Manufacturing Technician|Quality Assurance Engineer|QC Manager|"
    r"Account Partner|Account Executive|District Mgr|District Manager|"
    r"EP Product Director|Scientific Licensing|"
    r"Associate Engineer|Inside Sales|HR Director|"
    r"Data Protection|"
    r"校招|管培生|应届|实习|实习生|"
    r"学术推广|销售工程师|"
    r"临床协调|注册专员|注册工程师|"
    r"药物警戒专员|医学专员|人事专员|招聘专员|"
    r"运维工程师|系统运维|纯运维|"
    r"前端开发|后端开发|Java开发|"
    r"医药产品经理",
    re.I,
)

# Pure sales leadership titles, unless the title itself also says
# product / digital / AI / enablement.
SALES_LEADER_RE = re.compile(
    r"销售负责人|销售总监|销售经理|地区经理|零售代表|零售销售|"
    r"大客户销售|Inside Sales|Account Executive",
    re.I,
)

BRAND_PM_RE = re.compile(
    r"(Brand|Therapy|Immunology|Oncology|Neuroscience|Radiology|Dermatolog|Aesthetic)"
    r".{0,40}Product Manager|"
    r"Product Manager.{0,40}(Brand|Therapy|Marketing)|"
    r"制剂商业化产品经理|产品市场经理|产品市场专员|国际产品市场|"
    r"BBU|免疫皮科|免疫风湿|麻醉领域",
    re.I,
)

THEME_IN_TITLE_RE = re.compile(
    rf"数字化|数字健康|数字工具|数字平台|Digital|Enablement|赋能|"
    rf"{AI_TOKEN}|人工智能|产品经理|产品总监|产品负责|Product|"
    rf"信息化|技术采用|变革|转型",
    re.I,
)

# Ambiguous titles that Liepin / wide searches must body-read even when
# they do not contain a clear-keep keyword. Official lists body-read every
# non-excluded leftover, including these.
AMBIGUOUS_TITLE_RE = re.compile(
    r"工具|解决方案|中心|平台|业务规划|"
    r"\bToolkit\b|\bTooling\b|\bTools?\b|"
    r"\bPlatform\b|\bCenter\b|\bCentre\b|"
    r"Solutions?(?!\s*Consultant)|"
    r"Business Planning",
    re.I,
)

REVIEW_TITLE_RE = re.compile(
    r'\b(?:DDIT|FDE|CIO|IT\s*BP|PMO|IT|AI|Data|Digital|Technology|Transformation|Enablement)\b|'
    r'Technology Business Partner|IT Business Partner|Business Partner|Head of IT|IT Head|Forward Deployment|'
    r'信息总监|信息化负责人|技术采用|转型|变革|赋能|产品|项目|解决方案|平台|AI应用',re.I,
)

PRESALES_RE = re.compile(
    r"售前|Pre-?Sales|Presales|Solution Consultant|Solutions? Consultant",
    re.I,
)

# Explainable body / title theme hits. 「数字营销」alone is not enough.
BODY_THEME_RULES: list[tuple[str, re.Pattern]] = [
    ("数字化", re.compile(r"数字化")),
    ("数字工具", re.compile(r"数字工具包|数字工具")),
    ("数字健康", re.compile(r"数字健康|Digital Health", re.I)),
    ("数字平台", re.compile(r"数字平台|数字解决方案")),
    ("Digital", re.compile(r"\bDigital\b", re.I)),
    ("赋能", re.compile(r"赋能|Enablement", re.I)),
    ("AI", re.compile(rf"{AI_TOKEN}|人工智能")),
    ("产品管理", re.compile(
        r"产品经理|产品总监|产品负责|产品所有者|Product Manager|"
        r"Product Owner|Head of Product|技术产品|平台产品|数据产品",
        re.I,
    )),
    ("数字化转型", re.compile(r"数字化转型|Digital Transformation", re.I)),
    ("信息化", re.compile(r"信息化")),
    ("前线数字工具", re.compile(
        r"(?:前线|一线).{0,30}(?:数字)?工具|"
        r"工具(?:解决方案|中心).{0,80}数字|"
        r"标准化工具.{0,40}数字|数字.{0,40}标准化工具"
    )),
]


@dataclass
class BodyDecision:
    keep: bool
    reason: str
    hits: list[str] = field(default_factory=list)
    observe_presales: bool = False


@dataclass
class ScreenDecision:
    keep: bool
    stage: str
    reason: str
    hits: list[str] = field(default_factory=list)
    observe_presales: bool = False
    pending: bool = False
    gate: str = ""


def _has_theme_in_title(title: str) -> bool:
    return bool(THEME_IN_TITLE_RE.search(title or ""))


def title_hard_exclude(title: str) -> tuple[bool, str]:
    """True when the title can be dropped without reading the body."""
    t = title or ""
    if is_engineering_title(t):
        return True, "engineering_excl"
    if HARD_EXCL_RE.search(t) and not _has_theme_in_title(t):
        return True, "excl"
    if SALES_LEADER_RE.search(t) and not _has_theme_in_title(t):
        return True, "sales_excl"
    if BRAND_PM_RE.search(t) and not _has_theme_in_title(t):
        return True, "brand_pm"
    return False, ""


def title_clear_keep(title: str) -> tuple[bool, str]:
    """Title already names product / digital / AI / enablement (or presales).

    Bare「解决方案经理」/「平台经理」/「中心负责人」/「业务规划经理」
    without those theme words are *not* clear keeps.
    """
    t = title or ""
    if is_engineering_title(t):
        return False, "engineering_excl"
    if hits_ai_senior(t):
        return True, "ai_senior"
    if PRESALES_RE.search(t) and not is_engineering_title(t):
        return True, "presales_title"
    if CLEAR_KEEP_RE.search(t):
        return True, "clear_keep"
    return False, "no_keep"


def title_is_ambiguous(title: str) -> bool:
    return bool(AMBIGUOUS_TITLE_RE.search(title or ""))


def classify_title(title: str, *, channel: str = "official") -> tuple[str, str]:
    """Return (DROP|KEEP|NEED_BODY, reason).

    channel:
      official — after a hard exclude, leftover titles are KEEP or NEED_BODY
      liepin / wide — leftover titles are KEEP, or NEED_BODY only when ambiguous
    """
    if re.search(r'Forward Deployment|\b(?:FDE|DDIT|CIO|IT\s*BP)\b|IT Business Partner|Technology Business Partner|信息总监|IT Head|Head of IT', title or '', re.I):
        return NEED_BODY, 'role_requires_body'
    dropped, why = title_hard_exclude(title)
    if dropped:
        return DROP, why
    kept, why = title_clear_keep(title)
    if kept:
        return KEEP, why
    ch = (channel or "official").lower()
    if ch in {"official", "domestic_official", "domestic"}:
        return NEED_BODY, "official_need_body"
    if title_is_ambiguous(title) or REVIEW_TITLE_RE.search(title or ""):
        return NEED_BODY, "ambiguous_title"
    return DROP, "no_keep"


def is_presales(title: str, body: str = "") -> bool:
    """True only when the role is actually presales, not merely「解决方案」."""
    # Only an explicit presales role in the title reliably identifies the track.
    # The caller reads the JD for the actual mandate when keywords appear in the body.
    return bool(re.search(r'售前|Pre-?Sales|Presales', title or '',re.I))


def collect_theme_hits(text: str) -> list[str]:
    blob = text or ""
    hits: list[str] = []
    seen: set[str] = set()
    for label, pat in BODY_THEME_RULES:
        if pat.search(blob) and label not in seen:
            seen.add(label)
            hits.append(label)
    return hits


def body_is_relevant(title: str, body: str) -> BodyDecision:
    """Explainable body rule: related to 产品 / 数字化 / AI / 赋能?

    Marketing function category is ignored (neither a keep nor a drop).
    Bare solution-selling language without a theme hit is dropped.
    Frontline / field digital tools are kept when the body shows 数字工具
    or 数字化需求, and are not tagged 观察·售前.
    """
    title = title or ""
    body = body or ""
    blob = f"{title}\n{body}"
    hits = collect_theme_hits(blob)
    observe = is_presales(title, body)
    if hits:
        return BodyDecision(
            keep=True,
            reason="body_theme:" + "+".join(hits),
            hits=hits,
            observe_presales=observe,
        )
    return BodyDecision(
        keep=False,
        reason="body_unrelated",
        hits=[],
        observe_presales=False,
    )


def screen_role(
    title: str,
    body: str | None = None,
    *,
    channel: str = "official",
) -> ScreenDecision:
    """Combine title gate and body relevance. Pending when body is required but missing."""
    gate, why = classify_title(title, channel=channel)
    if gate == DROP:
        return ScreenDecision(
            keep=False, stage="title", reason=why, gate=gate,
        )
    if gate == KEEP:
        return ScreenDecision(
            keep=True,
            stage="title",
            reason=why,
            observe_presales=is_presales(title, body or ""),
            gate=gate,
        )
    # NEED_BODY
    if body is None or not str(body).strip():
        return ScreenDecision(
            keep=False,
            stage="need_body",
            reason="body_missing",
            pending=True,
            gate=gate,
        )
    dec = body_is_relevant(title, body)
    return ScreenDecision(
        keep=dec.keep,
        stage="body",
        reason=dec.reason,
        hits=dec.hits,
        observe_presales=dec.observe_presales,
        gate=gate,
    )


def official_accept(
    title: str,
    *,
    body: str | None = None,
    fetch_body=None,
) -> ScreenDecision:
    """Helper for official-list scanners: drop / keep-by-title / fetch+body.

    fetch_body is a zero-arg callable that returns the job-body text.
    If the body cannot be fetched, the decision is pending (not a silent keep).
    """
    dec = screen_role(title, body, channel="official")
    if not dec.pending:
        return dec
    text = None
    if fetch_body is not None:
        try:
            text = fetch_body()
        except Exception as exc:  # noqa: BLE001 — scanners log the reason
            return ScreenDecision(
                keep=False,
                stage="need_body",
                reason=f"body_fetch_failed:{exc}",
                pending=True,
                gate=NEED_BODY,
            )
    if text is None or not str(text).strip():
        return ScreenDecision(
            keep=False,
            stage="need_body",
            reason="body_missing",
            pending=True,
            gate=NEED_BODY,
        )
    return screen_role(title, text, channel="official")
