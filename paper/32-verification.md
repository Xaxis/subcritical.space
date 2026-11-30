# The verification record

Each claim had to pass six levels, named L1 to L6 here and distinct from Part II's limits, or be cut
or downgraded: a prior-art search (L1); a proof, or the reason it is empirical (L2); experiments on
real data or models (L3); a red team (L4); Paperwright's integrity, reviewer and editor desks, whose
notes we resolve (L5); and a fresh referee (L6). Every level was run by AI
helpers, Claude models of the family whose helpers wrote the work, each started afresh with only
its own written instructions. L2 and L3 are the work's own. The L1 searchers had proposed none of
the claims and quoted every work they relied on; the red team wrote none of the work, was told only
to break the claims, and reran every experiment and check; the L6 referee had not seen the work and gave its
verdicts before opening the record. These are separate instances, not separate people: they share
training and may share blind spots, so the record is only that independent. An application is
credited prior work used on AI; downgraded means reduced to a definition, a framing, a judgement or
a design. No claim is new, and none remains a candidate.
Each claim's standing and its verdict at every level that has run are in @tab:verification-record.

Table: Each claim's verdict at the levels that have run, and its standing {#tab:verification-record}

| Claim | Standing | L1 | L2 | L3 | L4 | L5 | L6 |
|---|---|---|---|---|---|---|---|
| C1 the line | application: (c) cut; (b) prior work | prior work | corrected | against | cut in part | survives with corrections | cut in part |
| C2 breakout time | downgraded: to an accounting frame | extends | proved under assumptions | against | survives with corrections | survives with corrections | survives with corrections |
| C3 detection | application: the merging rule prior work | prior work | corrected | supports | survives with corrections | survives with corrections | cut in part |
| C4 loop gain | downgraded: to a measurement design | extends | corrected | against | fails | survives | survives with corrections |
| C5 elicited capability | downgraded: to an untested design | extends | proved | untested | survives with corrections | survives with corrections | fails |
| C6 the certificate | application: no certificate while edges unmeasured | prior work | proved | against | survives with corrections | survives with corrections | survives |
| C7 coalition share | application: of C1 | prior work | corrected | against | survives with corrections | survives with corrections | survives with corrections |
| C8 footprint floor | application: with calculations; (b) cut | extends | corrected | untested | cut in part | survives with corrections | fails |
| C9 licence clock | application: engineering | prior work | corrected | mixed | survives with corrections | survives with corrections | survives |
| C10 the endpoint | downgraded: to a definition, (c) narrowed | extends | empirical | against | survives with corrections | survives with corrections | survives with corrections |
| C11 closure by input | downgraded: to framing until E4(d) | extends | corrected | untested | survives with corrections | survives with corrections | survives |
| C12 pathway ranking | downgraded: to a judgement | application | empirical | mixed | survives with corrections | survives with corrections | fails |


## Each claim's standing

- **C1**: (c), a response time computed from drills, is cut because every response waited on a
  political decision; (b), the margin as an error budget, is the partial-factor format of structural
  design [@jrc2008eurocodes].
- **C2**: (a) is cut because E1 cannot pin down the drift rate, (c) is untestable on public data, and
  (b) gains over one multiplier only where it decides nothing.
- **C3**: the merging rule is Fréchet's bound on a union [@frechet1935bounds], with the common-cause
  practice of risk assessment [@mosleh1998nureg5485]; E26 cannot identify the footprint's slope.
- **C4**: every estimator E4 tried fails at the only calibrated noise, a human speedrun's spread, so
  the trigger is cut, untested at real round noise.
- **C5**: E3 has run only as a CPU pilot too small to test it, the closest prior work is [@hofstatter2025elicitationgame], and its scope is
  only non-adaptive hiding on the sampled population, which leaves open every gate keyed to elicited
  capability.
- **C6**: no certificate issues while an edge is unmeasured, and E11 finds none can issue today.
- **C7**: the share is vacuous at fixed algorithms on its own inputs.
- **C8**: the floor as a bound cannot fail, the ground on which (b) was cut; the pool's multiple rests
  on an assumed pool; and E8 computes rather than tests. E27 tests closing the pool, not C8's parts.
