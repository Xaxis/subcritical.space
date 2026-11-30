"""Level 5, framing: the numbers the reviewer's framing notes asked for (paper sections 1, 2, 9,
17 and 18).

How the detection time and the illustrative declared line scale with the tolerated chance beta;
how a per-attempt beta compounds over repeated attempts, and how much longer detection must be to
hold the total to beta (Proposition 1.9); and how fast one order of magnitude of C* is crossed by a
party whose physical compute grows at the frontier's rate, since comp-years-per-oom-ho holds
physical compute fixed. Inputs are in data/inputs/091-l5-framing.toml. Every id starts with frame-.
"""

from __future__ import annotations

import math


def build(L, here) -> None:
    # -----------------------------------------------------------------------------------------
    # beta. With detection a Poisson process at rate mu, T_d(beta) = ln(1 / beta) / mu, so at a
    # fixed rate T_d scales with ln(1 / beta). The illustrative declared rate mu is the
    # maximum-likelihood rate from the one observed detection time, the DPRK's nine months, read as
    # the mean of a constant hazard (prot-lambda-declared), not as the time to 1 - beta; at a
    # stricter beta' the same channels need ln(1 / beta') / mu, and the line m * (T_d + T_resp)
    # rises with it. The factor below is a ratio of two such times and holds under either reading.

    L.derive(
        "frame-td-factor-strict",
        lambda q: math.log(1 / q["frame-beta-strict"]) / math.log(1 / q["def-prevent-beta"]),
        "ln(1 / frame-beta-strict) / ln(1 / def-prevent-beta)",
        fmt=".1f",
        label="how many times longer detection takes at the stricter tolerance than at this work's beta, at a fixed detection rate",
        defined_in=here(),
    )
    L.derive(
        "frame-line-declared-strict",
        lambda q: q["prot-margin"]
        * (math.log(1 / q["frame-beta-strict"]) / q["prot-lambda-declared"] + q["prot-licence-months"] / 12),
        "prot-margin * (ln(1 / frame-beta-strict) / prot-lambda-declared + prot-licence-months / 12)",
        unit="years",
        fmt=".1f",
        label="the illustrative declared-path line at the stricter tolerance, the declared channels' rate and the response held fixed",
        defined_in=here(),
    )

    # Repeated attempts (Proposition 1.9). Independent attempts each meeting the line at beta
    # succeed at least once with 1 - (1 - beta)^n; holding the total to beta over n attempts asks
    # beta / n of each, which at a constant rate lengthens T_d from ln(1 / beta) / mu to
    # ln(n / beta) / mu.
    L.derive(
        "frame-aggregate-attempts",
        lambda q: 1 - (1 - q["def-prevent-beta"]) ** q["frame-attempts"],
        "1 - (1 - def-prevent-beta) ^ frame-attempts",
        fmt="%",
        label="chance that at least one of the illustrative number of independent attempts succeeds, each meeting the line at this work's beta",
        defined_in=here(),
    )
    L.derive(
        "frame-td-factor-budget",
        lambda q: math.log(q["frame-attempts"] / q["def-prevent-beta"]) / math.log(1 / q["def-prevent-beta"]),
        "ln(frame-attempts / def-prevent-beta) / ln(1 / def-prevent-beta)",
        fmt=".1f",
        label="how many times longer detection must take to hold the total over the illustrative attempts to this work's beta, at a fixed detection rate",
        defined_in=here(),
    )

    # -----------------------------------------------------------------------------------------
    # The per-OOM sensitivity of T_b. comp-years-per-oom-ho is the time algorithmic progress alone
    # takes to cover one order of magnitude, at fixed physical compute. A party whose physical
    # compute also grows, here at the frontier's rate, covers it at the product of the two rates,
    # as prot-eval-interval-months already assumes for effective compute.
    L.derive(
        "frame-years-per-oom-growing",
        lambda q: math.log(10) / math.log(q["comp-ho-annual"] * q["comp-frontier-compute-growth"]),
        "ln(10) / ln(comp-ho-annual * comp-frontier-compute-growth)",
        unit="years",
        fmt=".1f",
        label="years for one order of magnitude of effective compute for a party whose physical compute grows at the frontier's rate, at Ho et al.'s central algorithmic rate",
        defined_in=here(),
    )
