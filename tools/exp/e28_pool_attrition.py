#!/usr/bin/env python3
"""E28: how fast does a fleet of accelerators wear out? The one public per-GPU lifetime record,
read for the attrition of the untraced chip pool.

The protocol's first footing is that the untraced pool shrinks below the floor of a breakout run.
E27 tested surrender and registration on durable goods. A pool of chips that cannot be replenished
also shrinks by attrition, while algorithmic drift lowers the chips a breakout needs. Which wins
turns on how fast accelerators leave service. Fleet reports give rates of faults and replacements
over months (their counts are inputs in data/inputs/103-l6-attrition.toml); a wear-out tail needs
lifetimes followed for years. The one public record of that kind found is Titan's: every GPU in Oak
Ridge's Titan supercomputer, by serial number, from installation until the machine was turned off
on 1 August 2019, released with Ostrouchov et al.'s SC20 survival analysis
(github.com/olcf/TitanGPULife). Starting in 2016 its GPUs failed from silver sulfide corrosion of a
resistor on the boards (ORNL's summary), so its tail is a defect's wear-out, the one wear-out on
record, not a general life of accelerators.

Data. The authors' one-record-per-GPU table, data/gc_summary_loc.csv, and their analysis code,
code/TitanGPUmodel.Rmd, both at a pinned commit and checked by sha256. The code defines the
variables used here, and this script checks those definitions are in it: a GPU is "dead" when it
was removed from service after a double-bit memory error or after falling off the bus, "out" when
it was removed at all, and in the "new" batch when first installed after 1 January 2016, the
replacements; the "old" batch is the original installation. Its lifetime is its total time in
service, in days.

Method. Two readings of what a removal means, since the record removed many original GPUs with no
failure recorded: (a) failure only, the authors' "dead", with every other removal censored; (b)
every removal as a loss, an upper reading for a holder who keeps running chips until they stop. For
each batch and reading, the hazard by age is events over GPU-years at risk in each year of age
(exposure counted exactly from each lifetime), the hazard from age two on (where the original
batch's wear-out starts), and the Kaplan-Meier surviving share at the end of the record. Hazards are
per Julian year. Intervals on a hazard are exact Poisson (Garwood) intervals on its event count,
since each band's events are counted over a fixed exposure. Nothing is random; the seed is recorded
by convention.

What it cannot show. The record is one fleet of one GPU model, in continuous use, under a vendor's
replacement programme, ending at the oldest GPU's age when the machine was turned off. It says
nothing of chips held in storage, of hazards past that age, of repair or cannibalisation by a
holder without vendor support, or of today's accelerators. The comparison with the floor and the
drift is in model/parts/103_l6_attrition.py.

  python3 tools/exp/e28_pool_attrition.py      (CPU, seconds; standard library only)
"""

from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import Results, fetch  # noqa: E402

SEED = 20261130
COMMIT = "f3303559ff63d341eb913ac530267b412d30ed7e"
BASE = f"https://raw.githubusercontent.com/olcf/TitanGPULife/{COMMIT}"
TABLE_URL = f"{BASE}/data/gc_summary_loc.csv"
TABLE_SHA = "07ece0f04e2bf20eb7c9e7eba05f6cd772ea89da08af5761be403635d3490ada"
CODE_URL = f"{BASE}/code/TitanGPUmodel.Rmd"
CODE_SHA = "fb8706a5f7b9cdb63220b7274c2aa4e41f5fff0f3aef23c85b58c09142e5f900"
# The authors' definitions this script relies on, as their code writes them.
DEFINITIONS = {
    "dead": "dead = out & dbe + otb > 0",
    "out": "out = any(out, na.rm = TRUE), # removed",
    "batch": 'lubridate::mdy_hms("01/01/2016 00:00:00", tz = time_zone), "new", "old")',
    "days": "days = time/(60*60*24)",
}
YEAR_DAYS = 365.25  # a Julian year, the model's unit
WEAR_FROM = 2.0  # years of age from which the original batch's hazard is read as wear-out
CONF = 0.95


def poisson_cdf(k: int, mu: float) -> float:
    """P(X <= k) for X ~ Poisson(mu). Each term is computed in logs; terms more than twenty standard
    deviations below min(k, mu) are left out, which changes the sum by far less than a float's
    precision."""
    if k < 0:
        return 0.0
    if mu <= 0:
        return 1.0
    start = max(0, int(min(k, mu) - 20 * math.sqrt(mu) - 20))
    log_mu = math.log(mu)
    total = sum(math.exp(i * log_mu - mu - math.lgamma(i + 1)) for i in range(start, k + 1))
    return min(total, 1.0)


def solve(f, lo: float, hi: float) -> float:
    """The root of a function that falls through zero as mu rises from lo to hi, by bisection."""
    for _ in range(80):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def garwood(k: int, conf: float = CONF) -> tuple[float, float]:
    """Exact two-sided interval on a Poisson mean from k events (Garwood 1936): the lower end has
    P(X >= k) = (1 - conf) / 2, the upper end P(X <= k) = (1 - conf) / 2."""
    a = (1 - conf) / 2
    top = k + 20 * math.sqrt(k + 1) + 20
    lo = 0.0 if k == 0 else solve(lambda m: a - (1 - poisson_cdf(k - 1, m)), 0.0, top)
    hi = solve(lambda m: poisson_cdf(k, m) - a, 0.0, top)
    return lo, hi


