#!/usr/bin/env python3
"""yuanyu-defense 每小时进化内核。

纯标准库、离线可跑、零凭据。做三件事：
1. 校验文件完整性（四件套＋证据包在位）；
2. 逐行对账 README 与 docs/architecture.md 中的五层×元御落位映射表；
3. 向 archive/evolution-log.jsonl 追加一条带 UTC 时间戳的进化记录（只增不覆盖）。

退出码：0 全部通过；1 存在校验失败。
"""

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "README.md",
    "SKILL.md",
    "AGENTS.md",
    "llms.txt",
    "docs/agent-setup.md",
    "docs/EVIDENCE.md",
    "docs/architecture.md",
    "docs/priority-playbook.md",
    "kernel/evolve.py",
    ".github/workflows/evolve.yml",
    "LICENSE",
]

# 五层名 → 该层映射行必须出现的元御落位关键词
MAPPING_EXPECT = {
    "情报层": ["L2", "横切"],
    "边界层": ["L1", "L2"],
    "检测层": ["L2", "L5"],
    "红队层": ["L6", "横切"],
    "治理层": ["L0", "L4"],
}


def check_files() -> list:
    missing = [f for f in REQUIRED_FILES if not (REPO_ROOT / f).is_file()]
    return missing


def extract_mapping_rows(text: str) -> dict:
    """从 Markdown 表格中提取 防御五层 → 该行整行文本。"""
    rows = {}
    for line in text.splitlines():
        m = re.match(r"^\|\s*(情报层|边界层|检测层|红队层|治理层)\s*\|(.+)\|\s*$", line)
        if m:
            rows[m.group(1)] = m.group(2)
    return rows


def check_mapping() -> list:
    errors = []
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    arch = (REPO_ROOT / "docs/architecture.md").read_text(encoding="utf-8")
    r_rows = extract_mapping_rows(readme)
    a_rows = extract_mapping_rows(arch)
    for layer, keywords in MAPPING_EXPECT.items():
        for source, rows in (("README.md", r_rows), ("docs/architecture.md", a_rows)):
            if layer not in rows:
                errors.append(f"{source}: 缺少 {layer} 映射行")
                continue
            row = rows[layer]
            for kw in keywords:
                if kw not in row:
                    errors.append(f"{source}: {layer} 映射行缺少元御落位关键词 {kw}")
    # 两处映射表逐行一致（去掉空白后比对）
    for layer in MAPPING_EXPECT:
        if layer in r_rows and layer in a_rows:
            if re.sub(r"\s+", "", r_rows[layer]) != re.sub(r"\s+", "", a_rows[layer]):
                errors.append(f"{layer}: README 与 docs/architecture.md 映射行不一致")
    return errors


def append_record(checks: dict) -> Path:
    archive_dir = REPO_ROOT / "archive"
    archive_dir.mkdir(exist_ok=True)
    log = archive_dir / "evolution-log.jsonl"
    record = {
        "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "files_ok": not checks["missing_files"],
        "mapping_ok": not checks["mapping_errors"],
        "missing_files": checks["missing_files"],
        "mapping_errors": checks["mapping_errors"],
    }
    with log.open("a", encoding="utf-8") as f:  # append-only，只增不覆盖
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
    return log


def main() -> int:
    checks = {
        "missing_files": check_files(),
        "mapping_errors": check_mapping(),
    }
    log = append_record(checks)

    if checks["missing_files"]:
        for f in checks["missing_files"]:
            print(f"[FAIL] 缺少文件: {f}")
    if checks["mapping_errors"]:
        for e in checks["mapping_errors"]:
            print(f"[FAIL] {e}")
    if not checks["missing_files"] and not checks["mapping_errors"]:
        print("[OK] 四件套＋证据包完整；五层×元御映射表逐行一致")
    print(f"[OK] 进化记录已追加: {log.relative_to(REPO_ROOT)}")
    return 0 if not checks["missing_files"] and not checks["mapping_errors"] else 1


if __name__ == "__main__":
    sys.exit(main())
