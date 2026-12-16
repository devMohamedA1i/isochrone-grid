"""CLI for geo-isochrone-grid."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import isochrone_bands, travel_times


def build_parser():
    p = argparse.ArgumentParser(
        prog="geo-isochrone-grid", description="Isochrone bands from a speed grid."
    )
    p.add_argument(
        "--grid",
        type=Path,
        default=None,
        help="JSON grid of speed multipliers (demo grid if omitted)",
    )
    p.add_argument("--origin", default="5,5", help="row,col origin cell")
    p.add_argument("--cell-size-m", type=float, default=100)
    p.add_argument("--speed-mps", type=float, default=5.0)
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.grid:
            grid = json.loads(args.grid.read_text(encoding="utf-8"))
        else:
            grid = [[1.0] * 11 for _ in range(11)]
            for r in range(2, 9):
                grid[r][5] = 3.0
        orow_text, _, ocol_text = args.origin.partition(",")
        times = travel_times(
            grid,
            (int(orow_text), int(ocol_text)),
            cell_size_m=args.cell_size_m,
            speed_mps=args.speed_mps,
        )
        result = {"bands": isochrone_bands(times)}
        print(json.dumps(result, indent=2) if args.json else result["bands"])
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
