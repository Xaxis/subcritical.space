"""Level 5 on Part III's record: counts the experiments chapter states that no part had derived.

How E5's covert-programme cases divide between outside discoveries and the party's own disclosures,
which enter the survival fit as censored; and how many of E11's loop-graph entries are bounded by
accounting rather than by measurement, by the range of an unmeasured share, or not at all. The
Emery-Xu parameters at which E6 tests Proposition 2 are inputs in data/inputs/095-l5-record.toml.
Every id starts with rec-.
"""

from __future__ import annotations


def build(L, here) -> None:
    # E5: every case is either discovered from outside (an event) or disclosed by the party, which
    # censors it at disclosure.
    L.derive(
        "rec-e5-disclosed",
        lambda q: q["e5-cases"] - q["e5-events"],
        "e5-cases - e5-events",
        unit="cases",
        fmt=",.0f",
        label="E5's covert-programme cases disclosed by the party rather than discovered from outside, censored at disclosure in the survival fit",
        defined_in=here(),
    )

    # E11: the one-party loop graph's entries split four ways: a measured percentile, the natural
    # range of an unmeasured share, an accounting identity (hardware to compute, compute capital
    # growing one for one with compute per dollar), and no bound. The accounting entries are what
    # the other three leave.
    L.derive(
        "rec-e11-entries-accounting",
        lambda q: q["e11-entries"] - q["e11-entries-measured"] - q["e11-entries-domain"] - q["e11-entries-unbounded"],
        "e11-entries - e11-entries-measured - e11-entries-domain - e11-entries-unbounded",
        unit="",
        fmt=",.0f",
        label="entries of Part I's one-party loop graph bounded by accounting (hardware to compute: compute capital grows one for one with compute per dollar)",
        defined_in=here(),
    )
