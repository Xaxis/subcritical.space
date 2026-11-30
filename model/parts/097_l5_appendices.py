"""The methods appendix (paper/50-methods.md): the design facts it needs that the ledger lacks.

Each experiment's result file records its own design (how many draws, simulated runs or test
problems it used) in `details`, but only its `numbers` enter the ledger. The methods appendix cites
those design facts as ledger links, so this part reads them from the result files, as
model/subcritical.py reads results, and derives each as a number. No inputs: every number is read
from data/results/*.json. Every id starts with meth-.
"""

from __future__ import annotations

import json
from pathlib import Path

RESULTS = Path(__file__).resolve().parent.parent.parent / "data" / "results"


def _details(name: str) -> dict:
    return json.loads((RESULTS / f"{name}.json").read_text())["details"]


def _one(values: set) -> float:
    """The single value every organism shares; stop if they differ, since then one number misstates them."""
    if len(values) != 1:
        raise ValueError(f"expected one value, found {sorted(values)}")
    return float(next(iter(values)))


def build(L, here) -> None:
    def read(id_, name, path, fn, unit, label):
        L.derive(
            id_,
            lambda q: fn(_details(name)),
            f"data/results/{name}.json: details.{path}",
            unit=unit,
            fmt=",.0f",
            label=label,
            defined_in=here(),
        )

    # E1: resampling draws behind the ECI fit's intervals.
    read("meth-e1-draws", "e01_capability_compute", "eci_fit.draws",
         lambda d: d["eci_fit"]["draws"], "draws",
         "E1: bootstrap draws (models resampled) behind the ECI fit's intervals")

    # E2: draws resampling models and each model's horizon.
    read("meth-e2-draws", "e02_time_horizons", "resampling.draws",
         lambda d: d["resampling"]["draws"], "draws",
         "E2: resampling draws behind the doubling time's interval")

    # E3: the held-out test and selection splits per organism, and the two fine-tuning budgets.
    read("meth-e3-test-problems", "e03_hidden_capability", "organisms[*].test_n",
         lambda d: _one({o["test_n"] for o in d["organisms"]}), "problems",
         "E3: held-out test problems each organism and control is scored on")
    read("meth-e3-select-problems", "e03_hidden_capability", "organisms[*].select_n",
         lambda d: _one({o["select_n"] for o in d["organisms"]}), "problems",
         "E3: selection problems on which each budget's configuration is chosen")
    read("meth-e3-sft-small-n", "e03_hidden_capability", "design.config.sft_n[0]",
         lambda d: min(d["design"]["config"]["sft_n"]), "demonstrations",
         "E3: correct demonstrations in the small fine-tuning budget")
    read("meth-e3-sft-large-n", "e03_hidden_capability", "design.config.sft_n[-1]",
         lambda d: max(d["design"]["config"]["sft_n"]), "demonstrations",
         "E3: correct demonstrations in the large fine-tuning budget")

    # E4: the simulation's size per cell and its round grid.
    read("meth-e4-sims", "e04_loop_gain", "simulation_design.sims_per_cell",
         lambda d: d["simulation_design"]["sims_per_cell"], "simulated experiments",
         "E4: simulated staged experiments per cell of the grid")
    read("meth-e4-boot", "e04_loop_gain", "simulation_design.bootstrap_draws",
         lambda d: d["simulation_design"]["bootstrap_draws"], "draws",
         "E4: residual bootstrap draws per simulated experiment, for r's interval")
    read("meth-e4-rounds-min", "e04_loop_gain", "simulation_design.rounds_per_budget[0]",
         lambda d: min(d["simulation_design"]["rounds_per_budget"]), "rounds",
         "E4: fewest rounds per budget simulated")
    read("meth-e4-rounds-max", "e04_loop_gain", "simulation_design.rounds_per_budget[-1]",
         lambda d: max(d["simulation_design"]["rounds_per_budget"]), "rounds",
         "E4: most rounds per budget simulated")

    # E5: Monte Carlo draws for C3 and the case bootstrap for the hazard.
    read("meth-e5-mc-draws", "e05_detection", "monte_carlo.draws",
         lambda d: d["monte_carlo"]["draws"], "draws",
         "E5: Monte Carlo draws for the per-path miss chances")
    read("meth-e5-boot", "e05_detection", "discovery_fit.bootstrap.draws",
         lambda d: d["discovery_fit"]["bootstrap"]["draws"], "draws",
         "E5: case bootstrap draws for the discovery hazard")

    # E6: random instances checking the repeated game's conditions.
    read("meth-e6-instances", "e06_games", "c7_payoffs.repeated.checked_instances",
         lambda d: d["c7_payoffs"]["repeated"]["checked_instances"], "instances",
         "E6: random payoff instances checking the repeated coalition game's conditions")

    # E8: Monte Carlo draws over the uncertain inputs.
    read("meth-e8-draws", "e08_footprint_floor", "constants.draws",
         lambda d: d["constants"]["draws"], "draws",
         "E8: Monte Carlo draws over utilisation, power, trends, the satellite limit and the pool")

    # E9: steady-state draws and time-series refits.
    read("meth-e9-draws", "e09_returns", "draws.steady_state",
         lambda d: d["draws"]["steady_state"], "draws",
         "E9: draws for the steady-state domains' intervals")
    read("meth-e9-refits", "e09_returns", "draws.bootstrap_refits",
         lambda d: d["draws"]["bootstrap_refits"], "refits",
         "E9: bootstrap refits over steps for the time-series domains")

    # E11: draws resampling Epoch's scored models for the cross-party bound.
    read("meth-e11-draws", "e11_coupled_loops", "eci.draws",
         lambda d: d["eci"]["draws"], "draws",
         "E11: draws resampling models for the cross-party growth ratio")

    # E18: Monte Carlo draws inside each box (an illustration only).
    read("meth-e18-draws", "e18_cap_leak", "monte_carlo.draws",
         lambda d: d["monte_carlo"]["draws"], "draws",
         "E18: Monte Carlo draws per law inside each input box (an illustration only)")

    # E21: resampling draws for t*'s intervals.
    read("meth-e21-draws", "e21_team_battery", "cybench.trend_all.draws_kept[1]",
         lambda d: d["cybench"]["trend_all"]["draws_kept"][1], "draws",
         "E21: resampling draws for t* and its trend")

    # E23: the stage bootstrap and the power simulation.
    read("meth-e23-sims", "e23_durability", "power_curve.sims",
         lambda d: d["power_curve"]["sims"], "simulations",
         "E23: simulations per stage count in the power calculation")

    # E24: the case bootstrap for medians.
    read("meth-e24-boot", "e24_response_latency", "bootstrap.draws",
         lambda d: d["bootstrap"]["draws"], "draws",
         "E24: case bootstrap draws for the medians")

    # E26: the case bootstrap of the Cox fit (the same at every growth exponent).
    read("meth-e26-boot", "e26_footprint_hazard", "cox_by_growth[*].boot_draws",
         lambda d: _one({v["boot_draws"] for v in d["cox_by_growth"].values()}), "draws",
         "E26: case bootstrap draws of the Cox fit at each growth exponent")

    # E27: the Monte Carlo over each case's share.
    read("meth-e27-draws", "e27_pool_closure", "draws",
         lambda d: d["draws"], "draws",
         "E27: draws of each case's share (log-uniform across its sourced range), cases resampled")
