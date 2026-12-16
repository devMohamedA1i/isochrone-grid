"""Travel-time isochrones over weighted grid graphs (Dijkstra)."""

from __future__ import annotations

import heapq


def travel_times(grid, origin, cell_size_m=100, speed_mps=5.0):
    """grid: rows of speed multipliers (<=0 blocked). origin: (row, col).

    Returns minutes-from-origin per cell (None if unreachable).
    """
    rows = len(grid or [])
    cols = len(grid[0]) if rows else 0
    if not rows or not cols:
        return []
    times = [[None] * cols for _ in range(rows)]
    orow, ocol = origin
    if grid[orow][ocol] <= 0:
        return times
    times[orow][ocol] = 0.0
    heap = [(0.0, orow, ocol)]
    while heap:
        dist_min, r, c = heapq.heappop(heap)
        if times[r][c] is not None and dist_min > times[r][c] + 1e-12:
            continue
        for dr, dc, factor in (
            (1, 0, 1),
            (-1, 0, 1),
            (0, 1, 1),
            (0, -1, 1),
            (1, 1, 1.4142),
            (1, -1, 1.4142),
            (-1, 1, 1.4142),
            (-1, -1, 1.4142),
        ):
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            speed_here = float(grid[r][c])
            speed_there = float(grid[nr][nc])
            if speed_here <= 0 or speed_there <= 0:
                continue
            avg_speed = (speed_here + speed_there) / 2 * speed_mps
            minutes = (cell_size_m * factor) / avg_speed / 60
            tentative = dist_min + minutes
            if times[nr][nc] is None or tentative < times[nr][nc]:
                times[nr][nc] = tentative
                heapq.heappush(heap, (tentative, nr, nc))
    return times


def isochrone_bands(times, band_minutes=(5, 10, 15, 30)):
    bands = []
    for upper in band_minutes:
        reachable = sum(1 for row in times or [] for t in row if t is not None and t <= upper)
        bands.append({"within_minutes": upper, "cells": reachable})
    return bands


def reachable_within(times, minutes):
    cells = []
    for r, row in enumerate(times or []):
        for c, t in enumerate(row):
            if t is not None and t <= minutes:
                cells.append((r, c))
    return cells
