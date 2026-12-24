"""CLI: python -m gate check claim.json [--out receipt.md] [--json receipt.json]
       python -m gate demo schur|a263107|crypto-notes [--out dir]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .core import Claim, run_gate
from .render import render_markdown

ROOT = Path(__file__).resolve().parent.parent
DEMOS = {
    "schur": "demos/schur.json",
    "a263107": "demos/a263107.json",
    "crypto-notes": "demos/crypto-notes.json",
}
EXPECTED = {
    "schur": ("prior_art", "NO_PRIOR_CLAIM_FOUND_PRIORITY_UNCERTAIN"),
    "a263107": ("prior_art", "PRIOR_CLAIM_FOUND"),
    "crypto-notes": ("headline", "HEADLINE_OVERSTATED_VS_SOURCE"),
}


def load_claim(path) -> Claim:
    return Claim.from_dict(json.loads(Path(path).read_text()))


def emit(report, out_md=None, out_json=None):
    md = render_markdown(report)
    if out_md:
        Path(out_md).write_text(md)
    if out_json:
        Path(out_json).write_text(json.dumps(report, indent=2))
    print(md)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="gate", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check", help="gate one claim JSON file")
    p.add_argument("claim")
    p.add_argument("--out")
    p.add_argument("--json", dest="json_out")
    p.add_argument("--strict", action="store_true",
                   help="treat optional sources (e.g. GitHub code search) as required")
    p.add_argument("--no-checker", action="store_true",
                   help="do not run the checker command from the claim file")
    d = sub.add_parser("demo", help="run a built-in demo case against live sources")
    d.add_argument("name", choices=sorted(DEMOS))
    d.add_argument("--out-dir", default="demo-output")
    args = ap.parse_args(argv)

    if args.cmd == "check":
        claim = load_claim(args.claim)
        report = run_gate(claim, strict=args.strict,
                          run_checker_cmd=not args.no_checker)
        emit(report, args.out, args.json_out)
        return 0

    claim = load_claim(ROOT / DEMOS[args.name])
    report = run_gate(claim)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    emit(report, out_dir / f"{args.name}.md", out_dir / f"{args.name}.json")
    axis, expected = EXPECTED[args.name]
    got = report["axes"][axis]["axis"]
    ok = got == expected
    print(f"\nDEMO {args.name}: {axis} = {got} "
          f"(expected {expected}) -> {'PASS' if ok else 'FAIL'}",
          file=sys.stderr)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
