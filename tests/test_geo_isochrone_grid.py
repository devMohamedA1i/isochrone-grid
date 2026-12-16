import json

from geo_isochrone_grid import isochrone_bands, reachable_within, travel_times
from geo_isochrone_grid.cli import main


def test_uniform_grid_times():
    grid = [[1.0] * 5 for _ in range(5)]
    times = travel_times(grid, (2, 2), cell_size_m=600, speed_mps=10)
    assert times[2][2] == 0.0
    # one cell east at 10 m/s over 600m = 1 minute
    assert abs(times[2][3] - 1.0) < 1e-9
    assert abs(times[0][0] - 2.828) < 0.01
    bands = isochrone_bands(times, band_minutes=(1, 2, 3))
    assert bands[0]["cells"] < bands[-1]["cells"]


def test_blocked_cells_unreachable():
    grid = [[1.0, 0.0, 1.0]] * 3
    times = travel_times(grid, (1, 0))
    assert times[1][2] is None
    assert set(reachable_within(times, 1)) == {(0, 0), (1, 0), (2, 0)}


def test_cli(capsys):
    assert main(["--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["bands"]
