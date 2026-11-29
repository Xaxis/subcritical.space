#!/usr/bin/env python3
"""E27: can an untraced stock be brought under accounting? The record of declaration, registration,
amnesty and buyback, transferred to the untraced chip pool.

The protocol's first footing is that the pool of AI chips already sold and not traced to an owner
can be closed: registration at birth for new chips, a declaration window with an amnesty and a
price paid for the existing stock, completeness checked against makers' records, and contraband
status for chips never declared. E22 bounds supply from above; nothing had tested closure. This
compiles, case by case from sources opened, what such measures did to stocks that existed before
them, in tools/exp/data/e27_pool_closure.csv (one row per case) and
tools/exp/data/e27_pool_closure_figures.csv (one row per sourced figure, with its quote). The cases
fall into four classes, kept apart because they answer different questions:

  recovery  many holders, a stock largely off any register, brought under accounting by surrender
            or registration (firearms buy-backs, amnesties and registrations; missiles recovered or
            bought back; offshore assets declared under a tax amnesty). The analogue of a window
            for the untraced pool.
  state     one party declaring its own stock (nuclear material, chemical and biological weapons).
            The analogue of a state declaring the chips it holds.
  records   a stock recorded from the start, and the share its records leave unaccounted for
            (serial-numbered devices and registered firearms; national fissile material balances;
            two audits of weapons issued without full records, as the contrast). The analogue of
            registration at birth checked against makers' records.
  contrast  undeclared new production found by an independent physical measurement (CFC-11 under
            the Montreal Protocol). The analogue of chips still being made.

For a recovery or state case, the share brought under accounting is the count over the stock
beforehand. The stock is rarely known: each case's share is the range every sourced reading allows,
the count over each stock estimate (low and high), the count over the count plus what a source says
remained out, and any share a source states directly. A stock is never smaller than what was handed
in, so an estimate below the count is read as the count, and the case is marked unresolved: its
stock is too uncertain to tell a closed pool from an open one. In the Monte Carlo the share is drawn
log-uniform across that range for each case, which is drawing the stock log-uniform across its
estimates: a design choice, since no source gives a distribution. The pooled share is the median
across cases, with the cases resampled (a case bootstrap) in every draw.

The transfer is explicit and crude. The untraced pool (an assumed order of magnitude in the ledger)
is multiplied by one minus the pooled share and set against E8's chip floor for a 1e26 FLOP run at
a pause's run length, the bound (FP8, full utilisation) and the median estimate, and against the
1e24 FLOP bound. The share of the pool a window must leave out for chip accounting to resolve the
floor is the floor over the pool. For registration at birth, the residual the best records leave is
applied to the chips sold in 2024 and 2025, a lower bound on the fleet such a regime would register.
For a state, the best declaration share in the table is applied to the compute smuggled into one
country. What the transfer cannot carry, and where the analogy fails, is written into the result.

All randomness comes from one numpy generator seeded with SEED. No data are fetched: the inputs are
the two hand-compiled tables and ledger values read from data/numbers.json.

  .venv/bin/python tools/exp/e27_pool_closure.py      (CPU, seconds; see tools/exp/README.md)
"""

from __future__ import annotations

import csv
import json
import math
import re
import sys
import tomllib
from collections import defaultdict
from datetime import date
from pathlib import Path

import numpy as np
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import ROOT, Results  # noqa: E402

SEED = 20261128
DATA = Path(__file__).resolve().parent / "data"
CASES = DATA / "e27_pool_closure.csv"
FIGURES = DATA / "e27_pool_closure_figures.csv"
SOURCES = DATA / "e27_pool_closure.sources.toml"
DRAWS = 20_000
YEAR = 365.25
MONTH = YEAR / 12
CLASSES = ("recovery", "state", "records", "contrast")
KINDS = ("recovered", "stock", "remaining", "share", "multiple", "total", "unaccounted", "profile", "later",
         "context", "found", "onset", "back")
FLAGS = ("y", "n", "partial", "")
LEDGER_IDS = ["claim-confidence", "phys-chips-unaccounted", "e8-floor-1e26-pause-bound", "e8-floor-1e26-pause-p50",
              "e8-floor-1e24-pause-bound", "phys-chips-sold-2024", "phys-chips-sold-2025", "org-smuggled-cum"]

DATE_RULES = {
    "YYYY-MM-DD": "that day",
    "YYYY-MM": "the 15th of the month",
    "YYYY": "1 July of the year (an annual value or a year alone)",
}

