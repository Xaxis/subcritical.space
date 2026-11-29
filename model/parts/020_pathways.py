"""Part I, 6: the pathways, ranked by evidence (research/02-pathways.md).

Numbers the ranking needs that no chapter computed, each arithmetic on numbers earlier parts
defined. The theft-of-weights pathway's inputs, from Nevo et al.'s report, are in
data/inputs/020-pathways.toml and are cited directly. So are the ranking's grades: ours after the
three blind grades were read, each blind grader's, and the places each reader gave the pathways.
From them this part counts each reader's Pareto-ordered pairs, how far the readers agree on them,
and Kendall's W on their orders.
"""

from __future__ import annotations

import math
from collections import Counter

SECONDS_PER_DAY = 86_400

# The ranking's pathways, by the codes the claims file's grades use, and its two criteria.
PATHWAYS = ("rsi", "uc", "ds", "theft", "dist", "repl", "cl", "lha")
SEVEN = tuple(p for p in PATHWAYS if p != "theft")  # the routes graded before the blind grades
GRADERS = ("g1", "g2", "g3")
CRITERIA = ("effect", "hidden")


def pareto(q, key, pathways) -> set[tuple[str, str]]:
    """The pairs (a, b) in which a is graded strictly higher than b on both criteria: C12's
    definition, under which equal grades leave a pair unordered."""
    grade = {(c, p): q[key(c, p)] for c in CRITERIA for p in pathways}
    pairs = set()
    for i, a in enumerate(pathways):
        for b in pathways[i + 1 :]:
            if all(grade[c, a] > grade[c, b] for c in CRITERIA):
                pairs.add((a, b))
            elif all(grade[c, b] > grade[c, a] for c in CRITERIA):
                pairs.add((b, a))
    return pairs


def ours(c, p):
    return f"path-grade-{c}-{p}"


def before(c, p):
    """Our grades as the blind graders did not see them, kept in the claims file."""
    return f"claim-c12-{c}-{p}"


def grader(k):
    return lambda c, p: f"path-{k}-{c}-{p}"


def agreement(x, y) -> float:
    """Of the pairs either reader orders, the share both order the same way."""
    return len(x & y) / len(x | y)


def mean_agreement(sets) -> float:
    pairs = [(a, b) for i, a in enumerate(sets) for b in sets[i + 1 :]]
    return sum(agreement(a, b) for a, b in pairs) / len(pairs)


def kendall_w(orders) -> float:
    """Kendall's coefficient of concordance, corrected for ties: W = 12 S / (m^2 (n^3 - n) -
    m sum T), with S the squared deviations of the pathways' rank sums from their mean and T the sum
    of t^3 - t over each order's groups of t tied pathways, each group taking its mean rank."""
    m, items = len(orders), list(orders[0])
    n = len(items)
    sums = Counter()
    for order in orders:
        for p in items:
            below = sum(order[x] < order[p] for x in items)
            tied = sum(order[x] == order[p] for x in items)
            sums[p] += below + (tied + 1) / 2
    s = sum((sums[p] - m * (n + 1) / 2) ** 2 for p in items)
    ties = sum(t**3 - t for order in orders for t in Counter(order.values()).values())
    return 12 * s / (m * m * (n**3 - n) - m * ties)


