from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path


ROLES = {
    "lean": ["Main delivery", "Independent verification", "Business acceptance (on demand)"],
    "standard": ["Controller", "Business and product", "Technical delivery", "Verification and acceptance"],
    "strict": ["Controller", "Business", "Product", "Technical", "Development", "Testing", "Business acceptance", "Specialists (as required)"],
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Initialize lightweight AI delivery project state")
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--project-name", required=True)
    parser.add_argument("--mode", choices=tuple(ROLES), default="lean")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path(args.project_root).expanduser().resolve()
    if not root.is_dir():
        raise SystemExit(f"project root does not exist: {root}")

    destination = root / ".ai-team"
    if destination.exists():
        raise SystemExit(f"refusing to overwrite existing team state: {destination}")

    templates = Path(__file__).resolve().parent.parent / "assets" / "templates"
    destination.mkdir()
    replacements = {
        "{{PROJECT_NAME}}": args.project_name,
        "{{MODE}}": args.mode,
        "{{DATE}}": date.today().isoformat(),
        "{{ROLES}}": "\n".join(f"- {role}" for role in ROLES[args.mode]),
    }

    for source in sorted(templates.glob("*.md.tpl")):
        content = source.read_text(encoding="utf-8")
        for key, value in replacements.items():
            content = content.replace(key, value)
        (destination / source.name.removesuffix(".tpl")).write_text(content, encoding="utf-8")

    print(f"initialized {args.mode} AI delivery state at {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
