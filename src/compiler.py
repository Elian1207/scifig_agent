from __future__ import annotations

import argparse
import json
from pathlib import Path

from validator import validate_spec, FigureSpecError
from jsx_renderer import render_jsx


def compile_figspec(input_path: Path, output_path: Path) -> None:
    spec = json.loads(input_path.read_text(encoding="utf-8"))
    warnings = validate_spec(spec)
    jsx = render_jsx(spec)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(jsx, encoding="ascii")

    print(f"[OK] Compiled FigureSpec: {spec['figure_id']}")
    print(f"[OK] Output JSX: {output_path}")
    for w in warnings:
        print(f"[WARNING] {w}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Compile generic SciFig FigureSpec JSON to Adobe Illustrator JSX.")
    parser.add_argument("input", type=Path, help="Path to FigureSpec JSON.")
    parser.add_argument("-o", "--output", type=Path, default=Path("output/figure.generated.jsx"), help="Output JSX path.")
    args = parser.parse_args()

    try:
        compile_figspec(args.input, args.output)
    except FigureSpecError as e:
        print(f"[FigureSpec ERROR] {e}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
