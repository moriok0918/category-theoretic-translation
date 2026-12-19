#!/usr/bin/env python3
"""辞書と skill の整合性チェック。"""

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / ".agents/skills/category-theoretic-translation/SKILL.md"
TERMS = ROOT / "references/terms.md"
README = ROOT / "README.md"

EXACTNESS = {"正確", "近似", "対応語なし"}
REQUIRED_TERMS = ["対象", "射", "デカルト閉圏", "C-モノイド", "モナド", "コモナド"]


def main() -> int:
    errors = []

    for path in (SKILL, TERMS, README):
        if not path.is_file():
            errors.append(f"missing file: {path.relative_to(ROOT)}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        return 1

    skill = SKILL.read_text(encoding="utf-8")
    if not skill.startswith("---\nname: category-theoretic-translation\n"):
        errors.append("SKILL.md frontmatter name mismatch")
    if "description:" not in skill.split("---", 2)[1]:
        errors.append("SKILL.md frontmatter description missing")

    rows = []
    for line in TERMS.read_text(encoding="utf-8").splitlines():
        if line.startswith("| ") and "圏論語" not in line and "---" not in line:
            cells = [c.strip() for c in line.strip("|").split("|")]
            rows.append(cells)

    if not rows:
        errors.append("terms.md has no dictionary rows")

    seen = set()
    for cells in rows:
        if len(cells) != 6:
            errors.append(f"row must have 6 cells: {cells}")
            continue
        term, _metaphor, _type_theory, _logic, exactness, _boundary = cells
        if exactness not in EXACTNESS:
            errors.append(f"{term}: exactness must be one of {sorted(EXACTNESS)}, got {exactness!r}")
        if term in seen:
            errors.append(f"duplicate term: {term}")
        seen.add(term)

    for required in REQUIRED_TERMS:
        if not any(required in term for term in seen):
            errors.append(f"required term missing: {required}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        return 1

    print(f"OK: {len(rows)} terms, skill and README present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
