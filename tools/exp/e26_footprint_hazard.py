#!/usr/bin/env python3
"""E26: does a covert programme's discovery hazard rise with its footprint?

Assumption (A1.1) of the formal file takes each path's detection hazard as given, independent of how
fast or how intensely a party breaks out, while a breakout's footprint grows with its speed (the
fresh referee's finding M9). This measures the one record there is: E5's covert programmes and
their discovery times, each given a footprint from sources opened for it, with the discovery
hazard regressed on that footprint. It serves C3 (detection per path), C1 (the covert-path
verdicts) and C12 (the tie at the top of the ranking).

Footprint. One measure is fitted: the number of distinct sites (facilities, laboratories, test
ranges) the source names or counts as used by the programme by the date it was found or
disclosed, from tools/exp/data/e26_footprint.csv. Where a source gives a range ("20 to 30"), the
main coding takes its geometric midpoint; where it allows another reading (alleged sites, one
complex counted as one), that reading is the alternative, and the low and high codings take the
smallest and largest. A second measure, peak staff, was compiled where a source states it; it is
stated for too few programmes to fit, and the script reports how many.

Method. Times and outcomes are E5's coding, read through E5's own functions, so a self-disclosed
programme is censored at its disclosure; the script checks that it reproduces E5's events and
exposure from the ledger. The covariate is log10 of the site count, adjusted for growth (below),
so each slope is per order of magnitude. The fit is a Cox regression (Breslow ties) with a profile-likelihood interval at the
claims' confidence, a likelihood-ratio test of no slope and a case bootstrap; a constant hazard
(E5's form) and a Weibull regression check the form at g = 0. A sensitivity analysis reruns the
Cox fit over codings and subsets and leaves out each case, at each g. The slope counts as
identified only if every g's interval excludes no change on the same side.

Growth. The footprint is the size a programme had reached when it was found, and programmes
grow. If a programme's sites grow as c t^g from its start, the hazard at its current footprint
is proportional to (c t^g)^b, and the t^(g b) part folds into the baseline hazard, so a
proportional-hazards fit on log c = log S - g log T (S sites at time T) is the right
specification. The record does not give g. So the fits are run on a grid of g from 0 (every site
in place from the start) to 1 (sites added at a steady rate), and the slope is reported at each:
at g = 0 a programme found late has had longer to grow, which pulls the slope down; at g = 1 a
programme built early is charged with a growth rate it did not have, which pushes it up. Growth
faster than linear would lie beyond the grid. Programmes never found are missing, as in E5.

Transfer. The implied change in an AI run's detection time takes the ratio of a fast run's
facility power to a slow one's for the same compute (E8: 1e26 FLOP over today's longest sensible
run against a pause's), and applies to it the ends of the hazard ratio's intervals over the growth
grid; no point is chosen, since the slope's sign turns on g. That is a transfer by
assumption: the fitted footprint is a count of weapons sites, found mostly by intelligence,
defectors and inspectors; an AI run's footprint is power and chips, often at one site. No case in
the record measures how discovery scales with power.

All randomness comes from one numpy generator seeded with SEED. No data are fetched: the inputs
are the hand-compiled case tables and ledger values read from data/numbers.json.

  heavy .venv/bin/python tools/exp/e26_footprint_hazard.py
  (CPU, under a minute; see tools/exp/README.md)
"""

from __future__ import annotations

import csv
import json
import math
import re
import sys
from pathlib import Path

import numpy as np
from scipy import optimize, stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e05_detection import coded, load_cases  # noqa: E402
from lib import ROOT, Results  # noqa: E402

SEED = 20261128
FOOTPRINT = Path(__file__).resolve().parent / "data" / "e26_footprint.csv"
BOOT = 5_000
GROWTH = (0.0, 0.5, 1.0)  # site growth exponents g: sites grow as c t^g
BOUND = 20.0  # |log hazard ratio per decade| searched; a fit at the bound means the likelihood is monotone
LEDGER_IDS = [
    "claim-confidence", "e5-cases", "e5-events", "e5-exposure-years", "e5-hazard",
    "e8-power-1e26-now-p50", "e8-power-1e26-pause-p50",
]


