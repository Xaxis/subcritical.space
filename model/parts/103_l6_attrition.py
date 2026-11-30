"""Level 6, second fresh review, finding M5: attrition of the untraced chip pool against algorithmic
drift.

A pool that cannot be replenished shrinks as its chips fail, while drift lowers the chips a breakout
needs. With the pool P(t) = P0 * S(t) and the capability-held floor F(t) = F0 / g^t (E8's capability
framing: the chips that buy, at year t, what F0 chips bought at the start), the pool's multiple of
the floor is M(t) = M0 * S(t) * g^t, M0 = P0 / F0 (e8-pool-shrink-1e26-pause, the pool over the bound
floor of a paused 1e26 FLOP run). Under a constant hazard h, S(t) = exp(-h t), so M falls only if
h > ln g, and then reaches 1 after ln(M0) / (h - ln g) years; at h <= ln g attrition alone never
brings the pool below the floor. The break-even is an annual loss of 1 - 1 / g of the pool.

The hazards: fleet counts (data/inputs/103-l6-attrition.toml: Llama 3's GPU-attributed interruptions,
an upper reading of loss; Delta's GPU replacements) and Titan's lifetime record (E28), the one
wear-out on record, read two ways (failures only, every removal). The highest reading any of them
supports is taken against the drift rates the ledger holds. Past the oldest age in Titan's record no
hazard is measured, so every horizon longer than that is an extrapolation, said in each label.

The smuggled stock's time to the breakout budget (Part II, prot-pool-years-*) is redone with the
stock decaying at the highest hazard: effective compute R * exp((ln g - h) t) accumulates to the
budget B = R * T0 after T = ln(1 + T0 (ln g - h)) / (ln g - h) years, T0 = prot-pool-years-fixed.

Every id starts with attr-.
"""

from __future__ import annotations

import math

YEAR_DAYS = 365.25


