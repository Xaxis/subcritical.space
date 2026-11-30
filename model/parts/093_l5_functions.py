"""Level 5, the functions group: numbers the resolution of Paperwright's notes on paper/14 to 16 needs.

No derivations of its own. The inputs in data/inputs/093-l5-functions.toml are the ends of E6's O2
calibration grid, which the organisational section now reports beside its share of cells. They are
design choices of E6, so this part checks them against the cells E6 recorded in
data/results/e06_games.json: if E6's grid changes, the model fails here until the inputs follow.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
E6 = ROOT / "data" / "results" / "e06_games.json"

# Each grid axis: the inputs holding its ends, and the cell field E6 records it under.
AXES = {
    "mu": ("l5-e6-grid-mu-lo", "l5-e6-grid-mu-hi"),
    "eta": ("l5-e6-grid-enmity-lo", "l5-e6-grid-enmity-hi"),
    "m": ("l5-e6-grid-m-lo", "l5-e6-grid-m-hi"),
    "line_share": ("l5-e6-grid-line-lo", "l5-e6-grid-line-hi"),
}


def build(L, here) -> None:
    cells = json.loads(E6.read_text())["details"]["information_regimes"]["cells"]
    if len(cells) != round(L["e6-o2-cells"]):
        raise ValueError(f"{E6.name}: {len(cells)} cells recorded, e6-o2-cells says {L['e6-o2-cells']}")
    for field, (lo, hi) in AXES.items():
        values = [float(c[field]) for c in cells]
        for key, want in ((lo, min(values)), (hi, max(values))):
            if abs(L[key] - want) > 1e-9:
                raise ValueError(f"{key} = {L[key]}, but E6's grid now runs to {want} on {field}")