ANALOGY_FAILS = [
    "Chips are small. A container holds a cluster at the floor's scale (P4), and no firearm, missile or "
    "drum of material in the table is as easy to hide for its value. The two recovery cases closest to "
    "chips, small and valuable missiles (ly-manpads-2011, af-stinger-1990), left a large part of their "
    "stocks out on every reading.",
    "Chips are valuable, so the price paid must beat the black market. The one buyback that paid far "
    "above the original price raised the black-market price instead of the recovery (af-stinger-1990).",
    "Chips are dual-use. Most holders have a lawful use, as firearm owners did. Registration without "
    "compensation drew small shares in three US states (us-ca-1989, us-ny-2013, us-ct-2013), and paying "
    "for any gun handed in drew smaller ones where the stock was the whole civilian stock (br-2004, "
    "ar-2007). The high share without compensation (ca-1995) was a registry its holders kept their guns "
    "under, not a surrender, and its official stock estimate moved down and up by more than a million guns in two years (oag2002firearms).",
    "Chips are still being made. Every recovery case closed a stock no longer growing in the measure's "
    "class; the chip pool is refilled by new production unless registration at birth works. The one "
    "case of undeclared new production (cfc11-2018) was found by an independent physical channel, "
    "years after it began.",
    "The holders include states. State declarations (za-1991 to ly-2004) covered the bulk of a stock "
    "but left out the dispersed or ready-to-use part (ly-2004, sy-2013, iq-1991-biological). The gaps "
    "were found by coercive inspection or only after the government that declared had fallen (sy-2013, "
    "ly-2004), and one declaration was never verified (kp-2008). A state holding chips is that case, "
    "not a firearm owner's.",
    "The cases measure what a window brought in against a stock known only roughly. Closure to the "
    "floor needs the residual known to a fraction of a percent, finer than any stock estimate in the "
    "recovery cases; only records kept from the start (the records class) say anything at that "
    "resolution, and they say the residual is larger than the floor allows.",
    "The cases come from regimes with courts, police or inspectors and, mostly, holders inside one "
    "jurisdiction. The chip pool spans jurisdictions, including parties outside any agreement.",
]

SEARCHED_NOT_KEPT = {
    "Germany, National Firearms Register and the 2009 amnesty": "no sourced estimate of the illegal stock",
    "New Jersey 1990 assault firearms law": "no stock estimate; the state's report could not be opened",
    "UK general firearms amnesties (1996 to 2019)": "no estimate of the illicit stock they targeted",
    "Ivory and other wildlife-trade stock declarations": "no estimate of the stock before registration",
    "US offshore voluntary disclosure (2008 on)": "no estimate of the hidden stock beforehand was verified",
    "US nuclear weapons lost and never recovered": "the commonly cited count is press analysis, with no "
    "official production total to set it against; not used",
    "Australia's 2003 handgun buyback": "not researched within the budget",
    "California's 2000 and 2017 registrations": "not researched within the budget",
}


def to_date(text: str) -> date:
    t = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", t):
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    if m := re.fullmatch(r"(\d{4})-(\d{2})", t):
        return date(int(m.group(1)), int(m.group(2)), 15)
    if m := re.fullmatch(r"(\d{4})", t):
        return date(int(m.group(1)), 7, 1)
    raise ValueError(f"no date rule for {text!r}")


def days(a: str, b: str) -> int:
    return to_date(b).toordinal() - to_date(a).toordinal()


def num(text: str) -> float | None:
    return float(text) if text.strip() else None


def bounds(r: dict) -> tuple[float, float]:
    v, lo, hi = num(r["value"]), num(r["lo"]), num(r["hi"])
    lo = lo if lo is not None else v
    hi = hi if hi is not None else v
    if lo is None or hi is None or lo > hi or lo < 0:
        raise SystemExit(f"{r['case']} {r['kind']}: needs a value or a low and high, low <= high")
    return lo, hi


