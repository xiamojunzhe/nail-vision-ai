#!/usr/bin/env python3
"""Create a reproducible Nail Vision AI Markdown brief from JSON."""
import argparse
import json
from pathlib import Path


REQUIRED = ("nail_shape", "length", "base_color", "finish", "art_by_nail")


def render(data: dict) -> str:
    missing = [key for key in REQUIRED if key not in data]
    if missing:
        raise ValueError("Missing required fields: " + ", ".join(missing))
    art = data["art_by_nail"]
    if not isinstance(art, dict) or not art:
        raise ValueError("art_by_nail must be a non-empty object")
    lines = ["# Nail Vision AI prompt record", "", "## Design brief", ""]
    for key in ("design_name", "source", "nail_shape", "length", "base_color", "finish", "scene", "hand_model", "locked_elements", "allowed_changes", "avoid"):
        if key in data:
            value = data[key]
            if isinstance(value, list):
                value = "; ".join(map(str, value))
            lines.append(f"- **{key.replace('_', ' ')}:** {value}")
    lines += ["", "## Per-nail art", ""]
    lines.extend(f"- **{nail}:** {detail}" for nail, detail in art.items())
    lines += ["", "## Generation prompt", "", "Use case: identity-preserve", "Asset type: vertical Xiaohongshu nail-art showcase"]
    lines.append("Primary request: Present the exact manicure described above on an adult feminine hand.")
    lines.append("Locked nail design: Preserve the listed shape, length, colors, finish, and per-nail art placement. Do not redesign, simplify, recolor, or move nail art.")
    lines.append(f"Scene/backdrop: {data.get('scene', 'soft editorial beauty studio')}")
    lines.append(f"Hand model: {data.get('hand_model', 'fair, slender adult feminine hand')}")
    lines.append("Composition/framing: close-up three-quarter hand pose, nails facing camera, vertical 3:4, sharp nail focus.")
    lines.append("Constraints: no face, jewelry, extra fingers, extra nails, text, logos, or watermarks.")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path, help="Path to a nail-design JSON file")
    parser.add_argument("--output", type=Path, required=True, help="Destination Markdown file")
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render(data), encoding="utf-8")


if __name__ == "__main__":
    main()