def parse_count(text: str) -> tuple[float, float, float] | None:
    """(main, low, high) from "N" or "A to B"; the main value of a range is its geometric midpoint."""
    t = text.strip()
    if not t:
        return None
    if m := re.fullmatch(r"(\d+) to (\d+)", t):
        a, b = float(m.group(1)), float(m.group(2))
        return math.sqrt(a * b), a, b
    if re.fullmatch(r"\d+", t):
        v = float(t)
        return v, v, v
    raise ValueError(f"no count rule for {text!r}")


def load_footprint() -> dict[str, dict]:
    with FOOTPRINT.open(newline="") as f:
        rows = list(csv.DictReader(f))
    out = {}
    for r in rows:
        main, lo, hi = parse_count(r["sites"])
        alt = parse_count(r["sites_alt"])
        if alt:
            lo, hi = min(lo, alt[0]), max(hi, alt[0])
        if not r["sites_source"] or not r["sites_where"]:
            raise SystemExit(f"{r['id']}: every site count needs a source and a place in it")
        out[r["id"]] = {"main": main, "low": lo, "high": hi, "staff": parse_count(r["staff"]),
                        "staff_alt": parse_count(r["staff_alt"]), "row": r}
    return out


# ---- Proportional-hazards fits with one covariate ---------------------------------------------

def cox_ll(b: float, t: np.ndarray, e: np.ndarray, x: np.ndarray) -> float:
    """Cox partial log-likelihood, Breslow's method for tied times."""
    order = np.argsort(-t, kind="stable")
    ts, es, eta = t[order], e[order], b * x[order]
    cum = np.logaddexp.accumulate(eta)
    last = np.searchsorted(-ts, -ts, side="right") - 1  # the risk set of a tie includes the whole tie
    return float(np.sum(es * (eta - cum[last])))


def exp_ll(b: float, t: np.ndarray, e: np.ndarray, x: np.ndarray) -> float:
    """Constant-hazard log-likelihood with the intercept profiled out."""
    d = e.sum()
    s = np.sum(t * np.exp(b * x))
    return float(d * math.log(d / s) + b * np.sum(e * x) - d)


def weibull_ll(b: float, t: np.ndarray, e: np.ndarray, x: np.ndarray) -> float:
    """Weibull proportional-hazards log-likelihood with shape and intercept profiled out."""
    d, slog = e.sum(), np.sum(e * np.log(t))

    def neg(logk: float) -> float:
        k = math.exp(logk)
        s = np.sum(t**k * np.exp(b * x))
        return -(d * logk + (k - 1) * slog + d * math.log(d / s) + b * np.sum(e * x) - d)

    r = optimize.minimize_scalar(neg, bounds=(-3.0, 3.0), method="bounded", options={"xatol": 1e-10})
    return -float(r.fun)


def weibull_shape(b: float, t: np.ndarray, e: np.ndarray, x: np.ndarray) -> float:
    d, slog = e.sum(), np.sum(e * np.log(t))

    def neg(logk: float) -> float:
        k = math.exp(logk)
        s = np.sum(t**k * np.exp(b * x))
        return -(d * logk + (k - 1) * slog + d * math.log(d / s) + b * np.sum(e * x) - d)

    return math.exp(optimize.minimize_scalar(neg, bounds=(-3.0, 3.0), method="bounded",
                                             options={"xatol": 1e-10}).x)


def fit(ll, t: np.ndarray, e: np.ndarray, x: np.ndarray, conf: float) -> dict:
    """Slope, profile-likelihood interval and likelihood-ratio p-value of no slope."""
    r = optimize.minimize_scalar(lambda b: -ll(b, t, e, x), bounds=(-BOUND, BOUND), method="bounded",
                                 options={"xatol": 1e-10})
    b_hat, ll_hat = float(r.x), -float(r.fun)
    cut = ll_hat - stats.chi2.ppf(conf, 1) / 2
    g = lambda b: ll(b, t, e, x) - cut  # noqa: E731
    lo = optimize.brentq(g, -BOUND, b_hat, xtol=1e-10) if g(-BOUND) < 0 else None
    hi = optimize.brentq(g, b_hat, BOUND, xtol=1e-10) if g(BOUND) < 0 else None
    lr = max(0.0, 2 * (ll_hat - ll(0.0, t, e, x)))
    return {"slope": b_hat, "lo": lo, "hi": hi, "lr_p": float(stats.chi2.sf(lr, 1)),
            "at_bound": abs(b_hat) > BOUND - 1e-3, "loglik": ll_hat}


