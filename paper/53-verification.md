# Appendix: the verification record

This appendix is the record of how the work was checked: each claim's verdict at each level of
verification, its standing, and what the last levels changed. The introduction summarises the
standings, and the results themselves are stated in Parts I to III. Each claim had to pass six
levels, named L1 to L6 here and distinct from Part II's limits, or be cut
or downgraded: a prior-art search (L1); a proof, or the reason it is empirical (L2); experiments on
real data or models (L3); a red team (L4); Paperwright's integrity, reviewer and editor desks, whose
notes we resolve (L5); and a fresh referee (L6). Every level was run by AI
helpers, Claude models of the family whose helpers wrote the work, each started afresh with only
its own written instructions. L2 and L3 are the work's own. The L1 searchers had proposed none of
the claims and quoted every work they relied on; the red team wrote none of the work, was told only
to break the claims, and reran every experiment and check; L6 ran twice, on the paper before
level 5 and on the paper as level 5 left it, and each referee had not seen the work and gave its
verdicts before opening the record. These are separate instances, not separate people: they share
training and may share blind spots, so the record is only that independent. An application is
credited prior work used on AI; downgraded means reduced to a definition, a framing, a judgement or
a design. No claim is new, and none remains a candidate.
Each claim's standing and its verdict at every level that has run are in @tab:verification-record.

Table: Each claim's verdict at the levels that have run, and its standing; L6 gives the first review's verdict, then the second's {#tab:verification-record}

| Claim | Standing | L1 | L2 | L3 | L4 | L5 | L6 |
|---|---|---|---|---|---|---|---|
| C1 the line | application: (c) cut; (b) prior work | prior work | corrected | against | cut in part | survives with corrections | cut in part; then survives with corrections |
| C2 breakout time | downgraded: to an accounting frame; (a) not shown | extends | proved under assumptions | against | survives with corrections | survives with corrections | survives with corrections, twice |
| C3 detection | application: the merging rule prior work | prior work | corrected | supports | survives with corrections | survives with corrections | cut in part; then survives |
| C4 loop gain | downgraded: to a measurement design; the trigger cut | extends | corrected | against | fails | survives | survives with corrections, twice |
| C5 elicited capability | downgraded: to an untested design, an application | extends | proved | untested | survives with corrections | survives with corrections | fails; then cut in part |
| C6 the certificate | application: no certificate while edges unmeasured | prior work | proved | against | survives with corrections | survives with corrections | survives, twice |
| C7 coalition share | application: of C1 | prior work | corrected | against | survives with corrections | survives with corrections | survives with corrections, twice |
| C8 footprint floor | application: with calculations; (b) cut | extends | corrected | untested | cut in part | survives with corrections | fails; then survives with corrections |
| C9 licence clock | application: engineering | prior work | corrected | mixed | survives with corrections | survives with corrections | survives, twice |
| C10 the endpoint | downgraded: to a definition, (c) narrowed | extends | empirical | against | survives with corrections | survives with corrections | survives with corrections, twice |
| C11 closure by input | downgraded: to framing until E4(d) | extends | corrected | untested | survives with corrections | survives with corrections | survives, twice |
| C12 pathway ranking | downgraded: to a judgement | application | empirical | mixed | survives with corrections | survives with corrections | fails; then survives with corrections |


## Each claim's standing

- **C1**: (c), a response time computed from drills, is cut because every response waited on a
  political decision; (b), the margin as an error budget, is the partial-factor format of structural
  design [@jrc2008eurocodes]; and that every party fails the line is a failure to certify, resting on
  two conventions chosen to be safe.
- **C2**: (a) is not shown, since E1 bounds the drift rate only below the frontier, (c) is untestable on public data, and
  (b) gains over one multiplier only where it decides nothing.
- **C3**: the merging rule is Fréchet's bound on a union [@frechet1935bounds], with the common-cause
  practice of risk assessment [@mosleh1998nureg5485]; E26 cannot identify the footprint's slope.