def build(L, here) -> None:
    # -----------------------------------------------------------------------------------------
    # Recursive self-improvement. On D2's round-on-round definition, a constant gain g below 1
    # makes the rounds add up to 1 / (1 - g) times the first round's gain: the subcritical
    # multiplication of a pile below k = 1. An illustration only: in the dynamical chapter's
    # growth-law form, a gain below 1 slows the rate without capping the level.

    L.derive(
        "path-rsi-multiplier-median",
        lambda q: 1 / (1 - q["dyn-r-lm-corrected"]),
        "1 / (1 - dyn-r-lm-corrected)",
        fmt=",.1f",
        label="total gain of a closed software loop over all rounds, as a multiple of its first round, if g held at the corrected median r",
        defined_in=here(),
    )
    L.derive(
        "path-rsi-multiplier-illustration",
        lambda q: 1 / (1 - q["dyn-loop-gain-illustration"]),
        "1 / (1 - dyn-loop-gain-illustration)",
        fmt=",.1f",
        label="the same multiple at Cunningham et al.'s upper-end illustration of the loop gain",
        defined_in=here(),
    )

    # -----------------------------------------------------------------------------------------
    # Undeclared compute. How long the untraced pool would take to run a 1e26 FLOP training run,
    # if each untraced chip were one H100e at the physical chapter's reference utilisation (the
    # same reading that chapter makes when it divides the pool by a floor stated in H100e).

    L.derive(
        "path-covert-days-1e26",
        lambda q: q["phys-rahman-1e26-local"]
        / (q["phys-chips-unaccounted"] * q["phys-miri-h100e"] * 1e12 * q["phys-util-ref"])
        / SECONDS_PER_DAY,
        "phys-rahman-1e26-local / (phys-chips-unaccounted * phys-miri-h100e * phys-util-ref) / 86,400 s",
        unit="days",
        fmt=",.1f",
        label="days for the untraced chip pool, read as H100e at the reference utilisation, to run 1e26 FLOP",
        defined_in=here(),
    )

    # How long the channels that found past covert programmes take. With discovery as a Poisson
    # process at the historical rate, the mean wait is 1 / rate, and the time to bring the miss
    # chance down to beta is ln(1 / beta) / rate: D4's T_d(beta) for compute only those channels see.

    L.derive(
        "path-covert-mean-years",
        lambda q: 1 / q["org-covert-hazard"],
        "1 / org-covert-hazard",
        unit="years",
        fmt=",.0f",
        label="mean time to discovery of a covert programme at the historical discovery rate",
        defined_in=here(),
    )
    L.derive(
        "path-covert-td-prevent",
        lambda q: math.log(1 / q["def-prevent-beta"]) / q["org-covert-hazard"],
        "ln(1 / def-prevent-beta) / org-covert-hazard",
        unit="years",
        fmt=",.0f",
        label="detection time T_d at the prevention miss chance for compute only the historical channels see",
        defined_in=here(),
    )

    # -----------------------------------------------------------------------------------------
    # Long-horizon autonomy. Where the 80% horizon would be in a year if it grew at the 50%
    # horizon's measured rate: how far apart human-held gates could then sit before an agent
    # crosses between them unattended.

    L.derive(
        "path-horizon-p80-next-year",
        lambda q: q["dyn-horizon-p80"] * q["dyn-horizon-annual"] / 60,
        "dyn-horizon-p80 * dyn-horizon-annual / 60",
        unit="hours",
        fmt=",.0f",
        label="80% time horizon a year on, if it grows at the 50% horizon's annual multiple",
        defined_in=here(),
    )

    # -----------------------------------------------------------------------------------------
    # The ranking's grades, read by four readers: us, after the blind grades were folded in, and
    # three graders who graded all eight pathways without seeing our grades or order. Each reader's
    # Pareto-ordered pairs are the pairs its own grades order on both criteria. The blind test
    # proper compares the graders with the grades they did not see, on the seven routes those
    # covered; the rest compares readers on all eight.

    n = len(PATHWAYS)
    L.derive(
        "path-pairs",
        lambda q: n * (n - 1) / 2,
        "n * (n - 1) / 2 for the ranking's n = 8 pathways",
        fmt=",.0f",
        label="pairs of pathways in the ranking, theft of weights included",
        defined_in=here(),
    )
    L.derive(
        "path-pareto-ours",
        lambda q: len(pareto(q, ours, PATHWAYS)),
        "pairs (a, b) with path-grade-effect-a > path-grade-effect-b and path-grade-hidden-a > path-grade-hidden-b",
        fmt=",.0f",
        label="pairs of the eight pathways Pareto-ordered under our grades after the fold: one pathway graded higher on both criteria",
        note="our grades are judgements, so the count is one too",
        defined_in=here(),
    )
    L.derive(
        "path-pareto-ours-seven",
        lambda q: len(pareto(q, ours, SEVEN)),
        "the same count over the seven routes graded before the blind grades",
        fmt=",.0f",
        label="pairs of the seven earlier routes Pareto-ordered under our grades after the fold, against claim-c12-pareto-two before it",
        defined_in=here(),
    )
    L.derive(
        "path-pareto-over-lha",
        lambda q: sum(1 for _, b in pareto(q, ours, PATHWAYS) if b == "lha"),
        "pairs (a, lha) among path-pareto-ours",
        fmt=",.0f",
        label="of our Pareto-ordered pairs after the fold, those over long-horizon autonomy",
        defined_in=here(),
    )
    for k in GRADERS:
        L.derive(
            f"path-pareto-{k}",
            lambda q, k=k: len(pareto(q, grader(k), PATHWAYS)),
            f"pairs (a, b) with path-{k}-effect-a > path-{k}-effect-b and path-{k}-hidden-a > path-{k}-hidden-b",
            fmt=",.0f",
            label=f"pairs of the eight pathways Pareto-ordered under blind grader {k[1]}'s grades",
            defined_in=here(),
        )

    def consensus(q, pathways):
        return set.intersection(*(pareto(q, grader(k), pathways) for k in GRADERS))

    L.derive(
        "path-pareto-consensus",
        lambda q: len(consensus(q, PATHWAYS)),
        "pairs ordered the same way under all three blind graders' grades",
        fmt=",.0f",
        label="pairs of the eight pathways that every blind grader's grades order, and order the same way",
        defined_in=here(),
    )
    L.derive(
        "path-pareto-consensus-ours",
        lambda q: len(consensus(q, PATHWAYS) & pareto(q, ours, PATHWAYS)),
        "path-pareto-consensus pairs that path-pareto-ours orders the same way",
        fmt=",.0f",
        label="of the pairs every blind grader orders, those our grades after the fold order the same way",
        defined_in=here(),
    )

    def reversed_pairs(q):
        readers = [pareto(q, before, SEVEN), pareto(q, ours, PATHWAYS)]
        readers += [pareto(q, grader(k), PATHWAYS) for k in GRADERS]
        ordered = set().union(*readers)
        return {frozenset(pair) for pair in ordered if pair[::-1] in ordered}

    L.derive(
        "path-pareto-reversed",
        lambda q: len(reversed_pairs(q)),
        "pairs one reader's grades order one way and another reader's the other, over our grades before and after the fold and the three graders'",
        fmt=",.0f",
        label="pairs of pathways that one reader orders and another reverses",
        defined_in=here(),
    )

    # The blind test: our earlier pairs, over the seven routes, against each grader's.
    for k in GRADERS:
        L.derive(
            f"path-blind-confirm-{k}",
            lambda q, k=k: len(pareto(q, before, SEVEN) & pareto(q, grader(k), SEVEN)),
            f"claim-c12-pareto-two pairs that blind grader {k[1]}'s grades order the same way",
            fmt=",.0f",
            label=f"of our Pareto-ordered pairs before the fold, those blind grader {k[1]} orders the same way",
            defined_in=here(),
        )
    L.derive(
        "path-blind-agree-ours",
        lambda q: sum(agreement(pareto(q, before, SEVEN), pareto(q, grader(k), SEVEN)) for k in GRADERS)
        / len(GRADERS),
        "mean over the graders of |ours and theirs| / |ours or theirs|, Pareto pairs over the seven routes, our grades before the fold",
        fmt=",.2f",
        label="agreement of the blind graders with our Pareto-ordered pairs before the fold: of the pairs either orders, the share both order the same way, averaged over the graders",
        defined_in=here(),
    )
    L.derive(
        "path-blind-agree-graders",
        lambda q: mean_agreement([pareto(q, grader(k), SEVEN) for k in GRADERS]),
        "the same share between each two graders, averaged over the three pairs of graders, over the seven routes",
        fmt=",.2f",
        label="agreement of the blind graders with each other on the same seven routes",
        defined_in=here(),
    )
    L.derive(
        "path-agree-graders",
        lambda q: mean_agreement([pareto(q, grader(k), PATHWAYS) for k in GRADERS]),
        "the same share between each two graders, averaged over the three pairs of graders, over all eight pathways",
        fmt=",.2f",
        label="agreement of the blind graders with each other on all eight pathways",
        defined_in=here(),
    )

    # Kendall's W on the readers' overall orders. Each grader built its order by its own rule (one
    # by effect first, two by the sum of the grades), so W measures agreement on orders, rules
    # included, not on grades.

    def places(q, prefix, pathways):
        return {p: q[f"{prefix}-{p}"] for p in pathways}

    L.derive(
        "path-w-graders",
        lambda q: kendall_w([places(q, f"path-{k}-rank", PATHWAYS) for k in GRADERS]),
        "Kendall's W, tie-corrected, over the three blind graders' orders of the eight pathways",
        fmt=",.2f",
        label="Kendall's W of the three blind graders' orders of all eight pathways (1 is full agreement, 0 none)",
        defined_in=here(),
    )
    L.derive(
        "path-w-graders-seven",
        lambda q: kendall_w([places(q, f"path-{k}-rank", SEVEN) for k in GRADERS]),
        "the same over the seven routes graded before, each order restricted to them",
        fmt=",.2f",
        label="Kendall's W of the three blind graders' orders of the seven earlier routes",
        defined_in=here(),
    )
    L.derive(
        "path-w-blind",
        lambda q: kendall_w(
            [places(q, "path-pre-rank", SEVEN)] + [places(q, f"path-{k}-rank", SEVEN) for k in GRADERS]
        ),
        "the same with our order before the fold added as a fourth",
        fmt=",.2f",
        label="Kendall's W of the three blind graders' orders and ours before the fold, over the seven earlier routes",
        defined_in=here(),
    )
