"""Level 6, second fresh review: the line's numbers that review asked for (findings M1, M2, m1).

M2. The illustrative declared T_d is read from one observed detection time, the IAEA's nine months
on the DPRK, as one draw from a constant hazard whose mean it is (model/parts/060_protocol.py). Until
that review the model read the same nine months as the time by which detection is 95% certain, which
shortens T_d by ln(1 / beta). The ids here starting l6-q95- keep that earlier reading as a named
variant (the response time, the line, the notice, the bound on attempts and the coalition share),
so the paper can show the sensitivity once.

M1. Pieces of the line with the untraced pool apportioned rather than charged to every party: how
far the whole projected fleet sits outside the declared line at fixed algorithms.

m1. Proposition 1.11(a)'s bound under lapse: in holdings committed over the regime's life, as a
multiple of the line's holdings, rather than in attempts on the same holdings.

No inputs of its own. Every id starts with l6-.
"""

from __future__ import annotations

import math


def build(L, here) -> None:
    # -----------------------------------------------------------------------------------------
    # M2. The factor between the two readings of the one observed detection time t: as the mean of
    # a constant hazard, T_d(beta) = ln(1 / beta) * t; as the time to 1 - beta, T_d(beta) = t.
    L.derive(
        "l6-reading-factor",
        lambda q: math.log(1 / q["def-prevent-beta"]),
        "ln(1 / def-prevent-beta)",
        fmt=".1f",
        label="factor by which reading the one observed declared detection time as the time to 1 - beta, not as the mean of a constant hazard, shortens T_d",
        defined_in=here(),
    )

    # The earlier reading, kept as a named variant: T_d is the nine months itself.
    L.derive(
        "l6-q95-tr-declared",
        lambda q: (q["org-dprk-months"] + q["prot-licence-months"]) / 12,
        "(org-dprk-months + prot-licence-months) / 12",
        unit="years",
        fmt=".1f",
        label="variant: the illustrative declared T_r with the DPRK detection time read as the time by which detection is 95% certain (the reading before the second fresh review)",
        defined_in=here(),
    )
    L.derive(
        "l6-q95-line-declared",
        lambda q: q["prot-margin"] * q["l6-q95-tr-declared"],
        "prot-margin * l6-q95-tr-declared",
        unit="years",
        fmt=".1f",
        label="variant: the illustrative declared line with the DPRK detection time read as the 95% time",
        defined_in=here(),
    )
    L.derive(
        "l6-q95-line-declared-phi-quarter",
        lambda q: q["l6-q95-line-declared"] * q["prot-phi-quarter"],
        "l6-q95-line-declared * prot-phi-quarter",
        unit="years",
        fmt=".1f",
        label="variant: the breakout time a declared path must show at each licence renewal, counting phi, with the DPRK detection time read as the 95% time",
        defined_in=here(),
    )
    L.derive(
        "l6-q95-notice-months",
        lambda q: (q["prot-margin"] - 1) * q["l6-q95-tr-declared"] * 12,
        "(prot-margin - 1) * l6-q95-tr-declared * 12",
        unit="months",
        fmt=",.0f",
        label="variant: the withdrawal notice the line asks, with the DPRK detection time read as the 95% time",
        defined_in=here(),
    )
    L.derive(
        "l6-q95-attempts-holdings",
        lambda q: q["prot-margin"] * 12 * q["l6-q95-tr-declared"] / q["prot-licence-months"],
        "prot-margin * 12 * l6-q95-tr-declared / prot-licence-months",
        fmt=",.0f",
        label="variant: holdings committed, as a multiple of the line's, at which a party that keeps its progress through halts succeeds with certainty, each halt taking one licence period (Proposition 1.11(a) under lapse), with the DPRK detection time read as the 95% time",
        defined_in=here(),
    )

    def q95_share(q):
        x = math.log(q["phys-algo-growth"]) * q["l6-q95-line-declared"]
        factor = math.expm1(x) / x
        return min(1.0, q["claim-whole-fleet-horizon"] / (q["l6-q95-line-declared"] * factor * q["prot-phi-quarter"]))

    L.derive(
        "l6-q95-coalition-share-inrun-phi",
        q95_share,
        "min(1, claim-whole-fleet-horizon / (l6-q95-line-declared * G-factor(phys-algo-growth, l6-q95-line-declared) * prot-phi-quarter))",
        fmt="%",
        label="variant: the largest coalition share with central in-run drift and phi between licence renewals, with the DPRK detection time read as the 95% time",
        defined_in=here(),
    )

    # -----------------------------------------------------------------------------------------
    # m1. Proposition 1.11(a): with progress kept, success is certain once the holdings committed
    # over the regime's life reach h / T_resp_min. On the line, T_b(H_line) = h / H_line = m T_r, so
    # that is m T_r / T_resp_min times the line's holdings. Under lapse a halted chip stays lapsed,
    # so each attempt comes on fresh holdings; the count is in holdings, not in attempts on the same
    # ones. Illustration: every halt takes one licence period.
    L.derive(
        "l6-attempts-holdings",
        lambda q: q["prot-margin"] * 12 * q["prot-tr-declared"] / q["prot-licence-months"],
        "prot-margin * 12 * prot-tr-declared / prot-licence-months",
        fmt=",.0f",
        label="holdings committed over the regime's life, as a multiple of the line's holdings, at which a party that keeps its progress through halts succeeds with certainty, each halt taking one licence period (Proposition 1.11(a) under lapse)",
        defined_in=here(),
    )

    # -----------------------------------------------------------------------------------------
    # M1. With the pool apportioned, a party's declared-path verdict rests on its share of the fleet
    # against s*. At fixed algorithms the whole projected fleet sits outside the declared line by
    # this factor, so no declared holding is inside it; with in-run drift and phi, s* is
    # prot-coalition-share-inrun-phi.
    L.derive(
        "l6-fleet-headroom-fixed",
        lambda q: q["claim-whole-fleet-horizon"] / q["prot-line-declared"],
        "claim-whole-fleet-horizon / prot-line-declared",
        fmt=".1f",
        label="whole projected fleet's time to the hardwired-pause breakout budget at fixed algorithms over the illustrative declared line: above 1, no declared holding is inside the line at fixed algorithms",
        defined_in=here(),
    )

    # One OOM of C* against the line (introduction, D3, the computational chapter).
    L.derive(
        "l6-oom-over-line",
        lambda q: q["comp-years-per-oom-ho"] / q["prot-line-declared"],
        "comp-years-per-oom-ho / prot-line-declared",
        fmt="%",
        label="time one order of magnitude of C* moves T_b at Ho et al.'s central rate and fixed physical compute, as a share of the illustrative declared line",
        defined_in=here(),
    )