def poisson_upper(k: int, conf: float) -> float:
    """One-sided upper bound on a Poisson mean from k events: the mean at which P(X <= k) = 1 - conf.
    Exact, by bisection on the finite sum (k is a handful of events here)."""

    def cdf(mu: float) -> float:
        return sum(math.exp(i * math.log(mu) - mu - math.lgamma(i + 1)) for i in range(k + 1))

    lo, hi = 0.0, k + 50.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if cdf(mid) > 1 - conf:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def build(L, here) -> None:
    # -----------------------------------------------------------------------------------------
    # The fleet readings, per GPU-year.
    L.derive(
        "attr-llama3-gpu-events",
        lambda q: q["attr-llama3-gpu-faulty"] + q["attr-llama3-gpu-hbm"] + q["attr-llama3-gpu-sram"]
        + q["attr-llama3-gpu-gsp"] + q["attr-llama3-gpu-sdc"] + q["attr-llama3-gpu-thermal"],
        "attr-llama3-gpu-faulty + attr-llama3-gpu-hbm + attr-llama3-gpu-sram + attr-llama3-gpu-gsp + attr-llama3-gpu-sdc + attr-llama3-gpu-thermal",
        unit="interruptions",
        fmt=",.0f",
        label="unexpected interruptions in Llama 3's snapshot that its Table 5 places in the GPU category",
        defined_in=here(),
    )
    L.derive(
        "attr-llama3-rate",
        lambda q: q["attr-llama3-gpu-events"] * YEAR_DAYS / (q["attr-llama3-gpus"] * q["attr-llama3-days"]),
        "attr-llama3-gpu-events * 365.25 / (attr-llama3-gpus * attr-llama3-days)",
        unit="/yr",
        fmt=".0%",
        label="GPU-attributed interruptions a GPU-year in Llama 3's pre-training, read as if each retired its GPU: an upper reading of loss, since most were cleared by a reset or a swap",
        defined_in=here(),
    )
    for gen in ("a100", "h100"):
        L.derive(
            f"attr-delta-{gen}-rate",
            lambda q, g=gen: q[f"attr-delta-{g}-replaced"] * YEAR_DAYS / (q[f"attr-delta-{g}-gpus"] * q[f"attr-delta-{g}-days"]),
            f"attr-delta-{gen}-replaced * 365.25 / (attr-delta-{gen}-gpus * attr-delta-{gen}-days)",
            unit="/yr",
            fmt=".1%",
            label=f"{gen.upper()} GPUs physically replaced a GPU-year on NCSA's Delta",
            defined_in=here(),
        )
        L.derive(
            f"attr-delta-{gen}-rate-hi",
            lambda q, g=gen: poisson_upper(int(q[f"attr-delta-{g}-replaced"]), q["attr-conf"]) * YEAR_DAYS
            / (q[f"attr-delta-{g}-gpus"] * q[f"attr-delta-{g}-days"]),
            f"poisson_upper(attr-delta-{gen}-replaced, attr-conf) * 365.25 / (attr-delta-{gen}-gpus * attr-delta-{gen}-days)",
            unit="/yr",
            fmt=".1%",
            label=f"the same, its exact one-sided upper bound from so few replacements",
            defined_in=here(),
        )

    # The highest attrition any reading supports: Titan's original GPUs from two years of age,
    # every removal counted as a loss, at the upper end of its interval, unless a fleet reading
    # exceeds it.
    L.derive(
        "attr-hazard-max",
        lambda q: max(q["e28-orig-hazard-wear-removed-hi"], q["attr-llama3-rate"], q["attr-delta-a100-rate-hi"],
                      q["attr-delta-h100-rate-hi"]),
        "max(e28-orig-hazard-wear-removed-hi, attr-llama3-rate, attr-delta-a100-rate-hi, attr-delta-h100-rate-hi)",
        unit="/yr",
        fmt=".0%",
        label="the highest attrition rate any reading supports, as a hazard a year",
        defined_in=here(),
    )
    L.derive(
        "attr-loss-max",
        lambda q: 1 - math.exp(-q["attr-hazard-max"]),
        "1 - exp(-attr-hazard-max)",
        fmt="%",
        label="share of a pool lost in a year at that rate",
        defined_in=here(),
    )

    # -----------------------------------------------------------------------------------------
    # The break-even: the share of the pool that must fail each year just to keep its multiple of
    # the capability-held floor from growing, at each drift rate the ledger holds; and the drift
    # below which the highest attrition reading wins.
    for name, gid, what in (
        ("small", "comp-gundlach-small-annual-max", "the small-compute bound on algorithmic progress"),
        ("ho", "comp-ho-annual", "Ho et al.'s central rate"),
        ("rosetta", "comp-rosetta-algo", "the Rosetta rate"),
    ):
        L.derive(
            f"attr-breakeven-loss-{name}",
            lambda q, g=gid: 1 - 1 / q[g],
            f"1 - 1 / {gid}",
            fmt="%",
            label=f"share of the untraced pool that must fail every year for its multiple of the floor not to grow, with drift at {what}",
            defined_in=here(),
        )
    L.derive(
        "attr-breakeven-drift-max",
        lambda q: math.exp(q["attr-hazard-max"]),
        "exp(attr-hazard-max)",
        fmt=".2f",
        label="yearly drift rate (multiplier) below which attrition at the highest reading shrinks the pool's multiple of the floor; above it the multiple grows",
        defined_in=here(),
    )
    L.derive(
        "attr-breakeven-drift-wear",
        lambda q: math.exp(q["e28-orig-hazard-wear"]),
        "exp(e28-orig-hazard-wear)",
        fmt=".2f",
        label="the same at Titan's wear-out rate counting failures only",
        defined_in=here(),
    )

    # -----------------------------------------------------------------------------------------
    # Over the span Titan's record measures: the pool's multiple of the floor if it aged as Titan's
    # original GPUs did from installation, every removal counted as a loss (the reading most
    # favourable to attrition), with no drift and at the ledger's slowest drift above none.
    L.derive(
        "attr-record-multiple-nodrift",
        lambda q: q["e8-pool-shrink-1e26-pause"] * q["e28-orig-surv-end-removed"],
        "e8-pool-shrink-1e26-pause * e28-orig-surv-end-removed",
        fmt=",.0f",
        label="the untraced pool's multiple of the bound floor after as many years as Titan's record spans, had it aged as Titan's original GPUs did, every removal a loss, with no drift",
        defined_in=here(),
    )
    L.derive(
        "attr-record-multiple-small",
        lambda q: q["e8-pool-shrink-1e26-pause"] * q["e28-orig-surv-end-removed"]
        * q["comp-gundlach-small-annual-max"] ** q["e28-record-years"],
        "e8-pool-shrink-1e26-pause * e28-orig-surv-end-removed * comp-gundlach-small-annual-max ^ e28-record-years",
        fmt=",.0f",
        label="the same multiple of the capability-held floor with drift at the small-compute bound: higher than at the start",
        defined_in=here(),
    )
    L.derive(
        "attr-record-multiple-ho",
        lambda q: q["e8-pool-shrink-1e26-pause"] * q["e28-orig-surv-end-removed"]
        * q["comp-ho-annual"] ** q["e28-record-years"],
        "e8-pool-shrink-1e26-pause * e28-orig-surv-end-removed * comp-ho-annual ^ e28-record-years",
        fmt="sig2",
        label="the same with drift at Ho et al.'s central rate",
        defined_in=here(),
    )

    # -----------------------------------------------------------------------------------------
    # With no drift at all, the years attrition alone takes to bring the pool below the bound floor,
    # each hazard held constant from now: an extrapolation past the record's span for every reading.
    for name, hid, what in (
        ("max", "attr-hazard-max", "the highest reading"),
        ("wear", "e28-orig-hazard-wear", "Titan's wear-out rate counting failures only"),
        ("llama3", "attr-llama3-rate", "Llama 3's GPU-attributed interruption rate"),
        ("delta", "attr-delta-h100-rate", "Delta's H100 replacement rate"),
    ):
        L.derive(
            f"attr-years-nodrift-{name}",
            lambda q, h=hid: math.log(q["e8-pool-shrink-1e26-pause"]) / q[h],
            f"ln(e8-pool-shrink-1e26-pause) / {hid}",
            unit="years",
            fmt=",.0f",
            label=f"years for attrition alone to bring the untraced pool below the bound floor with no algorithmic drift, at {what} held constant from now (beyond any measured span)",
            defined_in=here(),
        )

    # -----------------------------------------------------------------------------------------
    # Part II's smuggled stock against the breakout budget, the stock decaying at the highest hazard.
    for name, gid, what in (
        ("small", "comp-gundlach-small-annual-max", "the small-compute bound"),
        ("ho", "comp-ho-annual", "Ho et al.'s central rate"),
        ("rosetta", "comp-rosetta-algo", "the Rosetta rate"),
    ):
        def years(q, g=gid):
            net = math.log(q[g]) - q["attr-hazard-max"]
            arg = 1 + q["prot-pool-years-fixed"] * net
            if net <= 0 or arg <= 0:
                raise ValueError(f"attr-pool-years-{name}: the decaying stock never reaches the budget")
            return math.log(arg) / net

        L.derive(
            f"attr-pool-years-{name}",
            years,
            f"ln(1 + prot-pool-years-fixed * (ln {gid} - attr-hazard-max)) / (ln {gid} - attr-hazard-max)",
            unit="years",
            fmt=".1f",
            label=f"years for the median smuggled stock to reach the breakout budget with efficiency growing at {what}, every chip failing at the highest attrition reading from now",
            defined_in=here(),
        )