def exposure(lives: list[tuple[float, bool]], a: float, b: float) -> tuple[int, float]:
    """Events with a lifetime in [a, b) and GPU-years lived between ages a and b."""
    events = sum(1 for t, e in lives if e and a <= t < b)
    years = sum(min(t, b) - a for t, _ in lives if t > a)
    return events, years


def km_end(lives: list[tuple[float, bool]]) -> float:
    """Kaplan-Meier surviving share after the last lifetime, ties at a time taken together."""
    by_time: dict[float, list[int]] = {}
    for t, e in lives:
        d = by_time.setdefault(t, [0, 0])
        d[0] += int(e)
        d[1] += 1
    at_risk, surv = len(lives), 1.0
    for t in sorted(by_time):
        d, n = by_time[t]
        if d:
            surv *= 1 - d / at_risk
        at_risk -= n
    return surv


def band_table(lives: list[tuple[float, bool]], top: float) -> list[dict]:
    rows, a = [], 0.0
    while a < top:
        b = min(a + 1.0, top + 1e-9)
        ev, yrs = exposure(lives, a, b)
        lo, hi = garwood(ev)
        rows.append({
            "age_from": a, "age_to": round(min(a + 1.0, top), 3), "events": ev, "gpu_years": round(yrs, 1),
            "hazard": round(ev / yrs, 5) if yrs else None,
            "hazard_lo": round(lo / yrs, 5) if yrs else None, "hazard_hi": round(hi / yrs, 5) if yrs else None,
        })
        a += 1.0
    return rows