def cox_slope(t: np.ndarray, e: np.ndarray, x: np.ndarray) -> float:
    r = optimize.minimize_scalar(lambda b: -cox_ll(b, t, e, x), bounds=(-BOUND, BOUND), method="bounded",
                                 options={"xatol": 1e-8})
    return float(r.x)


def main() -> int:
    numbers = json.loads((ROOT / "data" / "numbers.json").read_text())
    led = {i: numbers[i]["value"] for i in LEDGER_IDS}
    res = Results("E26", "e26_footprint_hazard", seed=SEED)
    res.detail("ledger_inputs", led)
    conf = led["claim-confidence"]
    plo, phi = (1 - conf) / 2, 1 - (1 - conf) / 2
    gen = np.random.default_rng(SEED)

    cases = load_cases()
    foot = load_footprint()
    ids = [r["id"] for r in cases]
    if set(ids) != set(foot):
        raise SystemExit(f"footprint table and E5's cases differ: {sorted(set(ids) ^ set(foot))}")
    t, e = map(np.array, zip(*(coded(r) for r in cases)))
    e = e.astype(int)
    if (len(ids), int(e.sum())) != (led["e5-cases"], led["e5-events"]) or \
            abs(t.sum() - led["e5-exposure-years"]) > 1e-9:
        raise SystemExit("E5's cases no longer give E5's events and exposure: rerun E5 first")
    n = len(ids)
    kind = {r["id"]: r for r in cases}

    def covariate(coding: str, g: float) -> np.ndarray:
        """log10 c, where a programme's sites grow as c t^g and it had S sites at time T."""
        return np.log10(np.array([foot[i][coding] for i in ids])) - g * np.log10(t)

    exp_hr = lambda v: math.exp(v) if v is not None else None  # noqa: E731
    by_g, sens, loo = {}, {}, {}
    for g in GROWTH:
        x = covariate("main", g)
        cox = fit(cox_ll, t, e, x, conf)
        if cox["at_bound"] or cox["lo"] is None or cox["hi"] is None:
            raise SystemExit(f"g = {g}: the Cox likelihood is monotone or its interval unbounded; report that")
        boot = np.empty(BOOT)
        for j in range(BOOT):
            i = gen.integers(0, n, n)
            boot[j] = cox_slope(t[i], e[i], x[i]) if e[i].sum() >= 2 else np.nan
        boot = boot[np.isfinite(boot)]
        by_g[g] = {"hr_decade": math.exp(cox["slope"]), "lo": math.exp(cox["lo"]), "hi": math.exp(cox["hi"]),
                   "lr_p": cox["lr_p"], "slope": cox["slope"],
                   "boot_lo": math.exp(q(boot, plo)), "boot_hi": math.exp(q(boot, phi)),
                   "boot_draws": int(boot.size), "boot_share_at_bound": float(np.mean(np.abs(boot) > BOUND - 1e-2))}
        subsets = {
            "low site coding": (covariate("low", g), np.ones(n, bool)),
            "high site coding": (covariate("high", g), np.ones(n, bool)),
            "states only": (x, np.array([kind[i]["actor"] == "state" for i in ids])),
            "nuclear only": (x, np.array([kind[i]["domain"] == "nuclear" for i in ids])),
            "programmes only (no single experiments)": (x, np.array([kind[i]["kind"] == "programme" for i in ids])),
            "without the USSR (most sites)": (x, np.array([i != "ussr-biopreparat" for i in ids])),
        }
        sens[g] = {}
        for name, (xs, keep) in subsets.items():
            f = fit(cox_ll, t[keep], e[keep], xs[keep], conf)
            sens[g][name] = {"cases": int(keep.sum()), "events": int(e[keep].sum()),
                             "hr_decade": math.exp(f["slope"]), "lo": exp_hr(f["lo"]), "hi": exp_hr(f["hi"]),
                             "lr_p": f["lr_p"]}
        loo[g] = {cid: math.exp(cox_slope(t[np.arange(n) != k], e[np.arange(n) != k], x[np.arange(n) != k]))
                  for k, cid in enumerate(ids)}

    # Form checks at g = 0: a constant hazard (E5's form) and a Weibull.
    x0 = covariate("main", 0.0)
    expo = fit(exp_ll, t, e, x0, conf)
    weib = fit(weibull_ll, t, e, x0, conf)
    weib["shape"] = weibull_shape(weib["slope"], t, e, x0)

    lows = [v["lo"] for v in by_g.values()]
    highs = [v["hi"] for v in by_g.values()]
    identified = all(v["lo"] > 1 for v in by_g.values()) or all(v["hi"] < 1 for v in by_g.values())
    sens_points = [v["hr_decade"] for g in GROWTH for v in sens[g].values()] + [v["hr_decade"] for v in by_g.values()]
    loo_points = [v for g in GROWTH for v in loo[g].values()]

    # Transfer to an AI run: a fast run's power over a slow one's for the same compute (E8).
    power_ratio = led["e8-power-1e26-now-p50"] / led["e8-power-1e26-pause-p50"]
    decades = math.log10(power_ratio)
    td_ratio = lambda hr: hr ** (-decades)  # noqa: E731

    # ---- Numbers ---------------------------------------------------------------------------
    ci = f"{conf * 100:.0f}%"
    sites = np.array([foot[i]["main"] for i in ids])
    staffed = [i for i in ids if foot[i]["staff"]]
    res.number("e26-cases", n, unit="cases", fmt=",.0f",
               label="E5's covert programmes given a footprint (sites named or counted by the sources)")
    res.number("e26-events", int(e.sum()), unit="discoveries", fmt=",.0f",
               label="of those, discovered from outside (the rest censored at self-disclosure)")
    res.number("e26-sites-min", float(sites.min()), unit="sites", fmt=",.0f",
               label="fewest sites of any programme in the table")
    res.number("e26-sites-max", float(sites.max()), unit="sites", fmt=",.0f",
               label="most sites of any programme in the table (main coding)")
    res.number("e26-sites-decades", float(np.log10(sites.max() / sites.min())), fmt=".1f",
               label="orders of magnitude the site counts span")
    res.number("e26-staff-cases", len(staffed), unit="cases", fmt=",.0f",
               label="programmes whose sources state a staff count: too few to fit staff as a footprint")
    for g, tag, say in ((0.0, "", "every site in place from the start (g = 0)"),
                        (0.5, "-g05", "sites growing as the square root of time (g = 0.5)"),
                        (1.0, "-g1", "sites added at a steady rate (g = 1)")):
        v = by_g[g]
        res.number(f"e26-cox-hr-decade{tag}", v["hr_decade"], fmt="sig2",
                   label=f"Cox hazard ratio of discovery per tenfold more sites, {say}; above 1, larger programmes found sooner")
        res.number(f"e26-cox-hr-decade{tag}-lo", v["lo"], fmt="sig2",
                   label=f"the same ratio ({say}), lower end of the {ci} profile-likelihood interval")
        res.number(f"e26-cox-hr-decade{tag}-hi", v["hi"], fmt="sig2",
                   label=f"the same ratio ({say}), upper end of the {ci} profile-likelihood interval")
        res.number(f"e26-cox-lr-p{tag}", v["lr_p"], fmt=".2f",
                   label=f"p-value of the likelihood-ratio test of no change in hazard with sites, {say}")
    res.number("e26-hr-decade-min", min(lows), fmt="sig2",
               label=f"lowest end of any {ci} interval of the hazard ratio per tenfold sites, over the growth assumptions")
    res.number("e26-hr-decade-max", max(highs), fmt="sig2",
               label=f"highest end of any {ci} interval of the hazard ratio per tenfold sites, over the growth assumptions")
    res.number("e26-sens-hr-min", min(sens_points), fmt="sig2",
               label="lowest Cox ratio per tenfold sites across codings, subsets and growth assumptions")
    res.number("e26-sens-hr-max", max(sens_points), fmt="sig2",
               label="highest Cox ratio per tenfold sites across codings, subsets and growth assumptions")
    res.number("e26-loo-hr-min", min(loo_points), fmt="sig2",
               label="lowest Cox ratio per tenfold sites leaving out one case at a time, over the growth assumptions")
    res.number("e26-loo-hr-max", max(loo_points), fmt="sig2",
               label="highest Cox ratio per tenfold sites leaving out one case at a time, over the growth assumptions")
    res.number("e26-slope-identified", 1.0 if identified else 0.0, fmt=",.0f",
               label=f"1 if every growth assumption's {ci} interval excludes no change on the same side, 0 if the slope is not identified")
    res.number("e26-power-ratio", power_ratio, fmt=".1f",
               label="facility power of a 1e26 FLOP run over today's longest sensible run over a pause's (E8 medians)")
    res.number("e26-td-fast-over-slow-min", td_ratio(max(highs)), fmt="sig2",
               label=f"a fast run's detection time over a slow run's, lowest over the {ci} intervals and growth assumptions, if the ratio per tenfold sites held per tenfold power (an assumption)")
    res.number("e26-td-fast-over-slow-max", td_ratio(min(lows)), fmt="sig2",
               label=f"the same, highest over the {ci} intervals and growth assumptions")

    res.detail("footprint", {i: {"sites": foot[i]["main"], "sites_low": foot[i]["low"], "sites_high": foot[i]["high"],
                                 "staff": foot[i]["staff"][0] if foot[i]["staff"] else None,
                                 "years": round(float(tt), 4), "discovered": int(ee),
                                 "source": foot[i]["row"]["sites_source"], "where": foot[i]["row"]["sites_where"]}
                             for i, tt, ee in zip(ids, t, e)})
    res.detail("count_rules", {"N": "the count the source states, or the number of sites it names",
                               "A to B": "geometric midpoint; A and B are the low and high codings",
                               "alternative": "another reading the source allows; the low and high codings take it"})
    res.detail("growth", {"model": "sites grow as c t^g from the programme's start; the covariate is log10 c",
                          "grid": list(GROWTH)})
    res.detail("cox_by_growth", {str(g): v for g, v in by_g.items()})
    res.detail("td_fast_over_slow_by_growth", {str(g): {"point": td_ratio(v["hr_decade"]), "lo": td_ratio(v["hi"]),
                                                        "hi": td_ratio(v["lo"])} for g, v in by_g.items()})
    res.detail("form_checks_g0", {"exponential": {**expo, "hr_decade": math.exp(expo["slope"])},
                                  "weibull": {**weib, "hr_decade": math.exp(weib["slope"])}})
    res.detail("sensitivity", {str(g): v for g, v in sens.items()})
    res.detail("leave_one_out", {str(g): {k: round(v, 6) for k, v in d.items()} for g, d in loo.items()})
    res.detail("staff", {"cases": staffed, "note": "stated for too few programmes to fit"})
    res.detail("transfer", {
        "power_ratio": power_ratio, "decades": decades,
        "assumption": "the hazard ratio per tenfold sites applies per tenfold facility power",
        "fails_where": ["weapons programmes were found mostly by intelligence, defectors and inspectors; "
                        "an AI run's power and chips are a different signature",
                        "a fast AI run concentrates more power at the same number of sites; sites, not power, "
                        "were measured",
                        "the record holds no case whose discovery is measured against power"],
    })
    res.write()
    return 0


def q(x: np.ndarray, p: float) -> float:
    return float(np.quantile(x, p))


if __name__ == "__main__":
    sys.exit(main())
