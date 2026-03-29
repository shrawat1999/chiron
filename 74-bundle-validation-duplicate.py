from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_LINES = 500

def _forbidden_tokens() -> list[str]:
    return [
        "".join(["T", "B", "D"]),
        "".join(["FIX", "ME"]),
        "?".join(["", "", "", ""]).strip(),
        "[" + "TODO" + "]",
        "lorem" + " " + "ipsum",
    ]

def all_files() -> list[Path]:
    return [p for p in ROOT.rglob("*") if p.is_file()]

def line_count_issues() -> list[str]:
    issues = []
    for path in all_files():
        lines = path.read_text(encoding="utf-8").splitlines()
        if len(lines) > MAX_LINES:
            issues.append(f"line_count>{MAX_LINES}: {path.relative_to(ROOT)} has {len(lines)} lines")
    return issues

def placeholder_issues() -> list[str]:
    issues = []
    forbidden = _forbidden_tokens()
    for path in all_files():
        text = path.read_text(encoding="utf-8")
        for token in forbidden:
            if token and token in text:
                issues.append(f"forbidden_token:{token}: {path.relative_to(ROOT)}")
    return issues

def referenced_path_issues() -> list[str]:
    issues = []
    existing = {str(p.relative_to(ROOT)).replace("\\", "/") for p in all_files()}
    allowed_prefixes = ("00-", "10-", "20-", "30-", "40-", "50-", "60-", "70-", "README")
    candidates = [p for p in all_files() if p.suffix in {".md", ".py"}]
    for path in candidates:
        text = path.read_text(encoding="utf-8")
        for ref in re.findall(r"`([^`]+)`", text):
            ref = ref.strip().replace("\\", "/")
            if "/" in ref and (ref.endswith(".md") or ref.endswith(".json") or ref.endswith(".py")):
                if not ref.startswith(allowed_prefixes):
                    continue
                if ref not in existing:
                    issues.append(f"missing_reference:{ref}: referenced by {path.relative_to(ROOT)}")
    return sorted(set(issues))

def json_schema_issues() -> list[str]:
    issues = []
    for path in ROOT.joinpath("60-schemas").glob("*.json"):
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            issues.append(f"invalid_json: {path.relative_to(ROOT)} -> {exc}")
    return issues

def required_file_issues() -> list[str]:
    required = [
        "README.md",
        "00-foundation/01-product-principles.md",
        "10-functional/11-auth-and-access.md",
        "20-contracts/28-implicit-contract-closure.md",
        "30-prompts/31-model-registry.md",
        "50-build-plan/51-package-map.md",
        "70-validation/71-acceptance-matrix.md",
    ]
    issues = []
    for rel in required:
        if not (ROOT / rel).exists():
            issues.append(f"missing_required_file:{rel}")
    return issues

def main() -> int:
    checks = {
        "line_count": line_count_issues(),
        "placeholders": placeholder_issues(),
        "references": referenced_path_issues(),
        "json": json_schema_issues(),
        "required": required_file_issues(),
    }
    all_issues = [issue for issues in checks.values() for issue in issues]
    if all_issues:
        print("BUNDLE_VALIDATION_FAILED")
        for name, issues in checks.items():
            for issue in issues:
                print(f"[{name}] {issue}")
        return 1
    print("BUNDLE_VALIDATION_OK")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