def main() -> None:
    res = Results("E28", "e28_pool_attrition", seed=SEED)
    res.detail("ledger_inputs", {})  # E28 reads no ledger number; the comparison is in the model.
    code = fetch(CODE_URL, f"titan/TitanGPUmodel-{COMMIT[:7]}.Rmd", res, sha=CODE_SHA,
                 what="Ostrouchov et al., Titan GPU analysis code (defines dead, out, batch and days)")
    text = code.read_text()
    missing = [k for k, s in DEFINITIONS.items() if s not in text]
    if missing:
        raise SystemExit(f"the authors' code no longer defines {missing} as this script reads them")
    table = fetch(TABLE_URL, f"titan/gc_summary_loc-{COMMIT[:7]}.csv", res, sha=TABLE_SHA,
                  what="Ostrouchov et al., Titan GPU lifetimes, one record per GPU (gc_summary_loc.csv)")
    with table.open(newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        if r["batch"] not in ("old", "new") or r["dead"] not in ("TRUE", "FALSE") or r["out"] not in ("TRUE", "FALSE"):
            raise SystemExit(f"unexpected values in record {r['SN']}; the table changed shape")

    def lives(batch: str, rule: str) -> list[tuple[float, bool]]:
        return [(float(r["days"]) / YEAR_DAYS, r[rule] == "TRUE") for r in rows if r["batch"] == batch]

    orig_fail, orig_rem = lives("old", "dead"), lives("old", "out")
    repl_fail, repl_rem = lives("new", "dead"), lives("new", "out")
    top_orig = max(t for t, _ in orig_fail)
    top_repl = max(t for t, _ in repl_fail)
    dead_not_out = sum(1 for r in rows if r["dead"] == "TRUE" and r["out"] == "FALSE")
    if dead_not_out:
        raise SystemExit("a GPU marked dead was never removed; the definitions changed")

    def rate(lv, a, b):
        ev, yrs = exposure(lv, a, b)
        lo, hi = garwood(ev)
        return ev, yrs, ev / yrs, lo / yrs, hi / yrs

    early = rate(orig_fail, 0.0, WEAR_FROM)
    wear = rate(orig_fail, WEAR_FROM, top_orig + 1)
    wear_rem = rate(orig_rem, WEAR_FROM, top_orig + 1)
    last_from = math.floor(top_orig)
    last = rate(orig_fail, last_from, top_orig + 1)
    last_rem = rate(orig_rem, last_from, top_orig + 1)
    repl = rate(repl_fail, 0.0, top_repl + 1)
    repl_r = rate(repl_rem, 0.0, top_repl + 1)

    n = res.number
    n("e28-gpus-orig", len(orig_fail), unit="GPUs", fmt=",.0f",
      label="GPUs of Titan's original installation in the lifetime record (first installed before 2016)")
    n("e28-gpus-repl", len(repl_fail), unit="GPUs", fmt=",.0f",
      label="GPUs installed in Titan from 2016 on, mostly replacements, in the same record")
    n("e28-orig-failed", sum(e for _, e in orig_fail), unit="GPUs", fmt=",.0f",
      label="original GPUs removed after a double-bit memory error or falling off the bus (the authors' failures)")
    n("e28-orig-removed", sum(e for _, e in orig_rem), unit="GPUs", fmt=",.0f",
      label="original GPUs removed from service for any reason before the machine was turned off")
    n("e28-record-years", top_orig, unit="years", fmt=".1f",
      label="the longest lifetime in the record: the oldest original GPU's age when Titan was turned off, the age past which no hazard is measured")
    n("e28-orig-hazard-early", early[2], unit="/yr", fmt=".2%",
      label="the original GPUs' failure rate in their first two years of age, failures only")
    n("e28-orig-hazard-wear", wear[2], unit="/yr", fmt=".1%",
      label="the original GPUs' failure rate from two years of age to the end of the record, failures only (the wear-out from a corroding resistor)")
    n("e28-orig-hazard-wear-lo", wear[3], unit="/yr", fmt=".1%", label="the same, lower end of its exact 95% interval")
    n("e28-orig-hazard-wear-hi", wear[4], unit="/yr", fmt=".1%", label="the same, upper end of its exact 95% interval")
    n("e28-orig-hazard-wear-removed", wear_rem[2], unit="/yr", fmt=".1%",
      label="the same rate counting every removal of an original GPU as a loss, an upper reading")
    n("e28-orig-hazard-wear-removed-hi", wear_rem[4], unit="/yr", fmt=".1%",
      label="the same, upper end of its exact 95% interval: the highest attrition rate this record supports")
    n("e28-orig-hazard-last", last[2], unit="/yr", fmt=".1%",
      label="the original GPUs' failure rate in the record's last year of age, failures only: no rise past it is measured")
    n("e28-orig-hazard-last-removed", last_rem[2], unit="/yr", fmt=".1%",
      label="the same, counting every removal as a loss")
    n("e28-orig-surv-end", km_end(orig_fail), fmt="%",
      label="share of the original GPUs still running at the end of the record, Kaplan-Meier, failures only")
    n("e28-orig-surv-end-removed", km_end(orig_rem), fmt="%",
      label="the same, counting every removal as a loss")
    n("e28-repl-hazard", repl[2], unit="/yr", fmt=".2%",
      label="the failure rate of GPUs installed from 2016 on, over their whole time in the record, failures only")
    n("e28-repl-hazard-removed", repl_r[2], unit="/yr", fmt=".1%",
      label="the same, counting every removal as a loss")
    n("e28-repl-record-years", top_repl, unit="years", fmt=".1f",
      label="the longest time in service of a GPU installed from 2016 on")

    res.detail("readings", {
        "failure_only": "a GPU removed after a double-bit memory error (DBE) or falling off the bus (OTB), the authors' 'dead'; every other removal censored",
        "every_removal": "every removal from service counted as a loss, an upper reading: the record removed many original GPUs with no failure recorded, and a holder without a vendor's programme would keep running them",
    })
    res.detail("hazard_by_age_year", {
        "original_failure_only": band_table(orig_fail, top_orig),
        "original_every_removal": band_table(orig_rem, top_orig),
        "replacement_failure_only": band_table(repl_fail, top_repl),
        "replacement_every_removal": band_table(repl_rem, top_repl),
    })
    res.detail("rates", {name: {"events": v[0], "gpu_years": round(v[1], 1), "hazard": round(v[2], 6),
                                "lo": round(v[3], 6), "hi": round(v[4], 6)}
                         for name, v in {"original_early_failure_only": early, "original_wear_failure_only": wear,
                                         "original_wear_every_removal": wear_rem, "original_last_year_failure_only": last,
                                         "original_last_year_every_removal": last_rem,
                                         "replacement_failure_only": repl, "replacement_every_removal": repl_r}.items()})
    res.detail("counts", {
        "original_removed_without_failure": sum(e for _, e in orig_rem) - sum(e for _, e in orig_fail),
        "original_in_service_at_end": sum(1 for r in rows if r["batch"] == "old" and r["out"] == "FALSE"),
        "replacement_in_service_at_end": sum(1 for r in rows if r["batch"] == "new" and r["out"] == "FALSE"),
    })
    res.detail("conventions", {
        "year": "Julian, 365.25 days; the authors' own analysis divides by 365",
        "wear_from_years": WEAR_FROM,
        "interval": "exact two-sided Poisson (Garwood) interval on each band's event count, over its fixed exposure",
        "seed": "nothing is random; the seed is recorded by convention",
    })
    res.detail("cannot_show", [
        "One fleet of one GPU model, in continuous use, under a vendor's replacement programme; today's accelerators and their packaging differ.",
        "Its wear-out came from a defect (silver sulfide corrosion of a resistor, in ORNL's summary), so it is one defect's tail, not a general life.",
        "No hazard past the oldest GPU's age at shutdown is measured: whether it keeps rising is unknown.",
        "Chips held in storage, repaired or cannibalised by a holder without vendor support are not in the record.",
        "The removals without a recorded failure are not explained in the table; the two readings bracket them.",
    ])
    res.write()


if __name__ == "__main__":
    main()