def load() -> tuple[dict, dict]:
    with CASES.open(newline="") as f:
        cases = {r["case"]: r for r in csv.DictReader(f)}
    with FIGURES.open(newline="") as f:
        figs = list(csv.DictReader(f))
    listed = tomllib.loads((ROOT / "research" / "sources.toml").read_text())["source"]
    known = set(listed) | {a for s in listed.values() for a in s.get("aliases", [])}
    known |= set(tomllib.loads(SOURCES.read_text())["source"])
    by_case = defaultdict(list)
    for r in figs:
        if r["case"] not in cases:
            raise SystemExit(f"figure for unknown case {r['case']!r}")
        if r["kind"] not in KINDS:
            raise SystemExit(f"{r['case']}: unknown kind {r['kind']!r}")
        if not r["quote"] or not r["source"] or not r["where"]:
            raise SystemExit(f"{r['case']} {r['kind']}: every figure needs a quote, a source and where")
        by_case[r["case"]].append(r)
    for c in cases.values():
        if c["class"] not in CLASSES:
            raise SystemExit(f"{c['case']}: unknown class {c['class']!r}")
        for flag in ("register_before", "compensation", "amnesty", "independent_check", "close_to_chips"):
            if c[flag] not in FLAGS:
                raise SystemExit(f"{c['case']}: {flag} must be one of {FLAGS}")
        if c["class"] == "recovery" and sum(r["kind"] == "recovered" for r in by_case[c["case"]]) != 1:
            raise SystemExit(f"{c['case']}: a recovery case needs exactly one recovered count")
        if c["class"] == "records" and not ({"total", "unaccounted"} <= {r["kind"] for r in by_case[c["case"]]}):
            raise SystemExit(f"{c['case']}: a records case needs a total and an unaccounted figure")
    for key in sorted({c["source"] for c in cases.values()} | {r["source"] for r in figs}):
        if key not in known:
            raise SystemExit(f"source {key!r} is in neither research/sources.toml nor {SOURCES.name}")
    if len([c for c in cases.values() if c["class"] == "recovery"]) < 10:
        raise SystemExit(f"{CASES.name} has too few recovery cases; expected the full table")
    return cases, by_case


def share_range(rows: list[dict]) -> dict | None:
    """The share brought under accounting that every sourced reading allows, and whether the stock
    is resolved (no estimate at or below the count)."""
    rec = [r for r in rows if r["kind"] == "recovered"]
    count = bounds(rec[0])[0] if rec else None
    stocks, parts = [], defaultdict(lambda: [0.0, 0.0])
    for r in rows:
        if r["kind"] == "stock":
            lo, hi = bounds(r)
            if r["part"]:
                parts[r["part"]][0] += lo
                parts[r["part"]][1] += hi
            else:
                stocks.append((lo, hi))
    stocks += [tuple(v) for _, v in sorted(parts.items())]
    remaining = [bounds(r) for r in rows if r["kind"] == "remaining"]
    lows, highs, unresolved = [], [], False
    if count is not None:
        for lo, hi in stocks + [(count + a, count + b) for a, b in remaining]:
            unresolved |= lo <= count
            lows.append(count / max(hi, count))
            highs.append(count / max(lo, count))
    else:
        for slo, shi in stocks:
            for rlo, rhi in remaining:
                lows.append(1 - rhi / slo)
                highs.append(1 - rlo / shi)
    for r in rows:
        if r["kind"] == "share":
            lo, hi = bounds(r)
            lows.append(lo)
            highs.append(hi)
        elif r["kind"] == "multiple":
            m = bounds(r)[0]
            lows.append(1 / m)
            highs.append(1 / m)
    if not lows:
        return None
    lo, hi = min(lows), max(highs)
    return {"lo": lo, "hi": hi, "central": math.sqrt(lo * hi), "unresolved": unresolved, "count": count,
            "readings": len(lows)}


