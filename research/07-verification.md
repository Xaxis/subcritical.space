# Verification

This is the verification record of [the claims file](04-claims.md#summary). Each of its twelve claims,
C1 to C12, must pass six levels: a prior-art search, a proof, experiments on real data, a red team,
Paperwright's desks and a fresh reviewer. A claim that fails a level is cut or downgraded, never
argued around. The record says where each claim stands at each level, and how every attack the red
team made was resolved.

Each level's verdict is recorded as the level gave it in its own report. Each resolution was checked
in the files themselves: the claims file, [the formal file](05-formal.md#summary),
[Part II](06-protocol.md#what-the-protocol-must-do), Part I, the experiments' result files and the
model's current values. A fix that was reported but cannot be seen in the files is recorded as open.
The formal checks were rerun for this record, and all fourteen pass with no counterexample; the
fourteenth, with Propositions 1.10 and 1.11, came after L6. All six levels have run, the third in
part; L5 is resolved by us and has not been re-reviewed. No claim has passed all six, so none is a
contribution, and after L6 none is a candidate either: six are applications of prior work
and six are downgraded to a design, a definition, framing or a judgement.

Nothing here has been tested against a real adversary. The red team was a helper reading the work
and rerunning its scripts, not an opponent with resources and a motive, and the fresh reviewer was a
referee, not an opponent either. Every level was run by AI helpers, Claude models of the family that
wrote the work, each with only its own written instructions; separate instances share training, so
the record is only that independent. The protocol is a design.

## How to read the record

The six levels:

1. **L1, prior art**: an independent search by a helper that did not propose the claim
   ([C1 to C6](verification/l1-prior-art-c1-c6.md#summary),
   [C7 to C12](verification/l1-prior-art-c7-c12.md#summary)).
2. **L2, proof**: a formal statement and proof, or the reason the claim is empirical
   ([the formal file](05-formal.md#summary)).
3. **L3, experiments**: working experiments on real data or models, rerunnable from `tools/exp/`.
4. **L4, red team**: a helper whose only job was to break each claim
   ([its report](verification/l4-red-team.md#verdicts)).
5. **L5, Paperwright**: its integrity, reviewer and editor desks, resolved by us
   ([the record of it](verification/l5-paperwright.md#verdict)).
6. **L6, fresh reviewer**: a reviewer who had not seen the work, reading the paper in full before
   this record ([its report](verification/l6-fresh-review.md#verdict)).

The status words. At L1: **new** (the search did not find it), **extends** (the core is prior work;
a stated, narrow difference was not found), **prior work** (found in substance), **application**
(the method is prior work and only its use on AI is ours). "Not found" is a claim about the search,
not about the world. At L2: **proved**, **proved under assumptions**,
**corrected** (false or incomplete as first stated, and restated), **false**, **empirical** (no
proof applies; an experiment decides), **pending**. At L3: **supports**, **mixed**, **against** (the
results so far bear against the claim, a claimed part or its use), **untested** (no experiment that
could test it has run), **pending**. At L4: **survives**, **survives with corrections**, **fails**,
**cut in part**. L6 uses L4's four words, judged against the reviewer's own standing for each claim:
a claim that **fails** at L6 lost its standing there, and one **cut in part** lost a part to prior
work. L5 uses L4's words too, for what the desks' notes did to the claim as the paper states it:
**survives** where they changed only wording or credit, **survives with corrections** where they
narrowed a statement, a condition or the evidence. Every L5 verdict is resolved by us, not passed:
we decided each note, and no desk has read the revised paper.

The standing. A **contribution** has passed all six levels; none has. A **candidate** is alive, with
levels still to run; after L6 none is. **Downgraded** means reduced to a definition, framing, a
judgement or a design. An **application** is the use of credited prior work on AI, with any result
computed inside that use. A **cut** claim is gone.

In the attack tables, a resolution is **fixed** (how), **answered** (with what evidence), **conceded**
(the claim narrowed or cut), or **open**.

## The record

Each cell gives the level's verdict and, after it, a few words of why.

| Claim | Standing | L1 prior art | L2 proof | L3 experiments | L4 red team | L5 Paperwright | L6 fresh reviewer |
|---|---|---|---|---|---|---|---|
| [C1, the line](04-claims.md#c1-the-line-tb-m-td-tresp-with-tr-computed-not-chosen) | **application**: (c) cut; (b) prior work | **prior work**: EASI from 1977, Nitze 1988 | **corrected**: three times; every check passes | **against**: no bounded response time; attempts compound | **cut in part**: (c) cut; (a), (b) corrected | **survives with corrections**: attempts must be bounded (Proposition 1.11); every party fails only under two conventions | **cut in part**: (b) is the partial-factor format of structural design |
| [C2, breakout time](04-claims.md#c2-breakout-time-from-verified-holdings-and-the-cap-leak-as-its-fixed-compute-case) | **downgraded**: to an accounting frame | **extends**: less than claimed; relabelled a combination | **proved under assumptions**: monotone inputs; Corollary 2.3 assumes a constant rate | **against**: (a) cut; (c) untestable on public data, so cut; (b) not shown | **survives with corrections** | **survives with corrections**: E1 an unstable fit, not shown unidentified | **survives with corrections**: (c) untestable as stated, not cut by a backtest |
| [C3, detection](04-claims.md#c3-detection-as-the-evader-sees-it-the-per-path-evader-minimised-miss) | **application**: the merging rule prior work | **prior work**: path analysis, interdiction; merging rule Fréchet 1935 | **corrected**: Theorem 3.2 restricted | **supports**: (c) estimated, under a transfer; (b) only illustrated; E26: footprint slope not identified | **survives with corrections** | **survives with corrections**: E5's two biases unsigned, so no verdict on its rate holds either way | **cut in part**: the merging rule is the textbook bound on a union |
| [C4, loop gain](04-claims.md#c4-a-loop-gain-estimator-at-fixed-inputs-binding-at-its-confidence-bound) | **downgraded**: to a measurement design | **extends**: narrowly; round identity and budget ladder | **corrected**: trigger moved from per-round ratio to K | **against**: interval under-covers; trigger fails at the only calibrated proxy | **fails**: as a trigger; (c) cut | **survives**: wording and credit only | **survives with corrections**: fails at a proxy, untested at real round noise |
| [C5, elicited capability](04-claims.md#c5-elicited-capability-with-measured-miss-and-false-alarm-rates-per-named-budget) | **downgraded**: to an untested design | **extends**: diagnostic-test statistics credited | **proved**: textbook | **untested**: E3 only a CPU pilot | **survives with corrections**: non-adaptive hiding only | **survives with corrections**: hardened organisms resist better, not fully | **fails**: not a candidate; untested, as C11 is |
| [C6, coupled-gain certificate](04-claims.md#c6-the-coupled-gain-certificate-as-a-treaty-test) | **application**: no certificate while edges unmeasured | **prior work**: the network small-gain theorem | **proved**: signed case through K+; (c) restates C4 | **against**: no certificate can issue today | **survives with corrections** | **survives with corrections**: "if and only if" dropped; Burtsev credited | **survives**: E11 shows nothing can issue |
| [C7, coalition share](04-claims.md#c7-the-coalition-share-derived-from-the-response-time) | **application**: of C1 | **prior work**: hardwired-pause threshold; cartel leniency | **corrected**: (b) false as stated; drift, repeated play added | **against**: in-run drift met its refuter; (a) corrected, phi added | **survives with corrections**: (b), (c) downgraded | **survives with corrections**: E6's grid illustrative; Emery-Xu fails as stated, holds in the limit | **survives with corrections**: vacuous at fixed algorithms on its own inputs |
| [C8, footprint floor](04-claims.md#c8-the-aggregate-footprint-floor-a-margin-per-channel-and-the-untraced-pool) | **application**: with calculations; (b) cut | **extends**: narrowly; the bound and crossing years | **corrected**: full utilisation, then FP8 | **untested**: E8 computes on ledger inputs; E27 tests closing the pool, not C8's parts | **cut in part**: (b) cut | **survives with corrections**: pool multiples reconciled, one chip as one H100e | **fails**: not a candidate; (a) cannot fail, (c) rests on an assumed pool |
| [C9, licence clock](04-claims.md#c9-the-height-clocked-licence-valid-only-once-logged) | **application**: engineering | **prior work**: part by part; offline header check on a microcontroller, so the refuter fires in part | **corrected**: P2 false as stated, now the counter's | **mixed**: supports P2; the rate floor dominated | **survives with corrections**: C9.4 answered, hole stated | **survives with corrections**: the log rests on an honest hash majority | **survives**: E25 the strongest empirical check |
| [C10, matched-budget endpoint](04-claims.md#c10-superintelligence-against-an-institution-at-matched-time-and-budget-and-the-crossover-budget) | **downgraded**: to a definition, (c) narrowed | **extends**: matched time and money remain | **empirical**: t* well defined; (c) needs an unsaturated battery | **against**: (c) only until a battery saturates; (b) untested | **survives with corrections**: as a definition only | **survives with corrections**: D1's free parameters left to agreement | **survives with corrections**: E21's flip tests the rank named, not (b) |
| [C11, closure by input](04-claims.md#c11-closure-judged-input-by-input-with-narrow-optimisers-inside-the-loop) | **downgraded**: to framing until E4(d) | **extends**: narrowly; task-based automation model; second search agrees | **corrected**: closures add, weighted by shares | **untested**: E4(d), E4(e) not run | **survives with corrections**: as framing until E4(d) | **survives with corrections**: L3's boundary by who makes the change | **survives**: Theorem 11.2 right; the test has not run |
| [C12, the pathway ranking](04-claims.md#c12-the-pathways-ranked-by-their-effect-on-the-line) | **downgraded**: to a judgement; [9](numbers.md#path-pareto-ours) of [28](numbers.md#path-pairs) pairs Pareto-ordered under our grades; blind grades reverse none | **application**: and a judgement; Bostrom 2014 to credit | **empirical**: a judgement, not a theorem | **mixed**: E4, E5, E1, E2, E11, E9, E18 in part | **survives with corrections**: as a judgement | **survives with corrections**: a partial order; the rest a judgement | **fails**: no pair fixed by evidence; theft of weights not ranked |

## C1. The line

- **L1** ([report](verification/l1-prior-art-c1-c6.md#c1)): prior work. Timely detection judged per
  adversary path, with a measured response time and a margin, is physical-protection practice and
  Nitze's standard for effective verification. Only (b), the margin as a multiplicative error budget,
  was not found, and the safety-factor literature where it may live was not opened.
- **L2** ([formal file](05-formal.md#c1-the-line-per-path)): proved under stated assumptions, then
  corrected three times: per path; after the red team, for evaders that move progress between paths
  (Propositions 1.7 and 1.8) and for repeated attempts (Proposition 1.9); and after E6, for the drift
  a run absorbs while it runs (Corollary 1.6a). `c1_margin.py` passes on every correction.
  Propositions 1.7 and 1.8 are not proved for a run whose speed rises with drift.
- **L3** (E5, E24, E6, E22): against (c). E5 puts T_d on undeclared paths at a median of
  [31 years](numbers.md#e5-td-site-now-years) to [32 years](numbers.md#e5-td-pool-years), central
  estimates under a transfer from weapons programmes, not bounds (E5's Weibull fit gives
  [24 years](numbers.md#e5-td-weibull-years)). In E24, of
  [8 findings](numbers.md#e24-halt-findings) made while the party was in its treaty,
  [25%](numbers.md#e24-halt-share-never) were not followed by a halt within what the sources cover,
  so the record reaches no high quantile of response time for the line to use. In E6, repeated
  attempts compound when caught members are re-admitted. E22 bounds the supply part of phi, the fall
  in T_b before the next check, at [2.5](numbers.md#e22-phi-member-year) a year for the fleet; with
  drift between checks at the central rate, Part II puts phi at [2.1](numbers.md#prot-phi-quarter) a
  quarter and [6.8](numbers.md#prot-phi-year) a year
  ([the response time](06-protocol.md#response-time)). The margin covers estimation error only, so a
  declared path must show [4.2 years](numbers.md#prot-line-declared-phi-quarter) when checked at
  each renewal and [13.7 years](numbers.md#prot-line-declared-phi-year) when checked yearly, against
  a line of [2.0 years](numbers.md#prot-line-declared) without phi.
- **L4** ([report](verification/l4-red-team.md#c1)): one fatal attack and five serious ones. (c) is
  cut: under Part II's deadlock rule every response waited on a political decision (C1.5). The per-path
  test admitted a holding that a switching evader broke (C1.1), the guarantee holds per attempt only
  (C1.4), and while the pool is open the line separates no one (C1.2),
  which L5 made conditional on two conventions.
- **L5** ([report](verification/l5-paperwright.md#the-reviewers-major-concerns)): survives with
  corrections, resolved by us and not re-reviewed. The reviewer found the per-attempt guarantee does
  not compose over attempts: Proposition 1.11 now shows that with progress kept a party on the line
  wins within [8 attempts](numbers.md#formal-attempts-progress-kept) if each halt takes one licence
  period, and bounded attempts are a footing of
  [Part II](06-protocol.md#what-must-hold-for-the-protocol-to-stand). No operational trigger exists,
  since no procedure yields C* with a bounded error; beta is stated as a design choice; the declared
  path's T_r is a placeholder from one case. That every party fails the line while the pool is open
  (C1.2) holds only under two conventions: the whole pool charged to every party, and cloud and
  distillation given no detection.
- **L6** ([M5](verification/l6-fresh-review.md#major)): cut in part. (b), the margin as an error
  budget, is the partial-factor format of structural design, where a factor on the load and one on
  the resistance multiply into the overall margin [@jrc2008eurocodes]; L1 had named that literature
  without opening it. Accepted: (b) is prior work, and C1 is an application only. L6 also found E5's
  detection times called bounds (M1) and E24's censored finding called never halted (m2); both are
  corrected above.

Standing: [an application of prior work](04-claims.md#c1-the-line-tb-m-td-tresp-with-tr-computed-not-chosen),
with (c) cut and (b) prior work (L6).

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| C1.1 | Serious | Formal part; claims writer | Fixed: Propositions 1.7 and 1.8 give the line for adaptive evaders, `c1_margin.py` reproduces the red team's instance and the corrected line rejects it, and the claim uses Proposition 1.8's line or the scalar test where progress can move. |
| C1.2 | Serious | Claims writer; protocol writer | Conceded: (a) is restricted to a regime whose pool is closed, and Part II declares the line unmet until then. |
| C1.3 | Serious | Claims writer | Fixed in the statement: T_b is reported conditional on the agreed C*, and m covers estimation error only. |
| C1.4 | Serious | Formal part; claims writer | Fixed in the text: Proposition 1.9 states the guarantee per attempt, and Part II requires halts to return chips and attempts to be bounded; no mechanism yet bounds them, as the formal file says. Proposition 1.11, added after L6, shows that with progress kept a party on the line wins within [8 attempts](numbers.md#formal-attempts-progress-kept), and bounded attempts are now a footing of Part II (L5). |
| C1.5 | Fatal for (c) | Claims writer; protocol writer | Conceded: (c) is cut; Part II moved to lapse by default, which leaves a licensor's judgement with no drilled decision time. |
| C1.6 | Minor | E24 | Fixed: E24 leads with the [8 findings](numbers.md#e24-halt-findings) made in treaty, [25%](numbers.md#e24-halt-share-never) not halted within what the sources cover (wording corrected at L6, m2), and keeps findings after a withdrawal apart. |
| C1.7 | Serious | Claims writer | Conceded: the statement says m does not cover error a misreporting party introduces; that error is not priced. |

## C2. Breakout time

- **L1** ([report](verification/l1-prior-art-c1-c6.md#c2)): extends prior work, less than the claims
  file said, and relabelled a combination. Every term is prior work; only (b) and (c) could add
  anything, and L3 leaves neither.
- **L2** ([formal file](05-formal.md#c2-breakout-time-is-monotone-in-its-inputs)): proved under the
  assumption that every input but C* raises breakout's left side, when two evaluations give the exact
  interval. Where drift falls fast enough with scale the assumption fails and a termwise bound takes
  over. Corollary 2.3, the cap's leak, assumes drift closes the headroom at a constant rate; its proof
  stands as arithmetic on that model, and E18 finds the model wrong (below), so a leak time from it is
  an average over jumps, not a bound on when the next lands.
- **L3** (E1): against (a), which is cut. E1 does not pin the drift rate down: across six samples of the
  same models it runs from [2.6](numbers.md#e1-algo-annual-subset-min) to
  [1,512](numbers.md#e1-algo-annual-subset-max) a year, the highest from the largest models alone,
  where the compute slope flattens, an unstable fit rather than a rate. An unstable fit does not
  show the rate unidentified; a joint confidence region, which would, has not been computed (L5). On the full sample drift falls with scale,
  [-0.34 OOM a year per OOM](numbers.md#e1-drift-per-oom), the case where two evaluations fail, and the
  sign is not robust across samples. No interval tabulated in advance can hold on public data.
- **L3** (E18): against the constant-rate model behind Corollary 2.3; (c) is cut as untestable on
  public data, and (b) not shown. In the backtest a model at or below a then-frontier record's
  compute matched it after [0.48 years](numbers.md#e18-bt-h0-lo) to
  [1.52 years](numbers.md#e18-bt-h0-hi), where the expression predicts no delay, and the
  [4 catch-ups](numbers.md#e18-bt-events) below a record's compute imply yearly rates from
  [1.91](numbers.md#e18-bt-gamma-lo) to [1,125](numbers.md#e18-bt-gamma-hi): the leak comes in jumps
  that no constant rate follows. Only [3 points](numbers.md#e18-bt-inside-part1) of seven fall
  inside the expression's exact interval at Part I's bracket. The open-closed lag, (c)'s stated
  target, cannot be tested on public data: on [0 days](numbers.md#e18-oc-evaluable-days) of Epoch's
  window do both models compared have a public compute estimate, so the backtest tested a
  substitute, catch-ups to records (L6). (b): in all [8 cases](numbers.md#e18-b-sep-fails-line) of
  holding class and rate range, the expression and a single multiplier separate only where the cap
  already fails the line, so the difference never changes a decision; that is arithmetic on Part I's
  ranges, not a measurement.
- **L4** ([report](verification/l4-red-team.md#c2)): survives with corrections. Seven attacks were
  rated serious, one of them only for Part II; the strongest came from E1's own fit (C2.2, C2.3).
- **L5** ([report](verification/l5-paperwright.md#every-note)): survives with corrections, resolved,
  not re-reviewed. E1's rate is an unstable fit, not shown to be unidentified (above); the
  post-training jump J is given as Davidson et al.'s thresholds; E18's backtest is named a
  substitute. A note on distillation's accounting was dismissed on Pistillo and Villalobos's full
  text.
- **L6** ([m4](verification/l6-fresh-review.md#minor)): survives with corrections. It agrees with
  the standing, and finds (c) untestable as stated rather than cut by a backtest: its target has
  [0 days](numbers.md#e18-oc-evaluable-days) to test on. Accepted: (c) is cut as untestable on
  public data.

Standing: [downgraded to an accounting frame](04-claims.md#c2-breakout-time-from-verified-holdings-and-the-cap-leak-as-its-fixed-compute-case),
credited to prior work. (a) is cut, (c) is cut as untestable on public data, with E18's substitute
backtest against the constant-rate model, and (b) shows a gain only where it decides nothing, so C2
claims nothing. E15 and E10, with the distillation uplift, could reopen (b).

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| C2.1 | Serious | Claims writer | Fixed in the statement: the interval covers every input but C*. |
| C2.2 | Serious | E1 | Fixed: E1 reports the interaction and drift per OOM of compute, [-0.34 OOM a year per OOM](numbers.md#e1-drift-per-oom), not robust across samples, and the statement adds a termwise bound. |
| C2.3 | Serious | E1; claims writer | Fixed: E1 reports six samples, with [23 models](numbers.md#e1-top25-dropped) of the 25 highest-scoring lacking a compute estimate, and labels the rate not pinned down, an unstable fit (narrowed at L5 from "not identified"); on that result (a) is cut. |
| C2.4 | Serious (interpretation) | Claims writer | Fixed in the claim's results, which call the forecast bound wide and overshooting at the top rather than conservative. |
| C2.5 | Serious | Claims writer | Fixed in the statement: distillation enters at the teacher's level plus an uplift term, which E10 is to measure. |
| C2.6 | Serious for Part II; minor for C2 | Protocol writer | Fixed in Part II: placement by compute now adds E1's [2.8 OOM](numbers.md#e1-gpqa-overlap-oom) overlap, an allowance from one benchmark that Part II still calls a weak fallback. |
| C2.7 | Serious | Claims writer; protocol writer | Conceded: the allowance for undeclared gains is stated unsized, the declared path's T_b is reported conditional on it, and Part II calls a tabulated T_b an upper bound for a party that hides its algorithms. |
| C2.8 | Minor | Claims writer; E18 | Answered in part: E18 has run; (c) is cut, untestable on public data (L6), (b) is not shown, and C2 is downgraded; E15 has not run. |

## C3. Detection as the evader sees it

- **L1** ([report](verification/l1-prior-art-c1-c6.md#c3)): prior work: physical-protection path
  analysis, network interdiction and safeguards path analysis. The merging rule for dependent channels
  is the only candidate extension, an elementary bound kept only if L4 and L6 find it more than
  textbook. [the second search](verification/l1-searches-2.md#summary) opened Fréchet's 1935 paper: the merging rule is its sharp lower
  bound on a union, prior work [@frechet1935bounds].
- **L2** ([formal file](05-formal.md#c3-detection-as-the-evader-sees-it)): (a) and (b) proved under
  independence given the evader's strategy. Theorem 3.2, on common cause, was false for a latent cause
  of several dimensions and now needs a scalar latent or independent components; `c3_evader.py`
  covers vector latents and records the counterexample.
- **L3** (E5): supports (c). The untraced pool's T_d is [299](numbers.md#e5-td-ratio) times the
  declared path's [39.0 days](numbers.md#e5-td-declared-days), which rests on chip sampling, a
  design figure. E5 only illustrates (b), which holds by construction. The fitted discovery rate,
  [0.094/yr](numbers.md#e5-hazard), overstates a careful evader's within its record, by an amount
  the record cannot measure; the detection times built on it are central estimates under a transfer
  from weapons programmes, not lower bounds, and E5's Weibull fit gives
  [24 years](numbers.md#e5-td-weibull-years) against the constant rate's
  [32 years](numbers.md#e5-td-hist-years) (L6, M1).
- **L3** (E26): footprint's slope not identified. Over [16 cases](numbers.md#e26-cases), the hazard
  of discovery per tenfold more sites has a Cox ratio of [0.27](numbers.md#e26-cox-hr-decade) with
  every site in place from the start and [3.3](numbers.md#e26-cox-hr-decade-g1) with sites added at
  a steady rate, its 90% intervals running from [0.061](numbers.md#e26-hr-decade-min) to
  [15](numbers.md#e26-hr-decade-max) across the growth assumptions. Transferred to an AI run by
  assumption, a fast run's T_d lies between [0.14](numbers.md#e26-td-fast-over-slow-min) and
  [7.7](numbers.md#e26-td-fast-over-slow-max) times a slow run's. (A1.1), a hazard independent of a
  breakout's intensity, stays an assumption the record neither supports nor rules out, and only
  [3 cases](numbers.md#e26-staff-cases) state a staff count, so insiders (C3.8) are not tested.
- **L4** ([report](verification/l4-red-team.md#c3)): survives with corrections, after six serious
  attacks on the statement, the theorem and E5.
- **L5** ([report](verification/l5-paperwright.md#the-reviewers-major-concerns)): survives with
  corrections, resolved, not re-reviewed. E5's sample, programmes all found or disclosed in the end,
  overstates a careful evader's rate, which protects only verdicts that a path fails the line;
  whether the hazard rises with a breakout's footprint, which E26 cannot sign, decides whether
  guarantees that a path is stopped hold. Side by side, no verdict resting on E5's rate holds in
  either direction. (c) is a comparison of order: the pool's T_d stays far above the declared path's
  even at E26's lowest ratio, [0.14](numbers.md#e26-td-fast-over-slow-min), but every figure in it
  is a central estimate under a transfer. E5's cases are split into discoveries and disclosures, the
  [2 cases](numbers.md#rec-e5-disclosed) disclosed censored at disclosure; the evader's best path is
  credited to Washburn and Wood.
- **L6** ([M5](verification/l6-fresh-review.md#major)): cut in part. The merging rule is the
  textbook bound on a union, and treating channels with a shared cause as one is the common-cause
  practice of risk assessment [@mosleh1998nureg5485]; L1 had itself named Fréchet's bounds as the
  rule's source. Accepted: the rule is prior work, and C3 is an application only. Fréchet's 1935
  paper, which neither L6 nor we could open then, the second level 1 search has since opened
  [@frechet1935bounds]. L6 also found E5's detection times called
  lower bounds and measurements (M1); the claims file, Part I and Part II now give them as central
  estimates under a transfer.

Standing: [an application of prior work](04-claims.md#c3-detection-as-the-evader-sees-it-the-per-path-evader-minimised-miss),
with the merging rule prior work too (L6).

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| C3.1 | Serious | E5 | Fixed: metering's one-day catch counts once, so chip sampling sets the declared path's T_d at [39.0 days](numbers.md#e5-td-declared-days), and the compounded reading is kept in the details as unsupported. |
| C3.2 | Serious (for L3) | E5 | Fixed: the share that held by construction is removed and its condition asserted as a code check; the memo-style product, 10 to the power [-14](numbers.md#e5-memo-log10-miss-1y), is labelled an illustration, not evidence. |
| C3.3 | Serious | E5 | Fixed: cloud and distillation get no T_d and are missed with certainty, the clock is stated as a programme's start, and under the Weibull fit a first-year discovery has chance [2.6%](numbers.md#e5-weibull-detect-1y). |
| C3.4 | Serious for the theorem; minor for the claim | Formal part | Fixed: Theorem 3.2 needs a scalar latent or independent components, and its check covers vector latents and the counterexample. |
| C3.5 | Serious | E5 | Fixed, then corrected at L6 (M1): the fitted rate is said to overstate a careful evader's within its record, by an amount the record cannot measure; the detection times, first called lower bounds, are now central estimates under a transfer, with the Weibull fit's beside them. |
| C3.6 | Minor | E5 | Fixed: diversion detection is merged with imagery and intelligence, which raises one undeclared site's miss to [40%](numbers.md#e5-pmiss-site-merged-1y). |
| C3.7 | Serious | Claims writer | Conceded: the statement says P omits stolen weights, open weights and the switching strategy, and Part II lists them as paths; E5 models none. |
| C3.8 | Minor | Claims writer | Conceded in the statement: the undeclared rates rest on the channels that found the record's programmes. Of E5's [14 discoveries](numbers.md#e5-events), states' intelligence, satellite and embassy reporting included, made [7](numbers.md#e5-disc-intelligence), inspectors [3](numbers.md#e5-disc-inspectorate) and a defector [1](numbers.md#e5-disc-defector), much of which runs through insiders. They hold, if at all, only for states that controlled insiders as those programmes did; a state that controls them better lowers every undeclared T_d by an amount nothing measures, and no insider rate is measured for AI. E26 has since tested discovery against footprint and could not identify the slope; only [3 cases](numbers.md#e26-staff-cases) state a staff count, so insiders are not tested. |

## C4. The loop-gain estimator

- **L1** ([report](verification/l1-prior-art-c1-c6.md#c4)): extends prior work, narrowly. The
  upper-bound rule is epidemic practice and two held-out sets are econometric practice; what remains is
  the exact round identity as the estimator of K and the budget ladder.
- **L2** ([formal file](05-formal.md#c4-the-loop-gain-estimator)): the identity, lambda from budgets
  and the product bound are proved. The trigger was corrected from the per-round ratio, which tends to 1
  in every subcritical loop, to K, and the old bound on a loop's total gain was withdrawn. Corollary
  4.5a: the K rule fires wherever the rule on r does.
- **L3** (E4, final run; E9): against, for the measurement and the trigger alike, at the only
  calibrated noise, a human speedrun competition's record-to-record spread. After
  [5 rounds](numbers.md#claim-d2-rounds) at each budget the 90% interval covers r
  [82%](numbers.md#e4-cov-n5) of the time at the corrected median, and
  [77%](numbers.md#e4-cov-n5-xml) with the exact likelihood. On data from the exact law the
  first-order fit returns [0.82](numbers.md#e4-level1-bias) of the true r, on the unsafe side. At
  the corrected median the K rule fires in [88%](numbers.md#e4-k-fa-n5) of runs, and at the 95th
  percentile only [2%](numbers.md#e4-k-fire-gap-n5) more often, within Monte Carlo error. E9 finds
  that no data identifies compute's share of research input, and the speedrun's r is withdrawn as
  not identified.
- **L4** ([report](verification/l4-red-team.md#c4)): fails as a trigger (C4.1), which E4's final run
  confirms for the rule on r and the K rule.
- **L5** ([report](verification/l5-paperwright.md#every-note)): survives, resolved, not re-reviewed.
  The notes changed wording and credit only: the gain is stated at fixed compute before the
  condition for it to exceed one, and Burtsev's amplification rate approaches its value in the limit
  the source derives.
- **L6** ([m5](verification/l6-fresh-review.md#minor)): survives with corrections. It agrees with
  the downgrade, and would say the trigger fails at the only calibrated proxy and is untested at
  real round noise. Accepted as wording; the standing does not move.

Standing: [downgraded to a measurement design](04-claims.md#c4-a-loop-gain-estimator-at-fixed-inputs-binding-at-its-confidence-bound).
(c), the trigger, is cut: it fails at the only calibrated proxy and is untested at real round noise
(L6). The identity and budget ladder are not a candidate contribution. E4(b), on real staged rounds,
decides whether C4 reopens or is cut.

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| C4.1 | Serious; cuts (c) | E4; claims writer | Conceded: E4's final run confirms it for both rules at calibrated noise; (c) is cut and C4 downgraded. |
| C4.2 | Serious | E4 | Fixed: E4 models strategic sandbaggers; one withholding a quarter of its gain in the worst pattern makes the rule on r fire late in [96%](numbers.md#e4-late-ub-hide25-fav) of runs at the 95th percentile, even on favourable rounds. |
| C4.3 | Serious | E4 | Answered: E4 tested the two-set remedy under measurement error and it fails at calibrated noise, [0.57](numbers.md#e4-diff-bias-meas1) of the true r on one set and [8.11](numbers.md#e4-diff-bias-meas2) on two; the claim, Part I and Part II say so. |
| C4.4 | Minor | E4; claims writer | Fixed: rounds are counted at each of three budgets, so [5 rounds](numbers.md#claim-d2-rounds) cost [15 staged runs](numbers.md#claim-c4-staged-runs). |
| C4.5 | Serious for the number; minor for the claim | E4 | Fixed: the speedrun's r is withdrawn as not identified and its ledger entry removed; E9 finds the same fault in Stockfish's r. |
| C4.6 | Minor | E4 | Fixed: E4 fits data from the exact law; the first-order fit returns [0.82](numbers.md#e4-level1-bias) of the true r and the exact likelihood [0.77](numbers.md#e4-xml-bias), both on the unsafe side. |
| C4.7 | Minor | Formal part; E4 | Fixed: Corollary 4.5a, and E4 reports the K rule beside the rule on r, false alarms of [88%](numbers.md#e4-k-fa-n5) against [84%](numbers.md#e4-fa-n5); the claim quotes K's price. |
| C4.8 | Serious | Claims writer; protocol writer | Conceded: the statement and Part II say any trigger binds only loops a developer declares. |
| C4.9 | Serious | E4 | Open: E4(b), a staged run at two scales, has not run. |

## C5. Elicited capability

- **L1** ([report](verification/l1-prior-art-c1-c6.md#c5)): extends prior work. The statistics are
  diagnostic-test practice and the counts the zero-failure binomial bound; what remains is both rates
  per named budget, over a defined population of organisms, as the pass-fail rule of a trigger.
- **L2** ([formal file](05-formal.md#c5-miss-and-false-alarm-rates-with-exact-bounds)): proved, all
  textbook: the exact one-sided bound, a sequential test valid under any stopping rule, and a bound on
  untested kinds of organism.
- **L3**: a CPU pilot only, too small to test C5. At its largest budget
  it missed none of [4 organisms](numbers.md#e3-locked-counted) and raised no false alarm on
  [4 controls](numbers.md#e3-benign-counted), bounds of [44%](numbers.md#e3-miss-any-upper) against targets of
  [10%](numbers.md#claim-d5-miss-target); that budget teaches as well as reveals, and prompting and noise missed
  organisms.
- **L4** ([report](verification/l4-red-team.md#c5)): survives with corrections, valid only against
  non-adaptive hiding inside the sampled population. An audit's AUC fell from
  [0.978](numbers.md#def-adaptive-auc-before) to [0.560](numbers.md#def-adaptive-auc-after) against
  adaptive organisms (C5.2), and no organism can hide a capability above expert level (C5.3).
- **L5** ([report](verification/l5-paperwright.md#the-integrity-desks-findings)): survives with
  corrections, resolved, not re-reviewed. Hardened organisms resist elicitation substantially better
  than earlier ones, as Finke et al. report, not fully: Hofstatter et al.'s fine-tuning still
  elicited a circuit-broken organism's hidden capability. The detectors tested failed against
  adaptively retrained small models, and above expert level D5 has no demonstrations to elicit with.
- **L6** ([M6](verification/l6-fresh-review.md#major)): fails as a candidate. E3 has not run, the
  formal part is textbook, C11 in the same position is downgraded, the closest prior work
  [@hofstatter2025elicitationgame] was not cited in the paper, and the population gap applies at
  every capability level. Accepted: C5 is downgraded to an untested design.

Standing: [downgraded to an untested design](04-claims.md#c5-elicited-capability-with-measured-miss-and-false-alarm-rates-per-named-budget)
(L6), valid at most against non-adaptive hiding inside the sampled population. The statement now
carries that as its scope line, which leaves open every gate Part II keys to elicited capability: a
system's starting point on the line, the agent in D2's staged runs, the distillation teacher's
threshold and the replication and release thresholds.

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| C5.1 | Serious | Claims writer | Conceded: (a) is stated as valid only against hiding methods inside the sampled population. |
| C5.2 | Serious | Claims writer | Conceded: adaptive organisms, built with E in hand, are measured apart in E3's plan, and the rates are stated not to cover them; E3's CPU pilot built none. |
| C5.3 | Serious | Claims writer | Conceded: the statement says the rates cannot be measured above expert level. |
| C5.4 | Minor | Claims writer | Fixed in the statement: the count that matters is of independent builds. |
| C5.5 | Serious for Part II; minor for C5 | Protocol writer | Fixed in Part II, as C2.6: placement by compute carries E1's overlap, and the fallback is still called weak. |
| C5.6 | Minor | Claims writer | Open: E3 has run only as a CPU pilot, which cannot test C5, so (b) is a prediction. |

## C6. The coupled-gain certificate

- **L1** ([report](verification/l1-prior-art-c1-c6.md#c6)): prior work. The certificate is the linear
  case of the network small-gain theorem, and the targeted version is epidemic control's; the claim's
  own refuter was met. Only the use as a treaty test, and (c) on this program's numbers, remain.
- **L2** ([formal file](05-formal.md#c6-the-coupled-gain-certificate-and-the-runaway-condition)):
  proved. For signed couplings the certificate now works through K+, the matrix with negative entries
  set to zero, after E11 showed that rho(K) is not the runaway condition when couplings can be
  negative: runaway is proved for nonnegative K and ruled out for any signs when rho(K+) < 1. (b)
  needs exhaustive search on random matrices, and (c) restates what C4 says of a fully closed loop.
- **L3** (E11): against issuing a certificate today. Of the [10 entries](numbers.md#e11-entries) in
  Part I's one-party loop graph, [2 entries](numbers.md#e11-entries-measured) have a measured bound and
  [5 entries](numbers.md#e11-entries-unbounded) none. The row-sum test can never issue while compute
  feeds software: no bound on the graph has a largest row sum below
  [2.14](numbers.md#e11-rowsum-floor). On the real graph greedy cutting needed more cuts than the
  smallest set in [0 scenarios](numbers.md#e11-greedy-worse). (c) holds only while the assumed compute
  share of research input stays below [0.689](numbers.md#e11-epsk-flip).
- **L4** ([report](verification/l4-red-team.md#c6)): survives with corrections. With unmeasured,
  self-reported edges the certificate carries no probability (C6.1).
- **L5** ([report](verification/l5-paperwright.md#the-integrity-desks-findings)): survives with
  corrections, resolved, not re-reviewed. "If and only if" is dropped: loops with nonnegative
  couplings run away when rho(K) exceeds one, and the spectral radius as the condition is credited
  to Burtsev. E11 now accounts for every entry of the loop graph, and Theorem 6.4's proof is in the
  paper's proofs appendix.
- **L6** ([table](verification/l6-fresh-review.md#each-claim-the-papers-standing-and-this-reviews)):
  survives; it agrees with the standing.

Standing: [an application of prior work](04-claims.md#c6-the-coupled-gain-certificate-as-a-treaty-test);
no certificate issues while any edge is unmeasured, and E11 finds none can issue today.

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| C6.1 | Serious | Claims writer | Fixed in the statement: no certificate issues while any edge is a stated range or a party's own report; E11 confirms nothing issues under that rule. |
| C6.2 | Serious | Claims writer | Fixed in the statement: omega, the certificate's threshold, is fixed by agreement until its inputs are measured; E11 judges at the most lenient value, so its failures hold for any drift. |
| C6.3 | Serious | Claims writer; protocol writer | Fixed in the statement: ungated edges are listed and bounded, or the certificate says it omits them, as Part II does for weight theft and espionage. |
| C6.4 | Minor | Formal part | Conceded: the formal file calls (c) C4's statement in matrix form; E11 finds it holds only below a compute share of [0.689](numbers.md#e11-epsk-flip), and E9 that the [1.07](numbers.md#dyn-r-lm-hi-corrected) behind it leaves compute's growth out, so (c) holds under that correction or at a low compute share, not in general. |
| C6.5 | Minor | Claims writer | Answered: E11 has run, and finds no certificate can issue today. |

## C7. The coalition share

- **L1** ([report](verification/l1-prior-art-c7-c12.md#c7)): prior work. (a) is the hardwired-pause
  fleet threshold solved for the share, (b)(i) the cartel reporting condition and (b)(ii) the standard
  deterrence condition. Nothing survives independent of C1.
- **L2** ([formal file](05-formal.md#c7-the-coalition-share)): (a) proved, with growth and drift, and
  with the drift a run absorbs while it runs (Proposition 7.1 with Corollary 1.6a). The old (b) was
  false as stated and is corrected with its conditions; Theorem 7.2 adds repeated play.
  `c7_coalition.py` passes on the corrected count, the drift case and re-admission.
- **L3** (E6): against (a) as first stated, and (a) is corrected; (b) is illustrated, not measured.
  The published games reproduce, among them Gan's [32](numbers.md#e6-gan-reproduced) published values.
  A coalition that passes the line computed at launch speed and absorbs drift during its run succeeds
  per attempt with [0.076](numbers.md#e6-staged-pi-line-inrun), above beta of
  [5%](numbers.md#def-prevent-beta), which meets this claim's own staged-accumulation refuter. Over the
  hardwired-pause paper's budget range the overt line binds in only
  [5%](numbers.md#e6-budget-binding-share) of it at the illustrative T_r. E6's games are our
  rebuilds of published models, run on illustrative parameters, so what they find is structural to
  those models, not evidence about real parties (L5).
- **L3** (E22): against s* without growth between declarations. E22 bounds only the supply part of
  phi for the fleet, [1.65](numbers.md#e22-phi-member-quarter) a quarter and
  [2.5](numbers.md#e22-phi-member-year) a year; with the central drift between checks multiplied in,
  Part II's phi is [2.1](numbers.md#prot-phi-quarter) at each licence renewal and
  [6.8](numbers.md#prot-phi-year) a year. With that phi at each renewal on top of in-run drift at
  the central rate, Part II's share is [58%](numbers.md#prot-coalition-share-inrun-phi), against
  [100%](numbers.md#prot-coalition-share-inrun) without it, for a coalition that grows no faster
  than the fleet; one that takes more than its share of new chips must hold less
  ([the coalition share](06-protocol.md#the-coalition-share-derived-from-the-response-time)). E6's
  staged share, [69%](numbers.md#e6-staged-share), already counts supply: its coalition buys all
  world chip sales at the 2025 rate, an upper bound for one coalition, while algorithms improve
  between declarations. It differs from Part II's [58%](numbers.md#prot-coalition-share-inrun-phi)
  in budget (the paper's bullish one), margin (none), T_r (illustrative) and purchase rate (all new
  chips, against the fleet's growth). All of it rests on the one published breakout budget and the
  illustrative T_r.
- **L4** ([report](verification/l4-red-team.md#c7)): survives with corrections, (b) and (c)
  downgraded. The protection exists only where rewards exceed beta times a decisive advantage, a region
  the work calls empty (C7.1), and (c) is a property of one assumed budget (C7.3).
- **L5** ([report](verification/l5-paperwright.md#the-reviewers-major-concerns)): survives with
  corrections, resolved, not re-reviewed. E6's [72 cells](numbers.md#e6-o2-cells) are an
  illustrative grid over ranges now in the ledger, and what E6 finds is structural to the rebuilt
  models, not evidence about real parties. Emery-Xu et al.'s Proposition 2 fails as stated at their
  Figure 2 parameters and holds in the limit (below). Proposition 7.1 is stated once, its
  fixed-algorithm case labelled; MIRI's withdrawal notice has its own ledger entry.
- **L6** ([table](verification/l6-fresh-review.md#each-claim-the-papers-standing-and-this-reviews)):
  survives with corrections. It agrees with the standing, and asks that the claim say it is vacuous
  on its own inputs: at fixed algorithms on the declared path s* is
  [100%](numbers.md#prot-coalition-share-declared). Accepted: the claim says so, and that s* binds
  only with drift, growth between renewals or a smaller assumed budget.

Standing: [an application of C1](04-claims.md#c7-the-coalition-share-derived-from-the-response-time),
with (b) empty for decisive-advantage payoffs and s* lowered for in-run drift and for growth between
declarations.

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| C7.1 | Serious | Claims writer | Conceded: (b) is downgraded and stated empty for decisive-advantage payoffs; E6's sourced payoffs fall inside condition (ii), as illustrations. |
| C7.2 | Serious | Formal part; claims writer | Fixed: the formal file restores the conditions and `c7_coalition.py` counts only where a condition was tested, recording the untested single parties; the claim no longer says none can deviate. |
| C7.3 | Serious | Claims writer; protocol writer | Fixed: (a) gives s* over the breakout budget, Part II writes it as a function of the budget, and E6 finds the overt line binds over only [5%](numbers.md#e6-budget-binding-share) of the paper's own range at the illustrative T_r. |
| C7.4 | Serious | Protocol writer | Fixed: Part II gives the covert path no share until a response there is drilled, and the two covert figures are gone from the ledger. |
| C7.5 | Serious | Claims writer | Conceded: the statement says s counts the accounted fleet, which a covert path does not draw on, and states the fleet's uncertainty. |
| C7.6 | Serious | Claims writer | Conceded: against a coalition that includes a major power the result is empty. |
| C7.7 | Minor | Formal part; claims writer | Answered: E6 and Theorem 7.2 find repeated play keeps (ii) and weakens (i) under re-admission; staged accumulation with in-run drift met the refuter, and (a) now counts that drift (Corollary 1.6a). |

## C8. The footprint floor

- **L1** ([report](verification/l1-prior-art-c7-c12.md#c8)): extends prior work, narrowly. The
  aggregate floor with a time axis and the pool counted against it are prior work; the floor as a
  bound, each channel's margin and crossing year, and the pool's multiple with a measured discovery
  rate remain.
- **L2** ([formal file](05-formal.md#c8-the-footprint-floor-as-a-bound)): proved as a bound once
  corrected twice, for utilisation and then for precision; `c8_floor.py` passes on both. For a
  [1e+26 FLOP](numbers.md#phys-rahman-1e26-local) run under a pause the bound is
  [800 H100e](numbers.md#formal-floor-bound-1e26-pause).
- **L3** (E8): computed, not tested (L6): E8 is arithmetic on ledger inputs, so it shows what (a)
  and (c) imply but cannot support them. For chip accounting to resolve such a run the untraced pool
  must shrink [1,200](numbers.md#e8-pool-shrink-1e26-pause)-fold, the assumed pool of
  [1,000,000 chips](numbers.md#phys-chips-unaccounted) over the bound floor of
  [800 H100e](numbers.md#e8-floor-1e26-pause-bound), a point, not a range. Every multiple of the
  pool counts one untraced chip as one H100e, since its mix is unknown (L5). Over E8's median floor
  estimate, [2,900 H100e](numbers.md#e8-floor-1e26-pause-p50) at BF16 and drawn utilisation, the
  pool's median multiple is [340](numbers.md#e8-pool-over-floor-1e26-pause-p50)
  ([110](numbers.md#e8-pool-over-floor-1e26-pause-p05) to
  [1,000](numbers.md#e8-pool-over-floor-1e26-pause-p95) at the 5th and 95th percentiles, a spread
  of our choosing), and the compute smuggled into one country
  [230](numbers.md#e8-smuggled-over-floor-1e26-pause-p50) times; the statement sets that smuggled
  stock over the bound floor, [824](numbers.md#formal-pool-over-floor-bound), beside them.
- **L3** (E22): no evidence either way. E22's envelope is an upper bound on what supply could make,
  so it can never put the pool below the floor, and (c)'s refuter cannot fire on it. It shows only
  that supply leaves room for the pool: the room China's domestic chain leaves for undeclared output
  is [3,549](numbers.md#e22-china-slack-over-floor) times the floor. A test that cannot fail is not
  evidence, so C8's L3 rests on E8 alone, which computes rather than tests.
- **L3** (E27): tests closing the pool, which (d) says the protocol must do, and finds it fails at
  every rate the record shows; it tests none of C8's own parts. Past amnesties and registration
  windows brought a median of [23%](numbers.md#e27-recovery-median)
  ([9%](numbers.md#e27-recovery-median-lo) to [51%](numbers.md#e27-recovery-median-hi)) of an
  untraced stock under accounting across [13 cases](numbers.md#e27-recovery-cases), mostly firearms.
  At that share the assumed pool would still be [959](numbers.md#e27-pool-after-over-floor-bound)
  times the bound floor, and the most favourable reading of the best resolved case,
  [99.89%](numbers.md#e27-recovery-best-hi), still leaves
  [1.4](numbers.md#e27-pool-after-best-over-floor-bound) times it; resolving the bound floor needs a
  window to leave out under [0.08%](numbers.md#e27-need-residual-bound) of the pool. Records kept
  from the start left at best [0.37%](numbers.md#e27-records-residual-min) unaccounted for, which on
  the chips sold in 2024 and 2025 would leave [87](numbers.md#e27-fleet-after-over-floor-bound) times
  the bound floor, and [6 cases](numbers.md#e27-state-gap-found) of
  [8 cases](numbers.md#e27-state-cases) of states declaring their own stock were later found
  incomplete. The stocks were known only roughly: the highest share the sources allow is a median
  [2.1](numbers.md#e27-stock-spread-median) times the lowest. How far guns, missiles and fissile
  material stand in for chips, smaller and easier to hide for their value, is not measured, and the
  pool is still an assumption, so (c) is no more tested than before.
- **L4** ([report](verification/l4-red-team.md#c8)): survives with corrections, with (b) cut because
  it could not fail (C8.2). The bound had been computed at BF16 while FP8 training at scale is in
  production (C8.1).
- **L5** ([report](verification/l5-paperwright.md#the-reviewers-major-concerns)): survives with
  corrections, resolved, not re-reviewed. The reviewer found the pool's multiples inconsistent; they
  are reconciled as above, each counting one untraced chip as one H100e and naming its floor, with
  only the bound's multiple a point. The floor is stated as a bound at full utilisation and the FP8
  peak.
- **L6** ([M7](verification/l6-fresh-review.md#major)): fails as a candidate. (a) cannot fail, being
  a sum, the ground on which (b) was cut; (c) rests on an assumed pool with a spread we chose; the
  crossing years are trend extrapolations; and E8 computes rather than tests. Accepted: C8 is an
  application with calculations, and the pool's multiple is given as a point at an assumed pool.

Standing: [an application with calculations](04-claims.md#c8-the-aggregate-footprint-floor-a-margin-per-channel-and-the-untraced-pool)
(L6), with (b) cut and no experimental support: E8 computes on ledger inputs, and E27 tests the
closing of the pool that (d) calls for, not C8's own parts.

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| C8.1 | Serious | E8; formal part | Fixed: E8, the model and `c8_floor.py` give the bound at FP8 and full utilisation, [800 H100e](numbers.md#e8-floor-1e26-pause-bound). |
| C8.2 | Serious | Claims writer; E8 | Conceded: (b) is cut, and E8 labels its distributed margins definitional, not evidence. |
| C8.3 | Serious | E8; claims writer | Fixed: the statement calls T an assumption a racing party need not share, and E8 adds a chip-time floor free of T, [1,600 H100e-years](numbers.md#e8-chip-years-1e26-bound). |
| C8.4 | Minor | Claims writer | Fixed in the statement: only chip accounting sees the aggregate of the channels modelled, and traffic and purchases are named as unmodelled aggregate signatures. |
| C8.5 | Minor | E8; formal part | Fixed: E8's bound uses full utilisation, as the formal file's does, and the statement calls the pool an assumption. |

## C9. The height-clocked licence

- **L1** ([report](verification/l1-prior-art-c7-c12.md#c9)): prior work, part by part. The assembly
  for chip licences was not found, so it is an application, claimed as engineering. [the second search](verification/l1-searches-2.md#summary)
  found prior work for the offline header check itself: an open-source signer verifies chaining,
  proof of work and retargets from a checkpoint on a microcontroller and uses the height for
  deadlines [@vls2026signer], and its project measured a block-rate alarm's false alarms on Bitcoin's
  record since 2016 [@vls2021blockgap]; time from block headers on offline constrained devices goes
  back to a 2019 super-light client [@letz2019blockquick]. C9's refuter, a design that already checks headers offline,
  fires in part: the planned prototype would port a known check to a smaller, harder device, not do
  it first, and none on a secure element was found. E25 is not a replication, though its rate-floor
  result repeats a known kind of measurement. Not found: the check on a certified secure element, a
  licence expiring at a height, the powered-time budget set on the record and tested out of sample,
  the minimum-work refusals, and forged forks priced under both rules; those parts of E25 stand.
- **L2** ([formal file](05-formal.md#c9-the-height-clocked-licence)): P1 and P3 proved under stated
  assumptions. P2 was false under the old rule; corrected, it is the powered-time counter's property,
  not the height clock's. The most-work chain counts (rule W), forged forks are priced under it
  (Lemma 9.2), and P4 needs a party trusted for availability. `c9_clock.py` passes on each.
- **L3** (E25): mixed: it supports P2 and is against the rate floor as designed. A verifier checked
  Bitcoin's real chain of [977,000 headers](numbers.md#e25-headers). P2 holds, and it is the counter's.
  A floor that never stops a compliant chip grants at least the longest honest span, so the best rule
  on the record is a powered-time budget of [1.099](numbers.md#e25-budget-least) times the nominal
  licence time, with a margin, plus the height expiry; a finite floor only adds false stops,
  [17.1%](numbers.md#e25-falsestop-check) of compliant chips at the formal check's settings. Counting
  any valid header's height, a forged fork costing at most
  [50 days](numbers.md#e25-forge-licence-days) of the network's hash rate ends every reachable licence.
  Withheld log leaves are asserted in the harness, not measured, and no hardware prototype exists.
- **L4** ([report](verification/l4-red-team.md#c9)): survives with corrections. One secure element
  carrying every chip (C9.4) is now answered with its hole stated: a holder that breaks its own chips
  runs on forged renewals until inspection or metering finds it.
- **L5** ([report](verification/l5-paperwright.md#the-reviewers-major-concerns)): survives with
  corrections, resolved, not re-reviewed. The log's guarantee is conditional on an honest hash
  majority, a premise a state that commands or coerces miners could break and the protocol does not
  defend; whether anchoring beats a log cosigned by rival operators is unanalysed. Physical access
  has broken current server CPUs' trusted execution, so touched chips are assumed breakable. The
  height clock in trusted hardware is credited to Mouallem et al. and each flexHEG part to its own
  report. E25's false-stop rate, [6.3%](numbers.md#e25-oos-2021), is given for lapse by default,
  whose hold-up is not analysed.
- **L6** ([table](verification/l6-fresh-review.md#each-claim-the-papers-standing-and-this-reviews)):
  survives; it agrees with the standing, and calls E25 on the real header chain the strongest
  empirical check in the work.

Standing: [an application of prior work](04-claims.md#c9-the-height-clocked-licence-valid-only-once-logged),
claimed as engineering, with the rate floor dominated.

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| C9.1 | Serious | Formal part | Fixed: the formal file, Part II and the statement give P2 to the powered-time counter and the height clock only an expiry for chips online; E25 confirms it on the real record. |
| C9.2 | Serious | Formal part | Fixed: the formal file (Lemma 9.2), the statement and Part II count the most-work chain; E25 prices the other rule as a cheap off switch, a day early at most [13.1 hours](numbers.md#e25-forge-day-hours) of the network's hash rate. |
| C9.3 | Serious | Formal part; protocol writer | Fixed in design: the log runs as replicas under rival operators, a licence counting only with t signatures (Proposition 9.4); the trust is spread, not removed, E25 asserts rather than measures a withheld leaf, and the replicas are prior work, as [the second level 1 search](verification/l1-searches-2.md#summary) found: a data availability committee, witness cosigning and distinct log operators [@starkex-dac; @syta2016cosi; @chrome-ct-policy]; only drawing the holders from rival blocs is ours, an application. |
| C9.4 | Serious | Claims writer; protocol writer | Answered, with the hole stated: [Part II](06-protocol.md#when-a-trusted-party-fails) tables the kinds of break on record (per chip with physical access, a class break in software, a flaw in fixed hardware, keys compelled by the maker's host state), what bounds each (work per chip, re-keying, makers' diversity, per-chip keys never exported), and the fallback on inspection, metering and re-execution, which do not rest on the element. Left unbounded, and stated as item 8 of [where the promise is not kept](06-protocol.md#where-the-promise-is-not-kept): a holder that breaks its own chips by a method no one else knows runs on forged renewals until inspection or metering finds it, and then faces judgement, not lapse. No design found answers it. |
| C9.5 | Minor | Formal part; E25 | Answered: on real block intervals the formal check's settings stop [17.1%](numbers.md#e25-falsestop-check) of compliant chips, the floor is dominated by a powered-time budget, and Part II drops it. |

## C10. Superintelligence at matched budget

- **L1** ([report](verification/l1-prior-art-c7-c12.md#c10)): extends prior work. A crossover budget
  between AI and human performance is prior work in two forms; time and money matched together against
  a named organisation, the alpha fraction over decisive clusters and the censored t* remain.
- **L2** ([formal file](05-formal.md#c10-superintelligence-at-matched-budget-what-is-empirical)): a
  definition needs no proof; t* is made well defined as the largest tested crossing. After E21,
  (c) is testable only on a battery whose ceiling and top budget the systems do not reach: a censored
  t* cannot show that t* rises without saturating, since what saturates is the battery.
- **L3** (E1): [5 clusters](numbers.md#e1-clusters-baselined) have some human comparison in public
  data and [3 clusters](numbers.md#e1-clusters-verdict) a bar a model wins or loses. None is an
  organisation at matched budget, so (b) cannot be tested on public data.
- **L3** (E21, its public part): (b) untested, and (c) downgraded. No battery compares with an
  organisation; of [3 clusters](numbers.md#e21-clusters) with a public human comparison, t* has an
  interval in [2 clusters](numbers.md#e21-clusters-tstar). On MLE-bench the best entry beats the
  median entrant in [71.1%](numbers.md#e21-mle-median-best) of competitions and the gold threshold
  in [25.8%](numbers.md#e21-mle-gold-best), so the verdict flips in
  [45.3%](numbers.md#e21-mle-flip-best), just the difference of the two: it depends on the rank
  named, could not have failed to appear, and does not test (b) (L6). t* rises with release date, a
  rank correlation of [0.57](numbers.md#e21-rebench-rho) on RE-Bench and
  [0.91](numbers.md#e21-cyber-rho) on Cybench, but it stops at each battery's ceiling: on RE-Bench
  the best model is at the score's cap in every environment at
  [32 h](numbers.md#cog-rebench-budget-long) in [99.4%](numbers.md#e21-rebench-cap-32h) of
  resamples, so its t* is censored above [32.0 h](numbers.md#e21-rebench-tstar-best), and on Cybench
  t* cannot be measured above [24.9 h](numbers.md#e21-cyber-ceiling-h). So (c) holds only while a
  battery's baselines last. E21's live part, with teams, is blocked.
- **L3** (E2): tests neither (b) nor (c). METR's time horizons compare an agent with one person's time
  on single tasks, not with an organisation at matched budget, so E2 is not t*. It meets the same
  ceiling: the latest model's 50% horizon, [1,045 min](numbers.md#e2-latest-p50), already lies above
  [8 h](numbers.md#cog-th11-long-threshold), beyond which only
  [5](numbers.md#cog-th11-long-baselined) of [31 tasks](numbers.md#cog-th11-long-tasks) in METR's
  suite have a human baseline.
- **L4** ([report](verification/l4-red-team.md#c10)): survives as a definition only. The endpoint
  cannot warn (C10.1).
- **L5** ([report](verification/l5-paperwright.md#the-reviewers-major-concerns)): survives with
  corrections, resolved, not re-reviewed. D1's alpha, O_k, t_k and psi_k are left to agreement, and
  how far C* moves with each is unmeasured, so D1 is operational in form, not yet in use. E21 names
  the system and the runs it scores, a selection biased up. A cyber-decisive system below D1,
  outside the protocol yet placed to attack its verification layer, is stated as a gap.
- **L6** ([m3](verification/l6-fresh-review.md#minor)): survives with corrections. It agrees with
  the standing, and reads E21's flips as the verdict depending on the rank named, not as (b)'s
  refuter met. Accepted, checked against E21's code: the flip share is the median share minus the
  gold share, both rank thresholds, so (b) is untested, not against.

Standing: [downgraded to a definition](04-claims.md#c10-superintelligence-against-an-institution-at-matched-time-and-budget-and-the-crossover-budget),
with (c) narrowed to "while the battery's baselines last" and "without saturating" withdrawn.

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| C10.1 | Serious | Claims writer | Conceded: C10 is claimed as a definition only, and the protocol acts on the line before it. |
| C10.2 | Serious for the sentence; minor for the conclusion | E1 | Fixed: E1 counts by a search of the archive's columns, [5 clusters](numbers.md#e1-clusters-baselined) with any human comparison and [3 clusters](numbers.md#e1-clusters-verdict) with a won-or-lost bar. |
| C10.3 | Minor | Claims writer | Fixed in the statement: the verdict is stated under both matches, and the grid of budgets is fixed in advance. |
| C10.4 | Minor | Claims writer | Conceded in C10(a): D1 is not the first dangerous system. A system decisive in AI research is acted on once its outputs feed a covered system's training, code or compute allocation, through F3's closure clause, the line and Part II's closed-loop gate; one decisive in any other single cluster, cyber operations included, is outside this protocol, which Part II states as item 7 of [where the promise is not kept](06-protocol.md#where-the-promise-is-not-kept). |
| C10.5 | Minor | Claims writer; E21 | Answered: E21's public part has run, leaving (b) untested (L6) and (c) downgraded to a battery's life; the live part is blocked. |

## C11. Closure by input

- **L1** ([report](verification/l1-prior-art-c7-c12.md#c11)): extends prior work, narrowly. The
  combination rule is the task-based automation model, and the narrow-optimiser rule is A Narrow Path's
  ban recast as a count. Two 2026 works found but not opened could decompose closure by input.
  [The second search](verification/l1-searches-2.md#summary) found them: a workshop paper, read only
  in its abstract [@burtsev2026ecosystems] and in the long version of its model, read in full
  [@burtsev2026criticality], and an essay on compute bottlenecks [@benson2026constantcompute]. Neither
  decomposes closure by input, nor does a third 2026 model of AI in research it opened
  [@jones2026aird], so the verdict stands: extends prior work, narrowly.
- **L2** ([formal file](05-formal.md#c11-closure-by-input-the-combination-rule)): corrected: for the
  loop gain, closures combine as a share-weighted mean, not a product. It flags that D6's closure and
  the closure in the common form are different quantities. (b) is empirical.
- **L3**: E4(d) and E4(e) have not run.
- **L4** ([report](verification/l4-red-team.md#c11)): survives as framing until E4(d). Under the safe
  bound the decomposition reduces to holding every input together, which is prior work (C11.3).
- **L5** ([report](verification/l5-paperwright.md#the-reviewers-major-concerns)): survives with
  corrections, resolved, not re-reviewed. L3's boundary is drawn by who makes the change, and L3
  rests on the developer's self-report among rivals, binding only declared loops. Where some
  evidence makes the inputs complements, the paper now says Whitfill and Wu's baseline model finds
  them substitutes. Closure is written chi, so e is only P2's energy per operation.
- **L6** ([table](verification/l6-fresh-review.md#each-claim-the-papers-standing-and-this-reviews)):
  survives; it agrees with the standing. Theorem 11.2 is right, and the test has not run.

Standing: [downgraded to framing](04-claims.md#c11-closure-judged-input-by-input-with-narrow-optimisers-inside-the-loop)
until E4(d) decides.

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| C11.1 | Serious | Claims writer | Fixed in the statement: seeded requests must be indistinguishable to whoever runs the pipeline; this is untested, and Part II lists it as a remaining failure. |
| C11.2 | Serious | Claims writer | Conceded: whether D6's share of ungated increments can stand for the elasticity is now part of what C11 must show by experiment. |
| C11.3 | Serious | Claims writer; protocol writer | Conceded: C11 is framing until E4(d), and Part II says closure by input changes no rule until then. |
| C11.4 | Serious | Claims writer; protocol writer | Fixed: the statement and Part II space gates by the agent's own work on horizon-length tasks, not by human hours. |
| C11.5 | Minor | Claims writer | Open: E4(e) has not run. |

## C12. The pathway ranking

- **L1** ([report](verification/l1-prior-art-c7-c12.md#c12)): extends prior work, as an application of
  acquisition path analysis; (b) is prior work. What remains is the ranking itself, a judgement.
  [The second search](verification/l1-searches-2.md#summary) gives the verdict as an application and a
  judgement. It could not open the book either, and read the author's own summary of the paths
  [@bostrom2014fiveways] and a section-by-section summary of chapters 2 and 14 [@grace2014srg3;
  @grace2014srg4; @grace2015srg27]. Chapter 2 orders technological routes by feasibility and declines
  an order of arrival, so the refuter does not fire; chapter 14, which judges which enablers to speed
  or slow by their effect on risk, is an older comparison of pathways by effect on risk, at the level
  of technologies, and the claims file now credits it. Confidence is moderate, since the chapters'
  own text was not read.
- **L2** ([formal file](05-formal.md#c12-the-ranking-what-can-be-proved)): a judgement, not a theorem;
  necessity within a horizon follows from the runaway condition.
- **L3**: mixed. E26 cannot tell from the record whether discovery rises with footprint, so the tie
  at the top stays a judgement. E5 keeps undeclared compute's discovery rate far from the memo's placeholder, but
  that refuter needed a [12.8](numbers.md#e5-memo-over-hazard)-fold error to fire. AI-credited
  records are [1.1%](numbers.md#e4-ai-share) of the speedrun's log speedup. E1 leaves compute's
  share of capability growth on Epoch's index unidentified, from
  [18%](numbers.md#e1-compute-share-subset-min) to [63%](numbers.md#e1-compute-share-subset-max)
  across samples; that is a share of capability growth, not compute's share of research input, which
  E9 finds no data identifies. In E11 no pathway's gate, cut alone, issues the certificate with
  honest bounds ([0 pathways](numbers.md#e11-pathways-alone-honest) do); the sets that issue it join
  several pathways' gates, which fits a top the evidence does not order. E9's one frontier case
  gives a gain at fixed compute of [0.29](numbers.md#e9-openai-k-fixed) but r of
  [0.89](numbers.md#e9-openai-r), near 1; with the share of research input unidentified it does not
  move the rank. E18, which the claims file counts for C12, finds that the cap leaks in jumps; the
  pair count is unchanged. E2 measures the clock long-horizon autonomy is recast as, the frontier
  50% horizon doubling every [129 days](numbers.md#e2-doubling-p50), and contradicts no Pareto pair,
  since a horizon says how long a task an agent completes, not how close it brings a holding to the
  line.
- **L4** ([report](verification/l4-red-team.md#c12)): survives as a judgement. On L4's three
  criteria [9](numbers.md#claim-c12-pareto-three) of [21](numbers.md#claim-c12-pairs) pairs were fixed,
  none at the top (C12.1); recounted on two criteria, it is
  [12](numbers.md#claim-c12-pareto-two), none ordering the first three places.
- **L5** ([report](verification/l5-paperwright.md#the-reviewers-major-concerns)): survives with
  corrections, resolved, not re-reviewed. The order is a partial order: the
  [9](numbers.md#path-pareto-ours) Pareto-ordered pairs are listed and nothing past them is fixed,
  the ranks labelled a judgement with their rule stated (effect first, then visibility). Whether
  self-improvement is necessary is a judgement on indirect evidence, Ho et al.'s compute share and
  E1's measuring different outcomes.
- **L6** ([M8](verification/l6-fresh-review.md#major)): fails as an order fixed in part by evidence.
  The grades are ledger inputs with basis "assumption", so no pair is fixed by evidence; six of the
  twelve pairs rest on one grade, long-horizon autonomy's effect of 0; and theft of weights, which
  may rank first for a state [@nevo2024securing], is not ranked. Accepted: the pairs are
  Pareto-ordered under our grades, the order covers the routes assessed, and C12 is downgraded to a
  judgement. Theft of weights is since ranked fourth, making eight routes and
  [28](numbers.md#path-pairs) pairs, of which our grades order [9](numbers.md#path-pareto-ours). L6's
  test has run: three graders, blind to our grades and order, graded all eight
  ([grader 1](verification/c12-blind-grade-1.md), [grader 2](verification/c12-blind-grade-2.md),
  [grader 3](verification/c12-blind-grade-3.md)). Their grades order
  [10](numbers.md#path-pareto-g1), [10](numbers.md#path-pareto-g2) and
  [5](numbers.md#path-pareto-g3) pairs; no reader reverses another's pair
  ([0](numbers.md#path-pareto-reversed)), and [3](numbers.md#path-pareto-consensus) pairs hold for
  every reader, ours included. Of the pairs either side orders, a grader and we agree on
  [0.34](numbers.md#path-blind-agree-ours) on average and two graders on
  [0.40](numbers.md#path-blind-agree-graders), which is not well. The graders are AI helpers of the
  model family whose helpers wrote our grades, and graded from our survey notes, so their agreement
  overstates what independent graders would show. L6 also found that the tie at the top turns on
  detection not rising with a breakout's intensity (M9), which E26 could not decide.

Standing: [downgraded to a judgement](04-claims.md#c12-the-pathways-ranked-by-their-effect-on-the-line)
(L6). Its label stays an application of prior work; [9](numbers.md#path-pareto-ours) of
[28](numbers.md#path-pairs) pairs are Pareto-ordered under our grades, which are judgements; the
blind grades reverse none, and differ on which pairs the grades fix.

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| C12.1 | Serious | Claims writer | Fixed: the statement and the pathways chapter claim only the Pareto-ordered pairs, [12](numbers.md#claim-c12-pareto-two) of [21](numbers.md#claim-c12-pairs) on two criteria, from grades kept as inputs so a different reading reruns the count. L6 found the grades themselves judgements, so the pairs are Pareto-ordered under our grades, not fixed by evidence (M8); with theft of weights ranked, the count is [9](numbers.md#path-pareto-ours) of [28](numbers.md#path-pairs). |
| C12.2 | Serious | Claims writer | Fixed: the cost of a limit sets the response, not the rank, and the pairs are recounted on effect and visibility alone. |
| C12.3 | Serious | Claims writer | Conceded: the statement says the tie at the top joins an effect on T_r with an effect on T_b on no common scale. |
| C12.4 | Minor | Claims writer | Conceded: the results say the refuter needed a [12.8](numbers.md#e5-memo-over-hazard)-fold error to fire. |
| C12.5 | Minor | Claims writer; protocol writer | Fixed: the claim and Part II cite E1's range across samples, [18%](numbers.md#e1-compute-share-subset-min) to [63%](numbers.md#e1-compute-share-subset-max), as unsettled. That range is compute's share of capability growth on Epoch's index, not its share of research input. |
| C12.6 | Minor | Claims writer | Conceded: C12(b) moved to prior work, and necessity cannot be shown before D1 exists. |

## The protocol

The red team made nine attacks on [Part II](06-protocol.md#what-the-protocol-must-do) itself
([the report](verification/l4-red-team.md#the-protocol)). Their resolutions, as Part II now reads:

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| P1 | Fatal for the second footing as stated | Protocol writer | Fixed in part: licences now [lapse unless renewed on evidence](06-protocol.md#lapse-by-default-and-its-price), so a failed check or withheld signature stops a chip within one period by design; a licensor's judgement still takes a decision time no record measures, and the price is hold-up. |
| P2 | Serious | Protocol writer | Fixed: the section now says the design trusts at least three parties, and [a table](06-protocol.md#verification-and-whom-it-trusts) lists each trusted party with what a breach breaks. |
| P3 | Serious | Protocol writer | Conceded: [Part II](06-protocol.md#undeclared-compute-and-secret-programmes) says nothing in it closes the pool today and lists steps to shrink it; open. An earlier version of this record, and Part II's first footing, expected E22 to test those steps. That premise was wrong: E22 bounds supply from above and cannot show the pool closing. E27 has since tested closure on historical cases and finds that no rate the record shows closes it ([under C8](#c8-the-footprint-floor)); how far those cases stand in for chips is not measured. The red-team report stays as written; its P3 names no experiment. |
| P4 | Serious | Protocol writer | Conceded: Part II declares the line unmet until the pool closes and classifies on declared paths as an interim rule, which it says is no prevention guarantee. |
| P5 | Serious | Protocol writer | Conceded: the trust table names one secure element behind licences, attestation, location and the counter, with evaluators' enclaves on the same hardware; only inspection and re-execution do not rest on it. |
| P6 | Minor | Protocol writer | Conceded: Part II now has no loop-gain trigger; the rule is the prior-work ban until E4(b) finds one. |
| P7 | Minor | Protocol writer | Fixed: the cost of L2 now reads low for makers and high for host states, which have reversed such rules within months. |
| P8 | Minor | Protocol writer | Fixed: every number in Part II is a ledger link, and `python3 tools/check.py` reports that each shows the model's value. |
| P9 | Serious | Protocol writer | Conceded: [Part II](06-protocol.md#where-it-fails) says it offers a major power with its own chip chain deterrence only, so it prevents breakouts by the parties least able to make them; open. |

Attacks on claims that the red team aimed at Part II's text, and how Part II now reads:

| Attack | Severity | Owner | Resolution |
|---|---|---|---|
| C1.2 | Serious | Protocol writer | Conceded: Part II declares the line unmet while the pool is open. |
| C1.3 | Serious | Protocol writer | Fixed: every table is conditional on the agreed C*, and [the margin](06-protocol.md#the-margin) is stated not to cover it. |
| C1.5 | Fatal for C1(c) | Protocol writer | Fixed in part: lapse by default replaces the deadlock rule, and [the illustrative T_r](06-protocol.md#response-time) of [1.0 years](numbers.md#prot-tr-declared) is limited to violations the renewal rule checks mechanically; judgement adds an unmeasured decision time. |
| C1.7 | Serious | Protocol writer | Conceded: the margin is stated not to cover error a party makes on purpose. |
| C2.3 | Serious | Protocol writer | Conceded: [the tables](06-protocol.md#breakout-time-read-from-tables-agreed-in-advance) name their population and take the fast end, but gains a party does not declare are unsized, so a tabulated T_b is an upper bound for a party that hides them. |
| C2.6 | Serious for Part II | Protocol writer | Fixed: placement by compute adds E1's [2.8 OOM](numbers.md#e1-gpqa-overlap-oom) overlap, and the fallback is still called weak. |
| C3.1 | Serious | Protocol writer | Fixed: Part II gives the declared path [39.0 days](numbers.md#e5-td-declared-days), resting on chip sampling, with metering's day counted once. |
| C3.3 | Serious | Protocol writer | Fixed: cloud and distillation have no T_d, and Part II says the Weibull fit finds less than the constant rate in the short windows a breakout needs. |
| C3.7 | Serious | Protocol writer | Fixed in the text: [the path table](06-protocol.md#channels-trust-anchors-and-the-evaders-best-path) lists open weights, stolen weights and training on one path to finish on another; none is modelled. |
| C4.1 | Serious | Protocol writer | Fixed: [Part II](06-protocol.md#the-loop-gain-trigger-and-why-it-fails) reports that E4 found the trigger fails, drops it, and keeps the prior-work ban. |
| C4.3 | Serious | Protocol writer | Fixed: Part II says the two-set remedy fails at calibrated noise. |
| C5.5 | Serious for Part II | Protocol writer | Fixed: as C2.6. |
| C6.3 | Serious | Protocol writer | Fixed: [the edges section](06-protocol.md#the-edges-between-loops) says the certificate omits weight theft and espionage. |
| C7.3 | Serious | Protocol writer | Fixed: [the coalition share](06-protocol.md#the-coalition-share-derived-from-the-response-time) is written as a function of the budget, reaching 1 at a budget of [0.26](numbers.md#prot-coalition-budget-unity) times the published one at fixed algorithms. |
| C7.4 | Serious | Protocol writer | Fixed: the covert path has no share until a response is drilled. |
| C9.3 | Serious | Protocol writer | Fixed in design: log replicas under rival operators, prior work as the second level 1 search found [@starkex-dac; @syta2016cosi; @chrome-ct-policy]. |
| C11.3 | Serious | Protocol writer | Conceded: closure by input changes no rule until E4(d). |
| C11.4 | Serious | Protocol writer | Fixed: [gates](06-protocol.md#l3-closed-research-loops-without-human-gates) count the agent's completed horizon-length tasks, not hours. |
| C12.5 | Minor | Protocol writer | Fixed: Part II cites E1's range across samples beside the frontier figure, as compute's share of capability growth. |

## Found since the red team

These findings came from the experiments and proofs that ran after level 4. None is an attack, and
none is a claim; each changed a claim, Part I, Part II or an experiment's own result.

- **Drift during a run (Corollary 1.6a, found by E6).** A line computed at launch speed, with
  algorithms fixed when a run starts, does not cover a run that absorbs drift as it goes. It must rise
  by a factor of [3.2](numbers.md#formal-inrun-line-factor) at the central drift rate and
  [10.6](numbers.md#formal-inrun-line-factor-high) at the high end, both upper bounds, at the
  protocol's margin and declared T_r ([formal file](05-formal.md#c1-the-line-per-path)). It enters C1's
  statement, C7's share (Proposition 7.1) and Part II's tables.
- **Repeated play (after Theorem 7.2).** Condition (ii) survives whether caught members are re-admitted
  or expelled; under re-admission, condition (i) needs a reward up to 1/beta times the one-shot one,
  rising towards the whole prize as the discount factor nears 1
  ([formal file](05-formal.md#c7-the-coalition-share)). Discount factors and membership values are
  measured for no party.
- **Compliance-only disclosure is cut (E6).** Revealing only that each party is below the line gave a
  higher disaster risk than no information in [100%](numbers.md#e6-o2-compliance-over-none) of
  [72 cells](numbers.md#e6-o2-cells) of race models, and than private information in
  [100%](numbers.md#e6-o2-compliance-over-private). The candidate is cut in
  [O2](015-organisational.md#o2-race-dynamics) and in
  [Part II](06-protocol.md#sealed-declarations-and-licences-valid-only-once-logged), which now
  discloses no more than the regime needs. The cells are an illustrative grid of our choosing, its
  ranges now ledger inputs, so the finding is structural to the rebuilt race models, not evidence
  about real parties (L5).
- **Compute's share of research input is not identified (E9).** No data identifies it, and Part I's
  loop gains of [0.63](numbers.md#dyn-r-lm-corrected) and [1.07](numbers.md#dyn-r-lm-hi-corrected)
  leave compute's own growth out. Counting it, the language-model gain at fixed compute at a share of
  [0.67](numbers.md#dyn-research-compute-share) is [0.25](numbers.md#e9-lm-k-fixed)
  ([0.42](numbers.md#e9-lm-k-fixed-hi) at the 95th percentile), above 1 only for shares below about
  [0.26](numbers.md#e9-lm-share-crit). This bears on C4, C6(c), D2 and the dynamical chapter's values.
- **The rate floor is dominated (E25).** On Bitcoin's real record a powered-time budget at the longest
  honest span, with a margin, does everything a floor that never stops a compliant chip does, and any
  finite floor adds only false stops. Part II drops the floor.
- **Signed couplings (E11).** For couplings that can be negative, rho(K) is not the runaway condition:
  a signed variant of the real software and compute block, with rho(K) of
  [1.25](numbers.md#e11-signed-rho), grows only logarithmically. The formal file now certifies
  through K+ ([formal file](05-formal.md#c6-the-coupled-gain-certificate-and-the-runaway-condition)).
- **The margin covers estimation error only (phi, from E22).** m does not cover phi, the fall in T_b
  before the next check. E22's supply envelope held for all
  [19 observations](numbers.md#e22-observations) it was tested on, the tightest by a factor of
  [1.97](numbers.md#e22-min-margin), and bounds the fleet's supply part of phi at
  [1.65](numbers.md#e22-phi-member-quarter) a quarter and [2.5](numbers.md#e22-phi-member-year) a
  year; drift between checks at the central rate raises phi to [2.1](numbers.md#prot-phi-quarter) and
  [6.8](numbers.md#prot-phi-year). Checked at each renewal, a declared path must show
  [4.2 years](numbers.md#prot-line-declared-phi-quarter)
  ([13.4 years](numbers.md#prot-line-declared-inrun-phi-quarter) computed at launch speed); checked
  yearly, [13.7 years](numbers.md#prot-line-declared-phi-year)
  ([the response time](06-protocol.md#response-time)). A party that buys more than its share of new
  chips has a larger phi. It enters C1, C7's share and Part II.
- **The cap leaks in jumps (E18, against Corollary 2.3).** Corollary 2.3 assumes drift closes a cap's
  headroom at a constant rate. In E18's backtest a then-frontier record waited up to
  [1.52 years](numbers.md#e18-bt-h0-hi) for a model at or below its compute to match it, and the
  catch-ups imply yearly rates from [1.91](numbers.md#e18-bt-gamma-lo) to
  [1,125](numbers.md#e18-bt-gamma-hi). The proof stands as arithmetic on the constant-rate model; the
  model is what fails. A leak time from it is an average over jumps, and a cap's line needs the
  largest jump that can arrive within m T_r, not the mean rate
  ([formal file](05-formal.md#c2-breakout-time-is-monotone-in-its-inputs)).
- **Batteries saturate before t* can be seen to stop (E21).** On RE-Bench the largest ratio any agent
  can reach at 32 hours is [1.006](numbers.md#e21-rebench-ceiling-32h), and the best model reaches the
  cap in every environment in [99.4%](numbers.md#e21-rebench-cap-32h) of resamples; on Cybench t*
  cannot be measured above [24.9 h](numbers.md#e21-cyber-ceiling-h). A censored t* cannot show that t*
  rises without saturating, since what saturates is the battery. The formal file makes C10(c)
  testable only on a battery whose ceiling and top budget the systems do not reach, extended faster
  than they saturate it
  ([formal file](05-formal.md#c10-superintelligence-at-matched-budget-what-is-empirical)).
- **The durability ranking cannot be decided (E23).** [9 stages](numbers.md#e23-stages) of the chip
  supply chain, ranked by a rule fixed on data public at the end of 2022, match the erosion found from
  2023 to November 2026 at r_s [0.28](numbers.md#e23-rho), one-sided p [0.23](numbers.md#e23-p). The
  smallest r_s the test could call significant with these stages is
  [0.59](numbers.md#e23-rho-critical), and its power was [0.16](numbers.md#e23-power-here) even if the
  observed r_s were true. A rank test would need [85 stages](numbers.md#e23-n-needed); the 2022
  dataset lists [79 inputs](numbers.md#e23-eto-inputs-2022), nested and correlated, so fewer
  independent stages than that. No version of the test can decide, and ranking stages by durability
  stays unclaimed ([O3](015-organisational.md#o3-chokepoints)).
- **Every published estimate E9 recomputed reproduces (E9, checked independently).** All
  [12](numbers.md#e9-reproduced) of the [12](numbers.md#e9-recomputed) published estimates E9
  recomputed on their authors' own inputs reproduce. The twelfth, the growth of OpenAI's compute in
  Ho and Whitfill's appendix [@ho2025experiments], first failed because E9 had pinned the authors'
  revision of their compute file, made later the same day as the essay's number. On the file as
  first published it gives [1.31 per year](numbers.md#e9-openai-gk-first), as
  [an independent check](verification/check-reproductions.md#verdicts) by a helper who wrote neither
  experiment also found. E9 records the revision, [1.43 per year](numbers.md#e9-openai-gk), and its
  downstream estimates use the revised file. On either file r at OpenAI stays below one,
  [0.95](numbers.md#e9-openai-r-first) on the first and [0.89](numbers.md#e9-openai-r) on the revised,
  as does the loop gain at fixed compute, [0.31](numbers.md#e9-openai-k-fixed-first) and
  [0.29](numbers.md#e9-openai-k-fixed), so nothing in E9 that rests only on that changes. The size of
  the authors' own revision within a day is the uncertainty to carry in E9's OpenAI figures.

## Level 6

A referee who had not seen the work read the flattened paper in full, checked its statements against
the research files, the ledger, the experiments and the formal checks, and only then opened this
record ([the report](verification/l6-fresh-review.md#verdict)). Its verdict is revise (major), with
nothing fatal: no proof it followed fails, no experiment contradicts the paper's own conclusion, and
the paper never claims the protocol works. It reran the formal checks, and all thirteen then
written pass; a fourteenth, with Propositions 1.10 and 1.11, was added after it, and all fourteen
pass now. It
disagreed with the earlier levels on C1(b), C3's merging rule, C5, C8, C12 and E5's bounds, and
raised M2, M3, M4, M9 and m1 to m3, which no level had
([its comparison](verification/l6-fresh-review.md#where-this-review-disagrees-with-the-earlier-levels)).
Each finding was checked against its source or the code before acting. None was rejected, and every
change of standing it asked for was made in the claims file and this record.

The rows record the research files, then the paper. After L6 all eighteen files in `paper/` were
rebuilt from the research files, at about three-fifths of their former length, with each claim's
standing stated once, in Part III's record. Each finding was then checked against `paper/` itself,
passage by passage: every one is fixed there but part of m9, since the paper does not cite Harack et
al., and m13 in part, since the paper is shorter but not half its length.

| Finding | Severity | Owner | Resolution |
|---|---|---|---|
| M1 | Major | Part I; protocol writer; claims writer | Fixed: D4, P4, O4, the pathways chapter, Part II and the claims file give E5's undeclared T_d as central estimates under a transfer from weapons programmes, not bounds or measurements, with the Weibull fit's [24 years](numbers.md#e5-td-weibull-years) beside the constant rate's [32 years](numbers.md#e5-td-hist-years). D4 and Part II give the site's spread, [0 years](numbers.md#e5-td-site-now-years-lo) to [43 years](numbers.md#e5-td-site-now-years-hi), and [0.0 years](numbers.md#e5-td-site-satopt-years) with satellites working as in the one sample, a chance E5 draws with no source. In the paper: the introduction, D4, O4, the pathways chapter, Part II's line and the experiments chapter, which gives the site's spread. |
| M2 | Major | Protocol writer; Part I | Fixed in D4, Part II and the claims file: the [5%](numbers.md#def-prevent-beta) tolerance is this work's choice, not Gan's calibration, Gan's parties consent to at most [0.056/month](numbers.md#prot-gan-consent-rate) of monitoring, and prevention at that tolerance needs [4.5](numbers.md#prot-gan-prevent-over-consent) times that, so Part II calls prevention near the line a design choice the only calibrated model does not support. In the paper: D4, Part II's margin and its account of what useful AI keeps. |
| M3 | Major | Protocol writer | Fixed in Part II: its summary and [where the promise is not kept](06-protocol.md#where-the-promise-is-not-kept) say the line is evaluable today only on the declared path, with illustrative inputs, and that every party able to rent compute or query a stronger model fails it through cloud and distillation, as through the pool. D4 says the pool puts every party inside the line and that cloud and distillation are missed with certainty. In the paper: the introduction, D4, Part II's line, where the promise is not kept, the limitations and the conclusion. At L5 both verdicts were made conditional on the two conventions that produce them, the whole pool charged to every party and cloud and distillation given no detection, in the paper and the research files. |
| M4 | Major | Paper | Answered in the research files: D3 says T_b inherits all the uncertainty in C*, Part II that C* is a convention and every table conditional on it, and both that one OOM of C* moves T_b by [2.3 years](numbers.md#comp-years-per-oom-ho), more than the illustrative line of [2.0 years](numbers.md#prot-line-declared). In the paper: fixed in the introduction, which says the time axis moves the capability threshold into C* rather than removing it, and in D3, the computational perspective and the limitations. |
| M5 | Major | Claims writer; Part I; protocol writer | Fixed in the claims and novelty files, D4, Part I's opening and definitions table, and Part II's summary, margin section and table of what is ours: C1(b) is the partial-factor format of structural design (EN 1990) [@jrc2008eurocodes], and C3's merging rule the textbook bound on a union, with the common-cause practice of risk assessment [@mosleh1998nureg5485]; both are prior work, and C1 and C3 are applications only. Fréchet's 1935 paper could not be opened then; the second level 1 search has since opened it [@frechet1935bounds]. In the paper: D4, Part II's margin, the formal results, the record and Part II's list of what is ours; the introduction and the conclusion no longer list either as ours. |
| M6 | Major | Claims writer; Part I | Fixed in the claims and novelty files, D5 and Part I's opening and definitions table: C5 is an untested design, as C11 is framing, valid against non-adaptive hiding only and on the sampled population only; the closest prior work, [@hofstatter2025elicitationgame], is cited; and the population gap is stated at every capability level. In the paper: D5, which calls it an untested design, cites Hofstatter et al. and states the population gap at every level, and the record. |
| M7 | Major | Claims writer; Part I; protocol writer | Fixed in the claims and novelty files, P4, the pathways chapter and Part II: C8 and P4 are an application with calculations, E8 computes rather than tests, and the pool's multiple is a point at an assumed pool of [1,000,000 chips](numbers.md#phys-chips-unaccounted), the spread E8 draws around it our reading of "order of magnitude", not a sourced range; Part II's table gives the pool over the floor taken as a bound, [1,200](numbers.md#e8-pool-shrink-1e26-pause) times, as such a point. In the paper: P4 says E8 computes, not tests, and gives the pool's multiple as a point, as Part II's limit L2 and the experiments chapter give the shrink; no percentile range of the pool remains. |
| M8 | Major | Claims writer; Part I | Fixed in the claims and novelty files, the pathways chapter and the model's label: no part of the order is fixed by evidence; the pairs are Pareto-ordered under our grades, ledger inputs with basis "assumption", [12](numbers.md#claim-c12-pareto-two) of [21](numbers.md#claim-c12-pairs) then, six of them on long-horizon autonomy's grade of 0; theft of weights [@nevo2024securing] is since ranked fourth, and the count is [9](numbers.md#path-pareto-ours) of [28](numbers.md#path-pairs); and C12 is downgraded to a judgement. The test L6 proposes has run: three graders blind to our grades and order reverse [0](numbers.md#path-pareto-reversed) of each other's pairs and agree on [3](numbers.md#path-pareto-consensus) with us, but they are AI helpers of the model family that wrote our grades, so their agreement overstates what independent graders would show. In the paper: the pathways chapter and the record; Part II and the limitations name weight theft as a gap. |
| M9 | Major | Protocol writer; Part I; formal part | Fixed in the formal file's (A1.1), the pathways chapter, Part II and the claims file: the hazard is taken as independent of how fast or intensely a party breaks out, while a breakout's footprint grows with its speed, so its hazard may rise by an amount nothing measures. Every result resting on (A1.1) holds as stated only where it does not; where the hazard used is only a lower bound at the evader's intensity, the guarantees that a path is stopped hold as one-sided bounds, but a verdict that a path fails the line may not. Part II: the verdicts on unregistered chips survive on response alone, and the T_d figures for a fast covert run do not. E26 has since fitted the hazard against footprint on the record and could not identify the slope, so M9 stays open in substance. In the paper: D4, the pathways chapter, the formal results and the limitations. |
| m1 | Minor | Part I | Fixed: Part I's opening and Part II say catastrophe was certain in [9 groups](numbers.md#def-bd-uncertain-catastrophe) of [10 groups](numbers.md#def-bd-groups) and the threshold crossed in all ten; so does the paper, opening its definitions. |
| m2 | Minor | Part I; protocol writer; claims writer | Fixed in Part I, Part II, the claims file and this record: [25%](numbers.md#e24-halt-share-never) of in-treaty findings were not followed by a halt within what the sources cover, one of them censored, so the 95th percentile is not reached within follow-up; the fastest halt, [64 days](numbers.md#e24-halt-min-days), is set against the fastest exit, [31 days](numbers.md#e24-exit-min-days). In the paper: the introduction, which now sets the fastest halt against the fastest exit, D4, the experiments chapter, where the protocol fails and the limitations. |
| m3 | Minor | Claims writer; Part I | Fixed: C10's L3, D1 and the cognitive chapter report the flip as the verdict depending on the rank named, the median share [71.1%](numbers.md#e21-mle-median-best) minus the gold share [25.8%](numbers.md#e21-mle-gold-best), not (b)'s refuter; checked against E21's code, (b) is untested. In the paper: D1, the cognitive perspective and the experiments chapter. |
| m4 | Minor | Claims writer; Part I | Fixed in the claims file, D3, Part I's opening and the computational chapter: C2(c) cannot be tested on public data, its target having [0 days](numbers.md#e18-oc-evaluable-days) to test on, so it is untestable there, not cut by a backtest; E18's backtest is of a substitute. In the paper: D3, the computational perspective, the experiments chapter and the record. |
| m5 | Minor | Claims writer | Fixed as wording: the claims file and this record say the trigger fails at the only calibrated proxy, a human speedrun's record-to-record spread, and is untested at real round noise; D2 and Part II say E4 ran at the only noise calibrated on data. The standing does not move. In the paper: D2 and the experiments chapter. |
| m6 | Minor | Part I; formal part; protocol writer; claims writer | Fixed in Part I, the formal file, Part II, the claims file and this record: beta is the miss tolerance only, b the returns exponent, mu the detection rates, zeta the confidence errors, omega the certificate's threshold, xi_min the block-rate floor, r_s Spearman's correlation and P Proposition E.3's penalty; rho is the spectral radius and lambda the return to input. D1, as the cognitive chapter states it, gives the money budget as psi_k over N_d decisive clusters, and C10 follows. In the paper: fixed throughout, in D1, D2, the dynamical and organisational perspectives and the formal results. |
| m7 | Minor | Part I; claims writer | Fixed in D4 and the claims file: D4 keeps the brief's name but says it marks a position against the line, not a material property or a verdict on capability, and labels every party on today's inputs; in running text both say "inside the line". Part II uses the name only in links to D4. In the paper: fixed; the introduction and D4 keep the name as D4's, with the same caveat, and running text says "inside the line". |
| m8 | Minor | Claims writer | Fixed in this record and the claims file: each level's cell gives that level's verdict, and the standing, one label set, may sit below it, as C8's and C12's do, which the claims file says; D3's "a combination of prior work" is L1's relabelling, which C2's L1 cell names. In the paper: fixed; the introduction counts six applications and six downgraded claims, as this record does, and its record table uses this record's labels. |
| m9 | Minor | Claims writer; protocol writer; paper | Fixed in the research files: Part II cites Hendrycks, Schmidt and Wang [@hendrycks2025superintelligence], Wasil et al. [@wasil2024verification], Avenhaus and Canty [@avenhaus1996compliance], Bonneau, Clark and Goldfeder [@bonneau2015bitcoinbeacon] for the inspection beacon, and Downs, Rocke and Barsoom [@downs1996compliance]; the novelty file cites Avenhaus and Canty and Bonneau et al., the claims file Downs et al., and Harack et al. [@harack2025oxford] was already cited. Mixing rival blocs into the beacon is still unsearched. In the paper: Part II's verification chapter cites Wasil et al., Avenhaus and Canty and Bonneau et al., the last two also in its list of what is ours; D4, O2, where the protocol fails and the limitations cite Hendrycks et al.; what must hold and the limitations cite Downs et al. Open there: the paper does not cite Harack et al. |
| m10 | Minor | Part I; protocol writer | Fixed in P4 and in Part II's limit on undeclared compute (L2), which cite the classifier itself [@clymer2025datacenter] beside the reading of it by Koopmanschap and Barten, and in Part II's table of channels, which cites both for the [10 MW](numbers.md#phys-sat-reliable) line. In the paper: P4 and Part II's limit L2. |
| m11 | Minor | Part I | Fixed: P1 calls the copy count, [140,000,000](numbers.md#phys-flow-2025-copies), an upper bound that mixes two batch regimes. In the paper: P1. |
| m12 | Minor | Part I | Fixed: D6 says Theorem 11.2 treats closure as an elasticity while D6 defines it as a share of ungated increments, and that reading one as the other is for E4(d) to check. In the paper: D6. |
| m13 | Minor | Paper | Fixed in part: the paper was rebuilt with one record table and one standing statement per claim, both in Part III, and its introduction gives only the counts; it is about three-fifths of its former length, not half. |

## Open for the next levels

- **E6's finding on a published proposition: checked, except E6's public solver.** In E6, Emery-Xu,
  Park and Trager's Proposition 2 [@emeryxu2024uncertainty] fails as stated at their Figure 2
  parameters (mu [1.44](numbers.md#rec-ex-mu), enmity [0.9](numbers.md#rec-ex-eta)) in our
  reimplementation of their model, and holds in the limit: at every finite decisiveness tested a
  deviation to more safety gains, up to [0.017](numbers.md#e6-ex-prop2-br-gain-max). [An independent check](verification/check-reproductions.md#verdicts),
  by a helper who wrote neither experiment and wrote its solver from the paper alone before opening
  E6's code, confirms it: at the paper's parameters and at every other set it tried, the strategy is
  not a best response at any finite decisiveness tested, except where every type plays full safety,
  and it holds only in the limit. It found no error in E6's code, and the true private equilibrium's
  risks match E6's. Still open: E6's public solver was not checked independently, the equilibrium
  was found from one starting point and not shown unique, and the paper's published Online Appendix
  A could not be opened. O2 and Part II rest nothing on the proposition. At L5 the paper set this
  evidence out and narrowed its claim to these parameters; whether to tell the authors is the
  owner's.
- **Proofs with a stated gap.** Propositions 1.7 and 1.8 are not proved for a run whose speed rises
  with drift, and nothing yet bounds the number of attempts
  ([formal file](05-formal.md#what-the-proofs-do-not-establish)). Proposition 1.11, added after L6,
  shows why that matters: with progress kept, a party on the line wins within
  [8 attempts](numbers.md#formal-attempts-progress-kept) if each halt takes one licence period, and
  nothing verifies that progress is deleted. Bounded attempts are now a footing of
  [Part II](06-protocol.md#what-must-hold-for-the-protocol-to-stand) (L5).
- **Closure of the covert pool: tested by E27, failed at historical rates.** Whether registration
  at birth, a window with an amnesty, makers' records and contraband status can close it is the
  first footing of [Part II](06-protocol.md#what-must-hold-for-the-protocol-to-stand). E27, on
  [32 cases](numbers.md#e27-cases) of historical amnesties, registration windows, records and state
  declarations, finds that no rate the record shows closes it
  ([under C8](#c8-the-footprint-floor)): a window at the median share,
  [23%](numbers.md#e27-recovery-median), leaves the assumed pool
  [959](numbers.md#e27-pool-after-over-floor-bound) times the bound floor. Still open: how far those
  stocks stand in for chips is not measured, and the pool itself is not counted. Until it closes, no
  party meets the line.
- **What L6 says a reader still needs.** Graders of the pathway table from outside the model family
  that wrote our grades, since the blind graders came from it (C12); a detection rate for an
  AI-specific channel measured against a resourced red team, without which every T_d is a transfer;
  and the hazard as a function of a breakout's footprint (M9), which decides the covert-path verdicts
  and the tie at the top of C12, and which E26 could not identify from the record. Theft of weights
  is since ranked fourth (C12). Threats not addressed: a model that games the evaluations gates rest on, which
  is adaptive hiding, the case D5 excludes; collusion among log operators or licensors beyond the
  stated t of n; and a maker's host state compelling the secure element's keys. Assumptions stated
  nowhere: that effective compute is one scalar across training, inference, post-training and
  distillation, so one C* serves every path; that detection does not depend on a breakout's
  intensity; and that the parties agree on C* and the tables.
- **What L5 leaves open** ([the record of it](verification/l5-paperwright.md#left-for-the-owner)).
  The reviewer asked for three literatures the paper does not cite: international verification and
  licensing bodies, the economic cost of compute controls, and state-level attacks on proof-of-work;
  none has been searched. The paper now names as unanalysed the hold-up that lapse by default
  invites, a cyber-decisive system below D1 that could attack the verification layer, and a log that
  rests on an honest hash majority; and L3, the limit on closed research loops, rests on the
  developer's self-report among rivals. No source without a DOI, an arXiv ID or an ISBN was checked
  by the integrity desk, and most library sources only against their abstracts.
- **Attacks and findings still open**: C4.9 (C3.8 and C10.4 are now conceded in their statements,
  and C9.4 answered with its hole stated), besides those that wait on experiments (C2.8 on E15, C5.6 on E3, C11.5 on E4(e)); C4.9 and C2.8 also wait on the GPU (below).
  Of the L6 findings [the Level 6 table](#level-6) marks open, none is in the research files; in the
  rebuilt paper, Harack et al. is uncited (m9) and the paper is about three-fifths of its former
  length, not half (m13).

## What has not been done

- **L5 has run once and is resolved, not re-reviewed**
  ([its record](verification/l5-paperwright.md#verdict)). Every one of the desks' 330 notes has a
  decision, but no desk has read the revised paper; the grey literature, 129 of the 289 sources the
  paper cited, could not be checked; and five decisions are the owner's
  ([what is left](verification/l5-paperwright.md#left-for-the-owner)).
- **L6 has run once**, on the paper as it stood before its findings. The research files and the
  rebuilt paper carry the fixes, but for Harack et al. in the paper (m9) and its length (m13), and no
  second fresh reviewer has read the result, nor the paper as revised at L5.
- **The GPU is closed to this work.** The box's GPU compute device (/dev/kfd) belongs to root and the
  render group, and the account running the experiments is not in that group, so ROCm cannot run.
  E4(b), and with it C4.9, E10, E15 and the rest of the GPU phase wait on the owner; E3 has run only
  as a pilot on the CPU.
- **Experiments not yet run**, by claim:
  - C1: C2's remaining experiments for T_b's inputs; and a drilled measure of the licensors' decision time, which no experiment yet
    plans; without it (c) stays cut.
  - C2: E15 and E10 with its distillation uplift, which could reopen (b), and E4(b), all blocked on
    the GPU.
  - C3: E13, on the GPU and blocked; a footprint record rich enough to identify the slope E26 could
    not, and insider counts, which no experiment plans; nothing yet gives cloud or distillation a channel or measures an AI-specific channel against a
    resourced red team (L6).
  - C4: E4(b), which decides whether C4 reopens or is cut; blocked on the GPU.
  - C5: E3 at full scale; only its CPU pilot has run, which cannot test C5, while the GPU is closed.
  - C6: E11 again, with the diagonal from E9, the compute edge from E10 and a cross-party edge, which
    E6 could not identify; the economic elasticity has no source.
  - C7: payoffs measured rather than illustrated, which no experiment yet plans.
  - C8: E14 and E13, on the GPU and blocked; a count of the pool, which no experiment yet plans;
    and a measure of how far E27's historical stocks stand in for chips.
  - C9: the header check on a constrained secure element, a port of a check already run on a
    microcontroller [@vls2026signer], and withheld log leaves measured, not
    asserted; no hardware prototype exists.
  - C10: E21's live part, with teams, which is blocked, and any battery with an organisation's
    baseline.
  - C11: E4(d), E4(e), E16, E17 and E19.
  - C12: E15, E10's distillation arm, E19 and E7, all on the GPU and blocked; and grading of the
    pathway table by readers outside the model family that wrote our grades.
  - The first footing: E27 has tested whether the pool can be closed, on historical cases, and it
    fails at historical rates; how far those cases stand in for chips is not measured.
- **Searches.** [The second level 1 search](verification/l1-searches-2.md#summary) ran every search
  this record listed as not run: Fréchet's 1935 paper (C3, prior work [@frechet1935bounds]),
  Bostrom's 2014 chapters on paths (C12, an application and a judgement [@grace2015srg27]), the two
  2026 works on closure (C11, extends narrowly [@burtsev2026ecosystems; @benson2026constantcompute]),
  offline header checks (C9, prior work [@vls2026signer; @letz2019blockquick]), and the five pieces
  of Part II. Four are prior work: the two-stage loop-gain rule, a traffic light and an upper safety
  limit [@bcbs1996backtesting; @nureg2001cr6698]; the renewal evidence, assembled from known parts
  [@kulp2024hem; @iaea-glossary-2022]; the log replicas [@starkex-dac; @syta2016cosi;
  @chrome-ct-policy]; and the drift trigger [@fda2025pccp]. Distillation keyed to the teacher extends
  prior work narrowly, since licences already count a student in its teacher's line
  [@gemma-terms-2026; @llama31-license] but no threshold on the teacher's capability was found.
  Mixing rival blocs into the inspection beacon is prior work in the source Part II already cites
  [@bonneau2015bitcoinbeacon], with beacons combined across countries in [@nist2019beacon]. Still unread: Bostrom's book itself, whose two chapters the search
  read only in summaries, and the full text of one 2026 workshop paper on closure.

None of this has been tested against a real adversary. The protocol is a design.