- **C9**: the offline header check is prior work [@vls2026signer], so E25 is not a replication; on
  Bitcoin's real header chain, it is still the strongest empirical check in the paper.
- **C10**: the endpoint cannot warn, (c) holds only while a battery's baselines last, and (b) is
  untested.
- **C11**: Theorem 11.2 is right, and the test has not run.
- **C12**: of [28](../research/numbers.md#path-pairs) pairs among eight pathways, theft of weights now
  among them [@nevo2024securing], [9](../research/numbers.md#path-pareto-ours) are Pareto-ordered
  under our grades, which are assumptions; three blind graders' grades order
  [5](../research/numbers.md#path-pareto-g3) to [10](../research/numbers.md#path-pareto-g1) and
  reverse [0](../research/numbers.md#path-pareto-reversed), but they share our grades' model family,
  so their agreement overstates independence. Bostrom's comparison of routes declines to give an
  order of arrival [@bostrom2014fiveways].

## What level 6 changed

The referee's verdict was revise (major), nothing fatal: no proof it followed fails, no experiment
contradicts the paper's conclusion, and all thirteen formal checks that then existed pass on its
rerun. Propositions 1.10 and 1.11, their corollaries and a fourteenth check, on drift and repeated
attempts, came after it, so no referee has read them; all fourteen checks pass now. All its findings
were accepted, among them four no earlier level raised: E5's covert times are transfers, Gan's model
does not support prevention at our tolerance, only the declared path is evaluable, and detection is
assumed independent of intensity.

## What level 5 changed

Paperwright's reviewer recommended major revision, and its integrity desk found one cited claim
contradicted by its sources and many stated more firmly than their sources state them. We decided
every note and revised the paper: every party fails the line only under two conventions, attempts
must be bounded (Proposition 1.11), no verdict resting on E5's covert rate holds in either
direction, the pathway order is a partial order, E6's grid is illustrative, and the appendices give
the methods, the proofs and the labels. No standing changed. Level 5 is resolved by us, not passed:
the revised paper has not been through the desks again, no second fresh referee has read it, and
the sources with no DOI, arXiv ID or ISBN could not be checked there.


## Still open

One attack on the claims is open: C4.9, since E4(b) has not run. C9.4, that one secure element carries
every chip, is answered with a hole stated. C2.8, C5.6 and C11.5 wait on E15, E3 and E4(e). C3.8 and
C10.4 are now conceded in their claims, and two attacks on Part II stay open; the next section states
these and C9.4's hole as limitations. E27 tested Part II's first footing, closing the pool, and it
fails at historical rates.

## Settled since

A helper that wrote neither experiment checked two earlier non-reproductions. Proposition 2 of
[@emeryxu2024uncertainty] fails as stated at the paper's own Figure 2 parameters, a capability range
mu of [1.44](../research/numbers.md#rec-ex-mu) and enmity eta of
[0.9](../research/numbers.md#rec-ex-eta). At every finite decisiveness E6 tested, some capability
type gains by deviating, up to [0.017](../research/numbers.md#e6-ex-prop2-br-gain-max) where winning
safely is worth 1, and the type that gains most does so by choosing more safety than the proposition
prescribes; the gain vanishes only as decisiveness grows without bound. The check wrote its own
solver from the paper alone before opening E6's code; it agrees with E6 there, and finds the same at
the other parameters it tried. Corollary 2.1 computes a type's chance of winning as if every type chose the
same safety, exact only when safety does not vary with capability, and Proposition 2's does. So
neither Corollary 2.1, nor Figure 2's private curve, nor at those parameters the paper's headline
that public information is less risky except under high decisiveness can be relied on: in the
equilibrium E6 solves, public information is riskier at every decisiveness tested, by at least
[0.003](../research/numbers.md#e6-ex-public-minus-private-min). Uniqueness is not settled, the
published proof appendix could not be opened, and Crossref lists no correction.

The growth of OpenAI's compute in [@ho2025experiments] reproduces on the authors' first-day file, [1.31 per year](../research/numbers.md#e9-openai-gk-first); E9's earlier
figure came from their same-day revision, whose size is the uncertainty to carry. E9 now counts all
[12](../research/numbers.md#e9-reproduced) of its [12](../research/numbers.md#e9-recomputed)
recomputed estimates as reproduced.