- **C4**: every estimator E4 tried fails at the only calibrated noise, a human speedrun's spread, so
  the trigger is cut; in the same simulation a pattern sandbagger silences it even on far tighter
  rounds, so real rounds alone cannot restore it.
- **C5**: E3 has run only as a CPU pilot too small to test it; it applies diagnostic-test practice
  to organisms prior work already uses to compare elicitation methods
  [@hofstatter2025elicitationgame; @taylor2025auditinggames]; and its scope is
  only non-adaptive hiding on the sampled population, which leaves open every gate keyed to elicited
  capability.
- **C6**: no certificate issues while an edge is unmeasured, and E11 finds none can issue today.
- **C7**: the share is vacuous at fixed algorithms on its own inputs.
- **C8**: the floor as a bound cannot fail, the ground on which (b) was cut; the pool's multiple rests
  on an assumed pool; and E8 computes rather than tests. E27 and E28 test closing the pool, not
  C8's parts.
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

## What the second level 6 review changed

A second referee who had not seen the work read the paper as level 5 left it. Its verdict was major
revision, nothing fatal: every number it traced resolves to the ledger, the three experiments it
reran reproduce exactly, all fourteen formal checks pass on its rerun, and the proofs it worked
through hold under their assumptions, Propositions 1.10 and 1.11 among them. Every source it opened
says what the paper cites it for. Each finding was checked against the code, the ledger or its
source before acting, none was rejected, and no standing moved.

Five findings changed the paper most. The model had read the one observed detection time on the
declared path as the time by which detection is 95% certain, which shortened it in the unsafe
direction; read as a mean, the illustrative line is
[5.0 years](../research/numbers.md#prot-line-declared), where it was
[2.0 years](../research/numbers.md#l6-q95-line-declared), and every number on that path moved with
it. That every party fails the line rested on two conventions chosen to be safe, so it is now stated
as a failure to certify: no party can be shown outside the line. E1 bounds progress at fixed compute
below the frontier and not at it, so C2(a) is not shown rather than cut. E4's sandbagging results,
which the paper had left out, are now in it, and they cut C4's trigger: a pattern sandbagger
silences it even on rounds tight enough to tell safe loops from runaway ones, so real staged rounds
could cut C4 but not alone restore its trigger. And no part of the work had analysed chips wearing
out; E28 does, on one fleet's lifetime record, and finds attrition does not close the untraced pool
at any drift rate A3 gives. Besides these, C5's label moved to an application of prior work, the
introduction states what the paper offers in one place, the proofs appendix proves every result the
paper states, and this record became an appendix. Two things it asked for wait on the owner:
archived copies of the live files some experiments read, and a referee outside the model family.

## What the first level 6 review changed

The referee's verdict was revise (major), nothing fatal: no proof it followed fails, no experiment
contradicts the paper's conclusion, and all thirteen formal checks that then existed pass on its
rerun. Propositions 1.10 and 1.11, their corollaries and a fourteenth check, on drift and repeated
attempts, came after it; the second referee read them, and all fourteen checks pass now. All its findings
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
the revised paper has not been through the desks again, though the second level 6 referee has read
it, and the cited works with no DOI, arXiv ID or ISBN, close to half of all the paper cites, could not be
checked there.


## Still open

One attack on the claims is open: C4.9, since E4(b) has not run. C9.4, that one secure element carries
every chip, is answered with a hole stated. C2.8, C5.6 and C11.5 wait on E15, E3 and E4(e). C3.8 and
C10.4 are now conceded in their claims, and two attacks on Part II stay open; the limitations
section, in Part III, states these and C9.4's hole. E27 and E28 tested Part II's first footing,
closing the pool, by surrender and registration and by attrition, and neither closes it. The second
level 6 referee's call for archived input files and for a referee outside the model family is open,
with the owner.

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
