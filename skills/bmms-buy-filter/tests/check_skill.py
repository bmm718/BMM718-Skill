#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""bmms-buy-filter 离线结构、合同与发布兼容性自检脚本。"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]
ALLOWED_ROOT_ITEMS = {
    "SKILL.md",
    "README.md",
    "open-source.yaml",
    "open-source.txt",
    "LICENSE",
    "LICENSE.txt",
    "references",
    "tests",
}
XHS_ALLOWED_SUFFIXES = {".md", ".txt", ".html", ".css", ".js", ".py", ".json", ".xml"}


def parse_frontmatter(text: str) -> dict[str, str]:
    normalized = text.replace("\r\n", "\n")
    match = re.match(r"^---\n(.*?)\n---", normalized, re.DOTALL)
    if not match:
        raise AssertionError("SKILL.md 缺少合法 YAML frontmatter")
    result: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, val = line.split(":", 1)
            result[key.strip()] = val.strip()
    return result


def main() -> int:
    errors: list[str] = []

    root_items = {p.name for p in SKILL_DIR.iterdir()}
    unexpected = sorted(root_items - ALLOWED_ROOT_ITEMS)
    if unexpected:
        errors.append(f"根目录存在白名单外文件或目录：{', '.join(unexpected)}")

    skill_md_path = SKILL_DIR / "SKILL.md"
    readme_path = SKILL_DIR / "README.md"
    cases_path = SKILL_DIR / "tests" / "cases.json"
    manifest_path = (
        SKILL_DIR / "open-source.yaml"
        if (SKILL_DIR / "open-source.yaml").is_file()
        else (SKILL_DIR / "open-source.txt" if (SKILL_DIR / "open-source.txt").is_file() else None)
    )

    for req in (skill_md_path, readme_path, cases_path):
        if not req.is_file():
            errors.append(f"缺少必要文件：{req.relative_to(SKILL_DIR)}")
    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1

    skill_text = skill_md_path.read_text(encoding="utf-8")
    readme_text = readme_path.read_text(encoding="utf-8")
    cases_data = json.loads(cases_path.read_text(encoding="utf-8"))

    fm = parse_frontmatter(skill_text)
    if fm.get("name") != "bmms-buy-filter":
        errors.append(f"frontmatter name 不匹配：{fm.get('name')}")
    if not fm.get("description") or len(fm["description"]) > 1024:
        errors.append("frontmatter description 缺失或超出 1024 字符")

    required_questions = cases_data.get("required_six_questions", [])
    if len(required_questions) != 6:
        errors.append(f"required_six_questions 必须正好 6 条，实际 {len(required_questions)} 条")
    for idx, question in enumerate(required_questions, 1):
        if question not in skill_text:
            errors.append(f"SKILL.md 缺少第 {idx} 条定稿底层问题：{question}")
        if question not in readme_text:
            errors.append(f"README.md 缺少第 {idx} 条定稿底层问题：{question}")

    for marker in ("第一步", "第二步", "第三步", "具体型号", "升级点", "使用频率", "存量旧物断舍离", "~/.bmms/bmms-buy-filter/"):
        if marker not in skill_text:
            errors.append(f"SKILL.md 缺少关键业务合同内容：{marker}")

    if manifest_path is not None:
        manifest_text = manifest_path.read_text(encoding="utf-8")
        if "status: open_ready_v1" not in manifest_text:
            errors.append(f"{manifest_path.name} 缺少 status: open_ready_v1")
        if "track: open" not in manifest_text:
            errors.append(f"{manifest_path.name} 缺少 track: open")
        if "distilled_from: []" not in manifest_text:
            errors.append(f"{manifest_path.name} 的 distilled_from 必须为空列表 []")

    cases = cases_data.get("cases", [])
    if len(cases) < 8:
        errors.append(f"回归测试场景不足：{len(cases)}")

    for path in sorted(SKILL_DIR.rglob("*")):
        if path.is_dir():
            if path.name == "__pycache__":
                errors.append(f"目录内不应残留缓存：{path.relative_to(SKILL_DIR)}")
            continue
        rel = path.relative_to(SKILL_DIR).as_posix()
        if rel not in {"open-source.yaml", "LICENSE"} and path.suffix not in XHS_ALLOWED_SUFFIXES:
            errors.append(f"文件后缀不在小红书平台兼容列表（除 open-source.yaml/LICENSE 外）：{rel}")
        text = path.read_text(encoding="utf-8")
        for link_target in re.findall(r"\]\((references/[^)]+)\)", text):
            if not (SKILL_DIR / link_target).is_file():
                errors.append(f"{rel} 引用了不存在的相对路径：{link_target}")

    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1

    print(f"[PASS] bmms-buy-filter 自检通过：6 条底层问题、三步合同、边界与测试集（{len(cases)} 组）全部核验完成。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