def main() -> int:
    numbers = json.loads((ROOT / "data" / "numbers.json").read_text())
    led = {i: numbers[i]["value"] for i in LEDGER_IDS}
    res = Results("E27", "e27_pool_closure", seed=SEED)
    res.detail("ledger_inputs", led)
    conf = led["claim-confidence"]
    plo, phi = (1 - conf) / 2, 1 - (1 - conf) / 2
    pct, pct_hi = f"{plo * 100:.0f}th", f"{phi * 100:.0f}th"
    gen = np.random.default_rng(SEED)

    cases, by_case = load()
    ids = sorted(cases)
    of = lambda cls: [c for c in ids if cases[c]["class"] == cls]  # noqa: E731
    recovery, state, records, contrast = of("recovery"), of("state"), of("records"), of("contrast")

    # ---- Each case's range ---------------------------------------------------------------------
    rng_of = {c: share_range(by_case[c]) for c in recovery + state}
    for c in recovery:
        if rng_of[c] is None:
            raise SystemExit(f"{c}: a recovery case needs a stock estimate, a remainder or a stated share")
    window = {}
    for c in ids:
        a, b = cases[c]["window_start"], cases[c]["window_end"]
        if a and b and cases[c]["class"] == "recovery":
            window[c] = days(a, b) / MONTH

    # ---- Monte Carlo over the recovery cases -----------------------------------------------------
    lo = np.array([rng_of[c]["lo"] for c in recovery])
    hi = np.array([rng_of[c]["hi"] for c in recovery])
    draws = np.exp(np.log(lo) + gen.random((DRAWS, len(recovery))) * (np.log(hi) - np.log(lo)))
    col = {c: i for i, c in enumerate(recovery)}

    def pooled(subset: list[str]) -> dict:
        m = draws[:, [col[c] for c in subset]]
        b = gen.integers(0, len(subset), (DRAWS, len(subset)))
        med = np.median(np.take_along_axis(m, b, axis=1), axis=1)
        return {"cases": subset, "n": len(subset), "median": float(np.median(med)),
                "lo": float(np.quantile(med, plo)), "hi": float(np.quantile(med, phi)), "draws": med}

    weak = [c for c in recovery if cases[c]["weak"]]
    subsets = {
        "all": recovery,
        "untraced (no register, or only part of the stock on one, beforehand)":
            [c for c in recovery if cases[c]["register_before"] != "y"],
        "not weak": [c for c in recovery if c not in weak],
        "contraband after": [c for c in recovery if cases[c]["contraband_after"] == "y"],
        "compensated": [c for c in recovery if cases[c]["compensation"] == "y"],
        "firearms only": [c for c in recovery if cases[c]["domain"] == "firearms"],
        "not firearms": [c for c in recovery if cases[c]["domain"] != "firearms"],
    }
    pools = {k: pooled(v) for k, v in subsets.items()}
    lead, untraced, strong = pools["all"], pools[list(subsets)[1]], pools["not weak"]

    # ---- The transfer to the chip pool -----------------------------------------------------------
    pool = led["phys-chips-unaccounted"]
    floor_b, floor_50, floor_24 = (led["e8-floor-1e26-pause-bound"], led["e8-floor-1e26-pause-p50"],
                                   led["e8-floor-1e24-pause-bound"])
    need = {"1e26 bound": floor_b / pool, "1e26 median estimate": floor_50 / pool, "1e24 bound": floor_24 / pool}
    after = pool * (1 - lead["draws"])
    resolved = [c for c in recovery if not rng_of[c]["unresolved"]]
    best = max(resolved, key=lambda c: rng_of[c]["hi"])
    after_best = pool * (1 - rng_of[best]["hi"])
    best_note = (f"{best}'s lowest stock estimate is below the count of distinct firearms its registry held by the "
                 "end of 2003 (cfc2003report), a count that includes guns acquired in 2003" if best == "ca-1995" else "")
    reach = {k: sorted(c for c in recovery if rng_of[c]["hi"] >= 1 - v) for k, v in need.items()}
    p_closed = {c: {k: float(np.mean(draws[:, col[c]] >= 1 - v)) for k, v in need.items()} for c in recovery}
    close = [c for c in recovery if cases[c]["close_to_chips"] == "y"]

    # ---- Records kept from the start -------------------------------------------------------------
    rec_table = {}
    for c in records:
        rows = by_case[c]
        total = sum(bounds(r)[0] for r in rows if r["kind"] == "total")
        unacc = sum(bounds(r)[0] for r in rows if r["kind"] == "unaccounted")
        entry = {"total": total, "unaccounted": unacc, "residual": unacc / total, "items": cases[c]["items"],
                 "register_before": cases[c]["register_before"],
                 "units": sorted({r["unit"] for r in rows if r["kind"] in ("total", "unaccounted")})}
        if cases[c]["items"] == "discrete" and total == int(total) and unacc == int(unacc):
            n, k = int(total), int(unacc)
            entry["cp_lo"] = float(stats.beta.ppf(plo, k, n - k + 1)) if k else 0.0
            entry["cp_hi"] = float(stats.beta.ppf(phi, k + 1, n - k))
        rec_table[c] = entry
    kept = [c for c in records if rec_table[c]["register_before"] == "y"]
    unkept = [c for c in records if rec_table[c]["register_before"] != "y"]
    rec_min = min(kept, key=lambda c: rec_table[c]["residual"])
    rec_median = float(np.median([rec_table[c]["residual"] for c in kept]))
    disc = [c for c in kept if rec_table[c]["items"] == "discrete"]
    disc_min = min(disc, key=lambda c: rec_table[c]["residual"])
    bulk_min = min((c for c in kept if rec_table[c]["items"] == "bulk"), key=lambda c: rec_table[c]["residual"])
    unkept_min = min(unkept, key=lambda c: rec_table[c]["residual"])
    fleet = led["phys-chips-sold-2024"] + led["phys-chips-sold-2025"]

    # ---- State declarations ----------------------------------------------------------------------
    st_rng = {c: rng_of[c] for c in state if rng_of[c] is not None}
    st_resolved = [c for c in st_rng if not st_rng[c]["unresolved"]]
    st_best = max(st_resolved, key=lambda c: st_rng[c]["hi"])
    st_median = float(np.median([st_rng[c]["central"] for c in st_rng]))
    gap = {}
    for c in state:
        found = [r for r in by_case[c] if r["kind"] == "found"]
        if found and cases[c]["window_start"]:
            gap[c] = days(cases[c]["window_start"], found[0]["date"]) / YEAR
    found_incomplete = [c for c in state if cases[c]["gap_found_by"] not in ("", "none", "never verified")]
    after_regime = [c for c in found_incomplete if cases[c]["gap_found_by"] == "regime change"]

    # ---- The contrast: undeclared new production -------------------------------------------------
    cfc = {r["kind"]: r for r in by_case[contrast[0]] if r["kind"] in ("onset", "found", "back", "share")}
    cfc_detect = days(cfc["onset"]["date"], cfc["found"]["date"]) / YEAR
    cfc_decline = days(cfc["found"]["date"], cfc["back"]["date"]) / YEAR
    cfc_share = bounds(cfc["share"]) + (num(cfc["share"]["value"]),)

    # ---- Numbers ---------------------------------------------------------------------------------
    spreads = [rng_of[c]["hi"] / rng_of[c]["lo"] for c in recovery if rng_of[c]["hi"] > rng_of[c]["lo"]]
    centrals = {c: rng_of[c]["central"] for c in recovery}
    if lead["hi"] >= 1 - need["1e26 median estimate"]:
        raise SystemExit("the pooled share reaches the floor's need; the conclusions below no longer hold")
    N = res.number
    N("e27-cases", len(ids), unit="cases", fmt=",.0f", label="cases in the pool-closure table, every class")
    N("e27-recovery-cases", len(recovery), unit="cases", fmt=",.0f",
      label="recovery cases: a stock held by many, largely off any register, brought under accounting by surrender or registration")
    N("e27-state-cases", len(state), unit="cases", fmt=",.0f", label="state cases: one party declaring its own stock")
    N("e27-records-cases", len(records), unit="cases", fmt=",.0f",
      label="records cases: a stock recorded from the start, and what its records leave unaccounted for")
    N("e27-weak-cases", len(weak), unit="cases", fmt=",.0f",
      label="recovery cases flagged weak (the stock only from industry, advocacy or press, or the count and the stock in different units)")
    N("e27-recovery-median", lead["median"], fmt="%",
      label="median share of the stock brought under accounting across the recovery cases, each case drawn across its sourced stock estimates, cases resampled")
    N("e27-recovery-median-lo", lead["lo"], fmt="%", label=f"the same pooled share, {pct} percentile")
    N("e27-recovery-median-hi", lead["hi"], fmt="%", label=f"the same pooled share, {pct_hi} percentile")
    N("e27-recovery-untraced-median", untraced["median"], fmt="%",
      label="the same pooled share over the recovery cases whose stock was off any register, or only partly on one, beforehand: the untraced pool's analogue")
    N("e27-recovery-untraced-median-lo", untraced["lo"], fmt="%", label=f"the same, {pct} percentile")
    N("e27-recovery-untraced-median-hi", untraced["hi"], fmt="%", label=f"the same, {pct_hi} percentile")
    N("e27-recovery-strong-median", strong["median"], fmt="%", label="the same pooled share, the cases flagged weak left out")
    N("e27-recovery-strong-median-lo", strong["lo"], fmt="%", label=f"the same, {pct} percentile")
    N("e27-recovery-strong-median-hi", strong["hi"], fmt="%", label=f"the same, {pct_hi} percentile")
    N("e27-recovery-case-min", min(centrals.values()), fmt="%",
      label="lowest recovery case's share (geometric middle of its sourced range)")
    N("e27-recovery-case-max", max(centrals.values()), fmt="%",
      label="highest recovery case's share (geometric middle of its sourced range)")
    N("e27-recovery-best-hi", rng_of[best]["hi"], fmt=".2%",
      note=best_note, label=f"the highest share any reading allows in a recovery case whose stock is resolved: {best} at its lowest stock estimate")
    N("e27-recovery-closest-hi", max(rng_of[c]["hi"] for c in close), fmt="%",
      label="the highest share any reading allows in the recovery cases flagged closest to chips (small, valuable, dual-use)")
    N("e27-recovery-unresolved", sum(rng_of[c]["unresolved"] for c in recovery), unit="cases", fmt=",.0f",
      label="recovery cases whose lowest stock estimate is at or below the count, so the sources cannot tell a closed stock from an open one")
    N("e27-stock-spread-median", float(np.median(spreads)), fmt=".1f",
      label="median, over the recovery cases with a range, of the highest share the sources allow over the lowest: how roughly the stock was known")
    N("e27-stock-spread-max", max(spreads), fmt=".1f", label="the largest such ratio")
    N("e27-window-months-median", float(np.median(list(window.values()))), unit="months", fmt=".0f",
      label="median length of the declaration or surrender window, recovery cases with both dates")
    N("e27-window-months-min", min(window.values()), unit="months", fmt=".1f", label="shortest such window")
    N("e27-window-months-max", max(window.values()), unit="months", fmt=".0f", label="longest such window")
    N("e27-need-residual-bound", need["1e26 bound"], fmt=".2%",
      label="share of the untraced pool a window may leave out for chip accounting to resolve the bound floor of a 1e26 FLOP run at a pause's run length (the floor over the pool)")
    N("e27-need-residual-p50", need["1e26 median estimate"], fmt=".2%",
      label="the same share against the floor's median estimate (BF16, utilisation drawn) instead of the bound")
    N("e27-need-residual-1e24-bound", need["1e24 bound"], fmt=".4%",
      label="the same share against the bound floor of a 1e24 FLOP run at a pause's run length")
    N("e27-pool-after-median", float(np.median(after)), unit="chips", fmt=",.0f",
      label="untraced chips left after a window at the pooled recovery share; the pool is an assumed order of magnitude")
    N("e27-pool-after-lo", float(np.quantile(after, plo)), unit="chips", fmt=",.0f", label=f"the same, {pct} percentile")
    N("e27-pool-after-hi", float(np.quantile(after, phi)), unit="chips", fmt=",.0f", label=f"the same, {pct_hi} percentile")
    N("e27-pool-after-over-floor-bound", float(np.median(after)) / floor_b, fmt=",.0f",
      label="untraced chips left after a window at the pooled share, over the bound floor of a 1e26 FLOP run at a pause's run length (below 1 would mean chip accounting resolves it)")
    N("e27-pool-after-over-floor-bound-lo", float(np.quantile(after, plo)) / floor_b, fmt=",.0f",
      label=f"the same ratio, {pct} percentile of the pooled share")
    N("e27-pool-after-over-floor-bound-hi", float(np.quantile(after, phi)) / floor_b, fmt=",.0f",
      label=f"the same ratio, {pct_hi} percentile of the pooled share")
    N("e27-pool-after-over-floor-p50", float(np.median(after)) / floor_50, fmt=",.0f",
      label="the same chips left over the floor's median estimate instead of the bound")
    N("e27-pool-after-over-floor-1e24-bound", float(np.median(after)) / floor_24, fmt=",.0f",
      label="the same chips left over the bound floor of a 1e24 FLOP run at a pause's run length")
    N("e27-pool-after-below-floor-p50", float(np.mean(after < floor_50)), fmt="%",
      label="share of draws in which the chips left after a window at the pooled share fall below the floor's median estimate")
    N("e27-pool-after-best-over-floor-bound", after_best / floor_b, fmt=".1f", note=best_note,
      label=f"untraced chips left at the most favourable reading of the best resolved case ({best} at its lowest stock estimate), over the bound floor")
    N("e27-pool-after-best-over-floor-p50", after_best / floor_50, fmt=".2f", note=best_note,
      label="the same, over the floor's median estimate" + (": below 1, so this one reading would resolve the median floor" if after_best < floor_50 else ""))
    N("e27-reach-bound-cases", len(reach["1e26 bound"]), unit="cases", fmt=",.0f",
      label="recovery cases whose sourced range reaches the share the bound floor needs (only where the stock estimate is at or below the count)")
    N("e27-reach-p50-cases", len(reach["1e26 median estimate"]), unit="cases", fmt=",.0f",
      label="recovery cases whose sourced range reaches the share the floor's median estimate needs")
    N("e27-records-residual-min", rec_table[rec_min]["residual"], fmt=".2%",
      label=f"smallest share left unaccounted for by records kept from the start ({rec_min})")
    N("e27-records-residual-median", rec_median, fmt=".1%",
      label="median share left unaccounted for, stocks recorded from the start (discrete items and bulk material)")
    N("e27-records-discrete-min", rec_table[disc_min]["residual"], fmt=".2%",
      label=f"smallest share unaccounted for among discrete items recorded from issue ({disc_min}, {cases[disc_min]['domain']})")
    N("e27-records-discrete-min-lo", rec_table[disc_min]["cp_lo"], fmt=".2%",
      label=f"the same share, Clopper-Pearson {conf:.0%} interval, low end")
    N("e27-records-discrete-min-hi", rec_table[disc_min]["cp_hi"], fmt=".2%",
      label=f"the same share, Clopper-Pearson {conf:.0%} interval, high end")
    N("e27-records-bulk-min", rec_table[bulk_min]["residual"], fmt=".2%",
      label=f"smallest share unaccounted for in a national fissile-material balance ({bulk_min})")
    N("e27-norecords-residual-min", rec_table[unkept_min]["residual"], fmt="%",
      label=f"smallest share unaccounted for among items issued without full item records ({unkept_min})")
    N("e27-fleet-need-residual", floor_b / fleet, fmt=".4%",
      label="share of the chips sold in 2024 and 2025 that registration at birth may leave unaccounted for, for chip accounting to resolve the bound floor of a 1e26 FLOP run at a pause's run length")
    N("e27-fleet-after-over-floor-bound", fleet * rec_table[rec_min]["residual"] / floor_b, fmt=",.0f",
      label="chips sold in 2024 and 2025 left unaccounted for at the best records residual in the table, over the bound floor")
    N("e27-fleet-after-median-over-floor-bound", fleet * rec_median / floor_b, fmt=",.0f",
      label="the same at the median records residual")
    N("e27-records-best-over-need", rec_table[rec_min]["residual"] / (floor_b / fleet), fmt=",.0f",
      label="best records residual in the table over the share registration at birth may leave out (chips sold in 2024 and 2025, bound floor)")
    N("e27-state-share-max", st_rng[st_best]["hi"], fmt=".1%",
      label=f"highest share declared in a state case whose stock is resolved ({st_best})")
    N("e27-state-share-median", st_median, fmt="%",
      label="median share declared across the state cases with a share (geometric middle of each range)")
    N("e27-state-smuggled-after-over-floor-bound", led["org-smuggled-cum"] * (1 - st_rng[st_best]["hi"]) / floor_b, fmt=",.0f",
      label="compute smuggled into one country, declared at the best state share in the table, the undeclared part over the bound floor")
    N("e27-state-gap-found", len(found_incomplete), unit="cases", fmt=",.0f",
      label="state declarations later found incomplete")
    N("e27-state-gap-after-regime-change", len(after_regime), unit="cases", fmt=",.0f",
      label="of those, found only after the government that made the declaration had fallen")
    N("e27-state-gap-years-median", float(np.median(list(gap.values()))), unit="years", fmt=".1f",
      label="median years from a state's declaration to the finding that it was incomplete, among those found")
    N("e27-cfc-detect-years", cfc_detect, unit="years", fmt=".1f",
      label="years from the start of undeclared CFC-11 production to its publication from atmospheric measurement")
    N("e27-cfc-decline-years", cfc_decline, unit="years", fmt=".1f",
      label="years from that publication to global CFC-11 emissions back near their earlier level (the 2019 annual value)")
    N("e27-cfc-undeclared-share", cfc_share[2], fmt="%",
      label="the unexpected rise as a share of global CFC-11 emissions (one standard deviation about 13 points)")
    for c in recovery + state:
        r = rng_of[c]
        if r is None:
            continue
        what = "share brought under accounting" if cases[c]["class"] == "recovery" else "share declared"
        N(f"e27-share-{c}-lo", r["lo"], fmt=".1%", label=f"{c}: {what}, lowest the sourced readings allow")
        N(f"e27-share-{c}-hi", r["hi"], fmt=".1%",
          label=f"{c}: {what}, highest the sourced readings allow" + (" (a stock estimate at or below the count)" if r["unresolved"] else ""))
    for c in records:
        N(f"e27-residual-{c}", rec_table[c]["residual"], fmt=".2%", label=f"{c}: share left unaccounted for by its records")

    # ---- Details ---------------------------------------------------------------------------------
    keep = ("class", "domain", "items", "jurisdiction", "measure", "window_start", "window_end", "register_before",
            "compensation", "amnesty", "contraband_after", "independent_check", "close_to_chips", "gap_found_by",
            "weak", "source", "where", "note")
    table = {}
    for c in ids:
        entry = {k: cases[c][k] for k in keep}
        entry["figures"] = [{k: r[k] for k in r if k != "case" and r[k]} for r in by_case[c]]
        if c in rng_of and rng_of[c] is not None:
            entry["share"] = rng_of[c]
        if c in window:
            entry["window_months"] = window[c]
        if c in rec_table:
            entry["records"] = rec_table[c]
        if c in gap:
            entry["years_to_gap"] = gap[c]
        if c in p_closed:
            entry["share_of_draws_reaching_the_need"] = p_closed[c]
        count = rng_of.get(c, {}) and rng_of[c]["count"]
        prof = [r for r in by_case[c] if r["kind"] == "profile" and r["value"]]
        if count and prof:
            entry["profile_over_count"] = [{"value": float(r["value"]), "over_count": float(r["value"]) / count,
                                            "unit": r["unit"], "note": r["note"]} for r in prof]
        table[c] = entry
    res.detail("conventions", {
        "classes": {"recovery": "many holders, a stock largely off any register, brought under accounting by surrender or registration",
                    "state": "one party declaring its own stock", "records": "a stock recorded from the start, and the share its records leave unaccounted for",
                    "contrast": "undeclared new production found by an independent physical measurement"},
        "share": "count over stock, over every sourced reading: each stock estimate, the count plus a sourced remainder, a share stated directly, one over a stated multiple; a stock below the count is read as the count (unresolved)",
        "draws": f"{DRAWS} draws; each case's share log-uniform across its range (no source gives a distribution); pooled share the median across cases resampled with replacement",
        "central": "a case's central share is the geometric middle of its range",
        "transfer": "pool times one minus the pooled share, against E8's chip floor; the pool's chips are read as H100e, as E8 reads them",
        "fleet": "chips sold in 2024 and 2025 (phys-chips-sold-2024 + phys-chips-sold-2025), a lower bound on the fleet registration at birth would cover",
        "date_rules": DATE_RULES,
        "kinds": {"recovered": "the count declared, registered or surrendered", "stock": "an estimate of the stock beforehand (parts with one label are summed)",
                  "remaining": "what a source says remained out after, same population", "share": "a share a source states directly",
                  "multiple": "the stock as at least a multiple of what was declared (an upper bound on the share)",
                  "total": "a records case's recorded stock (summed)", "unaccounted": "what its records leave unaccounted for (summed)",
                  "profile": "a count part way through", "later": "a later finding", "context": "a figure kept for context, not computed",
                  "found": "the date a state's declaration was found incomplete", "onset": "when undeclared production began",
                  "back": "when emissions were back near their earlier level"},
    })
    res.detail("cases", table)
    res.detail("recovery_pooled", {k: {kk: vv for kk, vv in v.items() if kk != "draws"} for k, v in pools.items()})
    res.detail("transfer", {
        "pool_chips": pool, "floors_h100e": {"1e26 bound": floor_b, "1e26 median estimate": floor_50, "1e24 bound": floor_24},
        "share_left_out_needed": need, "share_brought_in_needed": {k: 1 - v for k, v in need.items()},
        "chips_left_median": float(np.median(after)), "chips_left_lo": float(np.quantile(after, plo)),
        "chips_left_hi": float(np.quantile(after, phi)),
        "best_resolved_case": {"case": best, "share_hi": rng_of[best]["hi"], "chips_left": after_best},
        "cases_reaching_need": reach,
        "chips_left_untraced_subset_median": float(pool * (1 - untraced["median"])),
        "fleet_h100e": fleet, "fleet_left_unaccounted_at_best_records": fleet * rec_table[rec_min]["residual"],
        "fleet_left_unaccounted_at_median_records": fleet * rec_median,
        "smuggled_left_undeclared_at_best_state_share": led["org-smuggled-cum"] * (1 - st_rng[st_best]["hi"]),
    })
    res.detail("records_summary", {"recorded_from_start": kept, "without_full_records": unkept, "min": rec_min,
                                   "median": rec_median, "discrete_min": disc_min, "bulk_min": bulk_min})
    res.detail("state_summary", {"with_share": sorted(st_rng), "resolved": sorted(st_resolved), "best": st_best,
                                 "median_central": st_median, "found_incomplete": found_incomplete,
                                 "after_regime_change": after_regime, "years_to_gap": gap})
    res.detail("contrast_cfc11", {"detect_years": cfc_detect, "decline_years": cfc_decline,
                                  "undeclared_share": {"value": cfc_share[2], "lo_1sigma": cfc_share[0], "hi_1sigma": cfc_share[1]}})
    res.detail("analogy_fails", ANALOGY_FAILS)
    res.detail("searched_not_kept", SEARCHED_NOT_KEPT)
    res.detail("draws", DRAWS)
    res.write()
    return 0


if __name__ == "__main__":
    sys.exit(main())
