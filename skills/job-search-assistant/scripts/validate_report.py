#!/usr/bin/env python3
"""校验公司尽调 HTML 报告：结构、内联 JS 语法、占位符残留、个人敏感信息。

用法:
    python3 validate_report.py <report.html>
    python3 validate_report.py <report.html> --template   # 校验模板自身，跳过占位符与章节数检查
    python3 validate_report.py <report.html> --allow-sensitive

退出码 0 表示通过，1 表示存在硬性失败项。警告不导致失败（可用 --allow-sensitive 关闭敏感词警告）。
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# 判定为「本人 L3」的高敏表述。公司薪酬数据（人均薪酬、挂牌月薪）不在其中，不会误报。
SENSITIVE_PATTERNS = [
    "本人底线", "本人期望", "理想区间", "当前年收入", "目前年收入",
    "税前年总包不低于", "薪酬底线", "固定月薪期望", "我的期望薪资",
    "家庭照护期", "家庭成员健康",
]
PLACEHOLDER_RE = re.compile(r"\{\{[A-Z0-9_]+\}\}")
INLINE_SCRIPT_RE = re.compile(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", re.S | re.I)


def extract_inline_js(html: str) -> str:
    return "\n".join(INLINE_SCRIPT_RE.findall(html)).strip()


def bracket_balance(js: str) -> bool:
    """node 不可用时的粗略回退：忽略字符串与注释后做括号配平。"""
    cleaned = re.sub(r"/\*.*?\*/", "", js, flags=re.S)
    cleaned = re.sub(r"//[^\n]*", "", cleaned)
    cleaned = re.sub(r"'(?:\\.|[^'\\])*'|\"(?:\\.|[^\"\\])*\"", "", cleaned)
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}
    for ch in cleaned:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    if not args:
        print("用法: python3 validate_report.py <report.html> [--template] [--allow-sensitive]")
        return 1

    path = Path(args[0]).resolve()
    is_template = "--template" in flags
    checks = []
    warnings = []
    failed = False

    def check(name, ok, detail=""):
        nonlocal failed
        checks.append({"name": name, "ok": bool(ok), "detail": detail})
        if not ok:
            failed = True

    if not path.exists():
        print(json.dumps({"ok": False, "error": "文件不存在", "path": str(path)}, ensure_ascii=False))
        return 1

    try:
        html = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print(json.dumps({"ok": False, "error": "文件不是 UTF-8"}, ensure_ascii=False))
        return 1

    check("文件可读且为 UTF-8", True, f"{len(html)} 字符")
    check("HTML 完整闭合", html.rstrip().endswith("</html>"))

    if not is_template:
        h2_count = len(re.findall(r"<h2[^>]*>", html, re.I))
        table_count = len(re.findall(r"<table[^>]*>", html, re.I))
        check("结论卡存在", "tldr" in html)
        check("章节数 >= 5", h2_count >= 5, f"h2={h2_count}")
        check("对照表格 >= 3", table_count >= 3, f"table={table_count}")
        check("来源与口径说明存在", "来源与口径" in html or "口径说明" in html)
        check("边界声明存在", "边界" in html and ("未投递" in html or "未联系" in html))
        placeholders = sorted(set(PLACEHOLDER_RE.findall(html)))
        check("无占位符残留", not placeholders, "、".join(placeholders[:8]))
    else:
        check("模板含占位符", bool(PLACEHOLDER_RE.search(html)))

    js = extract_inline_js(html)
    if js:
        node = shutil.which("node")
        if node:
            with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tmp:
                tmp.write(js)
                tmp_path = tmp.name
            proc = subprocess.run([node, "--check", tmp_path], capture_output=True, text=True)
            Path(tmp_path).unlink(missing_ok=True)
            check("内联 JS 语法 (node --check)", proc.returncode == 0, proc.stderr.strip()[:400])
        else:
            check("内联 JS 括号配平 (回退)", bracket_balance(js))
            warnings.append("未找到 node，仅做括号配平，未执行语法级校验")
    else:
        warnings.append("未发现内联 script，跳过 JS 校验（纯静态报告可忽略）")

    if "--allow-sensitive" not in flags:
        hits = [p for p in SENSITIVE_PATTERNS if p in html]
        if hits:
            warnings.append("疑似含本人 L3 表述，请人工确认: " + "、".join(hits))

    result = {
        "ok": not failed,
        "path": str(path),
        "checks": checks,
        "warnings": warnings,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
