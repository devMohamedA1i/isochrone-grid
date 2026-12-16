# geo-isochrone-grid

Computes reachable travel-time contours (isochrones) over weighted grid street graphs via Dijkstra. A Python package for geospatial geometry, spatial indexing, and routing that runs locally, with a test suite designed to pass completely offline.

## Problem

Travel-time catchments follow roads, not circles. This grid router floods the network from an origin respecting per-cell speeds and blocked cells.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Demo isochrone bands:

```bash
geo-isochrone-grid --json
```

3. Custom grid file:

```bash
geo-isochrone-grid --grid speeds.json --origin 5,5 --cell-size-m 200
```

## Architecture

Cells are nodes with 8-neighborhood edges; edge time uses the average speed multiplier of both cells at the base speed. Blocked (≤0) cells are unreachable. Bands count cells within minute thresholds.

## Usage

```python
from geo_isochrone_grid import travel_times, isochrone_bands

times = travel_times(grid, (5, 5))
print(isochrone_bands(times))
```

CLI flags: `--grid PATH`, `--origin ROW,COL`, `--cell-size-m`, `--speed-mps`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
