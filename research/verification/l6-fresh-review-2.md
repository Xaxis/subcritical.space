# Level 6, second fresh review

A second fresh referee's report on the paper as it stood on 30 November 2026, committed as dcb7d48
(`paper/00-abstract.md` to `paper/52-labels.md`; the abstract appeared while this review ran and was
read after the rest).
The referee is an AI helper of the same model family as the helpers that wrote the work and ran the
earlier levels, started afresh with only its written brief. It had not seen the work before. It read
the paper in full, then checked it against the research files, the ledger, the model, the inputs,
the experiments, the formal checks and nine sources opened by their identifiers, and wrote the first
five sections below before opening `research/verification/`, `research/07-verification.md` or any
"Results so far" section of the claims file. The last section was written after reading them.
Being of the same family as the authors' helpers, this review is a separate instance, not an
independent person, and may share their blind spots.

## Verdict

**Major revision. Nothing fatal.**

What holds up is unusual and worth saying first. Every number I traced resolves to the ledger, and
from there to a formula, a sourced input or an experiment's result. Three experiments I reran (E5,
E24, E26) reproduce byte for byte. All fourteen formal checks pass on my rerun, and an independent
check I wrote of Proposition 1.8 finds no counterexample. The proofs in the appendix that I worked
through (Lemma 1.1, Corollary 1.6a, Propositions 1.7, 1.8, 1.10 and 1.11, Theorem 6.4, Proposition
7.1, Theorem 7.2) are correct under their stated assumptions, including Propositions 1.10 and 1.11,
which no referee had read. Every source I opened says what the paper cites it for, including three
direct quotations. The paper claims nothing new and says so, and it states most of its own
weaknesses before a referee can.

What keeps it from acceptance is not an error that sinks it but five problems of substance and one
of form:

1. The headline result, that every party fails the line today, holds by construction of two
   conventions, and is stated as a finding. Under a conservative convention, the right conclusion
   is that no party can be shown outside the line.
2. The illustrative response time reads one observed detection time as the time by which detection
   is 95% certain. Every declared-path number (the line, phi on top of it, the coalition share, the
   notice period, the attempts bound) is anti-conservative by a factor of about ln(1/beta), and the
   paper does not say so.
3. "Public data do not pin down the drift of algorithmic efficiency" (abstract, D3, A3, conclusion)
   is stronger than E1 shows. E1's spread comes from a ratio estimator whose denominator collapses
   in samples truncated on compute; the samples with the best compute data give a usable interval.
4. The paper omits its own simulation's strongest result on C4: an agent that withholds a modest
   share of its gain silences the loop-gain trigger even in favourable rounds. So the conclusion's
   claim that E4(b) decides whether the estimator reopens is wrong.
5. The untraced pool is treated as permanent. E27 tests only surrender and registration, on durable
   goods; attrition of a depreciating stock, the way unregistered chips would actually leave the
   pool, is analysed nowhere, so "nothing closes the pool" outruns the evidence.
6. Form: about 34,000 words of compressed, coded prose (two systems named L1 to L6, a hedge in most
   sentences), whose contribution is never stated in one place. A reader has to assemble it.

Each is fixable in revision. The contribution that would remain, a reproducible negative-results
synthesis on what a prohibition of superintelligence would need, is worth publishing at a policy
venue. As a research article claiming results, it is not ready.

## Each claim: the paper's standing and this review's

"Novelty" is this review's reading of the prior work the paper itself cites, plus what I know of the
literature; I ran no new search. "Proved" is whether the formal content holds as stated.
"Experiments" is whether the experiments test what the paper says they test.

| Claim | The paper's standing | Novelty, this review | Proved | Experiments | This review's standing |
|---|---|---|---|---|---|
| C1 the line | application: (c) cut; (b) prior work | prior work applied: timely detection [@snell2007itc20], Gan's prevention condition [@gan2026clock], partial factors [@jrc2008eurocodes] | yes; the results I checked by hand hold, Prop 1.8 also by my own code | none tests the line; its illustrative T_r misreads one detection time (Finding M2) | application, as the paper says, with M2 corrected |
| C2 breakout time | downgraded: to an accounting frame | prior work combined [@fithian2026hardwired; @miotti2025narrowpath; @pistillo2025loopholes] | Theorem 2.1 is monotonicity; holds | E1 does not show what C2(a)'s cut says (M3); E18's backtest does test the constant-rate leak and bears against it | accounting frame, agreed; but (a) is "not shown", not "cut by evidence" |
| C3 detection | application: the merging rule prior work | textbook [@washburn1995interdiction; @frechet1935bounds] | yes, textbook in substance | E5 is a transfer, E26 unidentified, as stated | application, agreed |
| C4 loop gain | downgraded: to a measurement design | narrow extension [@blumberg2020supercritical; @srikanth2026aide2] | Lemma 4.1 and Prop 4.4 hold; coverage unproved, as stated | E4 tests it, and the omitted sandbagging result (M4) is the decisive one | cut as a trigger; a design only, defeated in E4's simulation by a sandbagging agent even in favourable rounds (five per budget) |
| C5 elicited capability | downgraded: to an untested design | application rather than extension: diagnostic-test rates on locked organisms are already compared across methods [@hofstatter2025elicitationgame; @taylor2025auditinggames] | Theorem 5.1 and Prop 5.2 are textbook | E3 cannot test it (four per class; controls a smaller model; the budget teaches) | untested design, prior work applied |
| C6 the certificate | application: no certificate while edges unmeasured | application of the small-gain theorem [@dashkovskiy2007smallgain] | yes; Theorem 6.4 checked line by line | E11 is a calculation, not a test, as stated | application, agreed |
| C7 coalition share | application: of C1 | application [@fithian2026hardwired; @aubert2006leniency] | yes; Prop 7.1 is an inversion, Theorem 7.2 a one-line payoff comparison | E6 computes, on illustrative inputs; the drift-and-phi share moves from 58% to 3% under M2's correction | application, agreed; vacuous or input-driven |
| C8 footprint floor | application: with calculations; (b) cut | application; the floor is arithmetic | Theorem 8.1 holds | E8 computes; E27 tests one closure route only (M5) | application, agreed; the pool verdict overreaches (M5) |
| C9 licence clock | application: engineering | application [@petrie2025flexheg2; @mouallem2026alerting; @laurie2013ct; @vls2026signer] | Props 9.1 and 9.4 are proved only in the online formal record, not in the paper | E25 is a real test on real data, the paper's best | application, agreed |
| C10 the endpoint | downgraded: to a definition, (c) narrowed | narrow extension of [@genewein2026agiasi; @wijk2024rebench] | Prop 10.1 is a definition's consequence | E21 cannot test (b), as stated | definition, agreed |
| C11 closure by input | downgraded: to framing until E4(d) | framing [@aghion2017ai; @burtsev2026criticality; @scher2026research] | Theorem 11.2 is an aggregation identity under a share-weighted form; holds | not run | framing, agreed |
| C12 pathway ranking | downgraded: to a judgement | judgement on prior method [@allen-2015-llnl] | Prop 12.1 elementary | three blind graders of the authors' family; weak independence, as stated | judgement, agreed; the table's ranking rule is inconsistent (m2) |

So this review differs from the paper's standing on C4 (weaker: the trigger fails against sandbagging,
not only at the calibrated noise) and C5 (prior work applied rather than an extension), and on the
reasons, not the standing, for C1 (the illustrative T_r), C2 (E1 does not support the cut of (a)) and
C8 (the pool's closure is not tested by E27 alone).

## Findings, ranked

### Fatal

None. No proof I checked fails, no number I traced is wrong against its formula and inputs, and no
experiment I reran or read contradicts what the paper says it found, except where noted below.

### Major

**M1. "Every party fails the line" is a convention restated as a result.** The paper reaches it by
charging the whole untraced pool, an assumed
[1,000,000 chips](../numbers.md#phys-chips-unaccounted), to every party, and by giving cloud compute
and distillation zero detection. The source of the pool says it is "on the order of a million chips
unaccounted for", which "yields an approximate bound on the size of the largest hidden cluster"
[@koopmanschap2026gpu, sec. 5.3.2]: a bound on the world's largest possible hidden cluster, not an
estimate of any party's holding. Charging it to every party is a defensible safety convention, but
what it supports is "no party can be certified outside the line", not "every party fails it". The
distinction matters for a policy reader: failing to prove safety is not proving danger. The covert
verdict also degenerates: with response unbounded on unregistered chips (E24 reaches no 95th
percentile), any covert holding of any size fails, so on those paths the line adds nothing to "hold
no covert reserve", which the paper half says (Part II, "Secret programmes"). The abstract, the
introduction and the conclusion should state the result as a failure to certify, and the paper should
show the line with the pool apportioned at least once (for example, the smuggled stock
[660,000 H100e](../numbers.md#org-smuggled-cum) charged to its one destination and nothing to others),
so a reader sees what the conventions, not the evidence, decide.

**M2. The illustrative T_r reads one detection time as a 95% quantile.** The paper's T_d is "the time
by which the regime's channels on p detect a breakout with probability at least 1 - beta" (D4). The
illustrative T_d is the [9 months](../numbers.md#org-dprk-months) the IAEA took to find the DPRK's
discrepancy, one observation. The model then sets the declared detection rate to
ln(1/beta) / 9 months, [4.0/yr](../numbers.md#prot-lambda-declared), that is, it treats the single
observed time as the time by which a breakout escapes detection with chance only beta,
[5%](../numbers.md#def-prevent-beta). If that observation were a typical draw from a constant
hazard, its mean, the 95% time would be about ln(20), roughly three times, longer. The paper never
states this reading, and every declared-path number rides on it: the line of
[2.0 years](../numbers.md#prot-line-declared), the strict-beta line of
[2.8 years](../numbers.md#frame-line-declared-strict) (which scales the 9 months by
[1.5](../numbers.md#frame-td-factor-strict) as if it were the 95% time), the notice period of
[12 months](../numbers.md#prot-notice-months), the coalition share of
[58%](../numbers.md#prot-coalition-share-inrun-phi) with drift and phi, and the
[8 attempts](../numbers.md#formal-attempts-progress-kept). Rerunning the model with the 9 months read
as a mean (`python3 model/subcritical.py --set org-dprk-months=26.96 --only <id>`, 26.96 being 9 times
ln 20) gives a line of 5.0 years, a notice of 30 months, 20 attempts and a drift-and-phi coalition
share of 3%. The paper says the declared-path numbers "move with the inputs", but not that this one
is read in the unsafe direction. Either justify reading one case as a 95% time or recompute.

**M3. E1 does not show that public data cannot bound the drift.** The abstract, D3, A3, the
experiments section, the limitations and the conclusion all say public data pin down no drift rate,
on the strength of E1's six samples running from
[2.6](../numbers.md#e1-algo-annual-subset-min) to [1,512](../numbers.md#e1-algo-annual-subset-max) a
year. The rate is a ratio, ECI per year over ECI per OOM of compute. In E1's own table
(`details.eci_subsets.table` in `data/results/e01_capability_compute.json`), the numerator is stable
across the samples (between about 12.6 and 16.7 ECI points a year, except the 16 closed-weight
models), while the denominator falls from about 16 to about 4 ECI points per OOM as the sample is
truncated to the largest models. Truncating on the regressor and noise in compute estimates both
flatten a slope; the result is the 1,512, which the paper itself calls "a near-degenerate fit". The
sample restricted to confident compute estimates, the one least affected by noise in the regressor,
gives a rate of about 7.6 a year with a resampling interval of about 3.2 to 25 (same table). The
full sample gives [17](../numbers.md#e1-algo-annual) ([8](../numbers.md#e1-algo-annual-lo) to
[54](../numbers.md#e1-algo-annual-hi)). And Ho et al. give an interval on their own benchmark,
[8.4 months](../numbers.md#phys-algo-halving) to halve, 95% interval
[4.5 months](../numbers.md#phys-algo-halving-low) to
[14.3 months](../numbers.md#phys-algo-halving-high) [@ho2024algorithmic], which I confirmed in their
text. What E1 shows is that this estimator is unstable on samples truncated on compute, on a dataset
missing compute for [23 models](../numbers.md#e1-top25-dropped) of the 25 most capable. That is worth
reporting; "no interval can be tabulated" is not. It also sits oddly with Part II, which does tabulate
a fast end (Ho's and Rosetta's central rates). C2(a)'s cut should rest on the data gap, not on
non-identification; the joint confidence region the paper says it has not computed is the test.

**M4. The paper leaves out the result that decides C4.** The paper says the loop-gain trigger "fails
at that proxy and is untested at real round noise", and the conclusion that a staged run on real
rounds (E4(b)) "decides whether the loop-gain estimator reopens". E4's own result file shows more.
With large, tightly measured rounds the K rule's false alarms fall to 10% or less at
[20 rounds per budget](../numbers.md#e4-k-fa-rounds-fav), and its firing gap rises to
[54%](../numbers.md#e4-k-fire-gap-n5-fav) at five rounds per budget: the design can work if rounds are
good. But in those same favourable rounds, at five rounds per budget, an agent that withholds
[16%](../numbers.md#e4-hide-silence-fav) of its achievable gain keeps the upper-bound trigger on r
silent in at least half the runs on a loop at the corrected 95th percentile
([42%](../numbers.md#e4-hide-silence-cal) at the calibrated noise), and one withholding a quarter of
each round's gain on average, in the pattern that most delays the rule (more at larger budgets), makes
the K rule miss [90%](../numbers.md#e4-k-late-hide25-fav) of such loops. A pattern tied to the budget
biases lambda itself, so more rounds would narrow the interval around a biased estimate rather than
remove the bias; that is my reasoning, and E4 has not run the sandbagger at twenty rounds. The research
files report these results (`research/01-anatomy.md`, `research/013-dynamical.md`,
`research/06-protocol.md`); the paper does not. D2 itself says the agent must be elicited "since it can
sandbag" [@gasteiger2025subtlesandbag]. So E4(b) alone cannot reopen the estimator; it would also need
elicitation that survives patterned withholding, which is C5's open problem. State the sandbagging
numbers in D2, Y1a, E4 and the conclusion.

**M5. The pool is treated as permanent.** E27 asks whether "a stock held off any register" can be
brought under accounting, using amnesties and registration windows, mostly of firearms, and finds the
median window recovers [23%](../numbers.md#e27-recovery-median) over
[13 cases](../numbers.md#e27-recovery-cases), leaving the pool
[959](../numbers.md#e27-pool-after-over-floor-bound) times the floor. Firearms are durable for
decades. AI accelerators are not: they wear out, lose vendor support, firmware and spares (several of
which pass through the chokepoints O3 names), and fall behind newer chips. E22's own fleet sums four
years of sales, an implicit service life. A stock that cannot be replenished shrinks by attrition
whether or not anyone registers it, while algorithmic drift raises what each surviving chip can do.
Which wins, over what horizon, is the question that decides whether the first of the protocol's five
footings can hold, and neither the paper nor the research files, the raw notes included, analyse it:
no file treats chip lifetime or attrition (the only depreciation term is capital's, in the economic
loop of `research/013-dynamical.md`). "Nothing closes the pool", in Part II, the
limitations and the conclusion, should become "no amnesty or registration rate in E27's record
closes it", with attrition against drift named as untested.

**M6. Form.** The paper runs to about 34,000 words. Its prose is compressed to the point of strain:
most sentences carry a code (D, P, A, Y, F, O, C, E and two separate L1 to L6 systems, which the
labels appendix has to disambiguate) and at least one qualification. The contribution, once the
twelve claims are downgraded, is a synthesis and a set of negative measurements, but no paragraph
says which results a reader should take away and why they matter beyond this program. The
verification record is process, not findings, and would sit better in a supplement. A main text of
about a third the length, with Part I's perspectives summarised and the negative results presented
as the contribution, would be far stronger. As written, a reader outside the program will not finish
it.

### Minor

- **m1. Attempts under lapse.** Part II says lapsed chips stay lapsed, then that with progress kept
  "a party on the line wins with certainty within [8 attempts](../numbers.md#formal-attempts-progress-kept)".
  Proposition 1.11(a) gives that count for attempts on the same holdings, which lapse forbids. Under
  the protocol's own rule the bound is in holdings: success once a party has committed
  h / T_resp_min, here eight times the line's holdings, over the regime's life. State it that way.
- **m2. The pathway ranking rule.** The table's caption says the pathways are ranked by effect, then by
  how hard they are to see, and the text says the ranks below the top read the grades "by effect
  first". Declared scaling has the highest effect grade from every reader and is placed third. Its
  placement follows a different judgement (visibility first, at the top). Say one rule, or say that
  the top three are ordered by a different one.
- **m3. Corollary 1.10b's unstated assumption** (that g bounds the speed available at time tau
  whether the party ran or waited) is stated only in the proofs appendix. The formal results section
  states the corollary without it.
- **m4. MLE-bench shares.** "Beats the median entrant in [71.1%](../numbers.md#e21-mle-median-best) of
  [75 competitions](../numbers.md#cog-mlebench-competitions)" cannot be a count (it is not a whole
  number of competitions); it is an average over runs. Say so.
- **m5. E24 says more than the paper uses.** Of the halts in the halt analysis,
  [67%](../numbers.md#e24-halt-share-reversed) were later reversed or shown incomplete in the same
  sources, which strengthens the paper's point and is not reported. Conversely, a 95th percentile
  cannot be estimated from [8 findings](../numbers.md#e24-halt-findings) whatever the record; the
  paper should say that sample size alone prevents a bound.
- **m6. Emery-Xu et al.'s Proposition 2.** The paper reports that a peer-reviewed proposition
  [@emeryxu2024uncertainty] is not an equilibrium. The evidence is a numerical reconstruction on
  discretised types, with a largest deviation gain of [0.017](../numbers.md#e6-ex-prop2-br-gain-max)
  and a public-minus-private gap of at least [0.003](../numbers.md#e6-ex-public-minus-private-min),
  the proof appendix unopened and uniqueness unsettled. It may be right, and it is the one result here
  of interest to another literature, but it should be put to the authors and stated with that caution
  in the body (O2), not mainly in the verification record.
- **m7. Weak transfers carried as numbers.** The covert detection times
  ([32 years](../numbers.md#e5-td-hist-years), [24 years](../numbers.md#e5-td-weibull-years)) are
  labelled central estimates, not bounds, and the paper argues that no verdict resting on them holds
  in either direction. Then they should not be quoted as often as they are (D4, P4, O4, Part II twice,
  E5, the limitations); quoting them invites the reading the paper disclaims.
- **m8. Sources a reader cannot check.** Of the 307 works the paper cites (all resolve to
  `research/sources.toml`), 140 have only a URL, no DOI, arXiv ID or ISBN, so Paperwright's integrity
  desk could not check them. Several key inputs come from 2026 working papers not yet peer reviewed:
  the breakout budget [2e+29 FLOP](../numbers.md#def-hwp-breakout-budget) and the research overhead
  [12](../numbers.md#def-hwp-overhead) behind the [555 years](../numbers.md#prot-pool-years-fixed)
  [@fithian2026hardwired], the pool [@koopmanschap2026gpu] and Gan's model [@gan2026clock]. Say so in
  the key-inputs table.
- **m9. Proofs outside the paper.** Propositions and theorems 3.1 to 3.3, 4.x, 5.x, 6.2, 8.1, 9.1,
  9.4, 10.1, 11.2, 12.1 and E.1 to E.4 are proved only on the program's website. A journal reader
  needs them in a supplement.
- **m10. What the formal checks add.** Several checks test one-line inequalities on random instances
  (Theorem 7.2(ii), for example); they cannot fail unless the code is wrong. Say which checks test
  nontrivial content (Props 1.8, 1.10, 1.11, Theorem 6.4's ODE integration) and which are
  arithmetic.
- **m11. Two inputs for one quantity.** Frontier compute growth is
  [5.3](../numbers.md#org-frontier-compute-growth) a year in O2 and
  [5](../numbers.md#comp-frontier-compute-growth) in the introduction's arithmetic. The rounding hides
  it here; unify.
- **m12. "Weapons-grade".** The paper defines it as a position against the line, not a property, but
  a policy reader will hear the latter. "Inside the line" carries the meaning without the freight.
- **m13. South Africa.** O4's table codes it as never found; E5 codes it as found by a Soviet
  satellite in 1977. The paper notes the variant; one coding in the table would remove the
  apparent contradiction.

## What a reader needs that is missing

- **One paragraph stating the contribution**: which negative results are the paper's, how strong each
  is, and what would overturn it. The introduction's list of what cannot be measured comes closest.
- **The line with the pool apportioned** (M1), and the declared-path numbers under a stated reading of
  the illustrative detection time, with its sensitivity (M2).
- **E1's subset table with both slopes**, and the joint confidence region for compute and date that
  the paper says has not been computed (M3).
- **E4's sandbagging results** in the paper (M4).
- **An analysis of the pool's attrition against drift** (M5).
- **Archived copies of live input files.** The methods appendix says no result records its fetch date
  and live files are pinned only by hash. A reader who reruns E1, E2, E4, E9, E18 or E22 after the
  live files change cannot reproduce the result; the hash shows only that it changed. The repository
  should keep, or point to an archive of, the exact bytes read.
- **Proofs of the short results** in a supplement (m9).
- **A referee outside the model family.** Every level, this one included, was run by helpers of one
  model family. The paper says so; a human referee, or at least one of another family, would test
  whether the record's agreement is shared blind spots.

## What I traced and opened

**Numbers traced**, from the paper's text to the ledger (`python3 model/subcritical.py --only ID`) and
on to inputs or results. Each matched its formula and inputs; findings are noted.

| In the text | Ledger | Formula and inputs, or result | Note |
|---|---|---|---|
| declared line, Part II | [2.0 years](../numbers.md#prot-line-declared) | margin [2](../numbers.md#prot-margin) times T_r [1.0 years](../numbers.md#prot-tr-declared) = (9 + 3 months) / 12 | input `org-dprk-months` dated 4 May 1992 to 9 February 1993 [@iaea-gc37-1084]; M2 |
| detection rate on the declared path | [4.0/yr](../numbers.md#prot-lambda-declared) | ln(1/beta) / 9 months | the reading M2 questions |
| one OOM of C\* moves T_b by | [2.3 years](../numbers.md#comp-years-per-oom-ho) | ln 10 / ln [2.7](../numbers.md#comp-ho-annual) | agrees with Ho et al.'s 8.4-month halving |
| aggregate floor, 1e26 FLOP over a pause | [800 H100e](../numbers.md#e8-floor-1e26-pause-bound) | E8 result; I recomputed 1e26 / (FP8 dense peak times 24 months) | agrees |
| pool over the floor | [1,200](../numbers.md#e8-pool-shrink-1e26-pause) | E8 result, 1,000,000 / 800.6 | rounding of 1,249 to two figures |
| pool runs 1e26 FLOP in | [2.9 days](../numbers.md#path-covert-days-1e26) | at BF16 and 40% utilisation, not the bound's FP8 and 100% | consistent, but the two conventions differ in the same paragraph |
| smuggled stock to the breakout budget | [555 years](../numbers.md#prot-pool-years-fixed) | overhead [12](../numbers.md#def-hwp-overhead) times [2e+29 FLOP](../numbers.md#def-hwp-breakout-budget) over [660,000 H100e](../numbers.md#org-smuggled-cum) at 989 TFLOP/s and 21% | the overhead of 12 is an assumption from a working paper (m8) |
| the same at the Rosetta rate | [3.9 years](../numbers.md#prot-pool-years-rosetta) | ln(1 + 555 ln 6) / ln 6, Corollary 1.6a's G inverse | agrees; a 140-fold swing on the drift rate |
| whole-fleet horizon | [7.8 years](../numbers.md#claim-whole-fleet-horizon) | 2 yr times 3.9, the working paper's inputs | |
| coalition share with drift and phi | [58%](../numbers.md#prot-coalition-share-inrun-phi) | 7.8 / (6.3 years times [2.1](../numbers.md#prot-phi-quarter)) | falls to 3% under M2's reading |
| phi a quarter, supply part | [1.65](../numbers.md#e22-phi-member-quarter) | E22: Q4 2025 envelope over the fleet at end Q3 | consistent with [2.5](../numbers.md#e22-phi-member-year) a year (an absolute envelope over a larger base) |
| Gan: prevention over deterrence | [7.8](../numbers.md#def-gan-prevent-multiple) | ln 20 / [0.383](../numbers.md#def-gan-xi) over a [12 months](../numbers.md#def-gan-window) window | inputs confirmed in [@gan2026clock], sec. 4.3 |
| Gan: prevention over consent | [4.5](../numbers.md#prot-gan-prevent-over-consent) | 0.25/month over [0.056/month](../numbers.md#prot-gan-consent-rate) = 1.5 / 27 | Gan states "m_max = 1.5/27" |
| attempts with progress kept | [8 attempts](../numbers.md#formal-attempts-progress-kept) | ceil(2 times 12 / 3) | m1 |
| covert discovery rate | [0.094/yr](../numbers.md#e5-hazard) | [14 discoveries](../numbers.md#e5-events) over [149 programme-years](../numbers.md#e5-exposure-years) | reran E5, byte-identical |
| 95% detection on a historical path | [32 years](../numbers.md#e5-td-hist-years) | ln 20 / 0.094 | |
| pool missed in a year | [91%](../numbers.md#e5-pmiss-max-1y) | exp(-0.094) | |
| response: never halted | [25%](../numbers.md#e24-halt-share-never) of [8 findings](../numbers.md#e24-halt-findings) | E24 result | reran E24, byte-identical |
| footprint hazard ratio per tenfold sites | [0.27](../numbers.md#e26-cox-hr-decade) and [3.3](../numbers.md#e26-cox-hr-decade-g1) | E26 result | reran E26, byte-identical |
| drift range across samples | [2.6](../numbers.md#e1-algo-annual-subset-min) to [1,512](../numbers.md#e1-algo-annual-subset-max) | E1, 10^(ECI per year / ECI per OOM) per sample | M3 |
| Barrett and Dannenberg's groups | [8 groups](../numbers.md#def-bd-known-avoided) and [9 groups](../numbers.md#def-bd-uncertain-catastrophe) of [10 groups](../numbers.md#def-bd-groups) | inputs from the paper's results | confirmed in its text |
| Clopper-Pearson organisms | [22 organisms](../numbers.md#claim-d5-organisms); E3's bound [44%](../numbers.md#e3-miss-any-upper) | 1 - 0.1^(1/22) is just under 10%; 1 - 0.1^(1/4) | agrees |

**Sources opened by their identifiers.** Each supports what the paper cites it for.

- [@heim2024thresholds] (arXiv 2405.10799): the abstract says compute is "an imperfect proxy for
  risk"; the body says, in the paper's words, "only a very crude proxy for risk". The quotation is in
  the text, not the abstract.
- [@ho2024algorithmic] (arXiv 2403.05812): "8.4 months, with a 95% confidence interval of 4.5 to 14.3
  months", and "60-95% of the performance gains stem from compute scaling", in the body. The paper's
  [60%](../numbers.md#comp-ho-compute-share-lo) to [95%](../numbers.md#comp-ho-compute-share-hi)
  matches; the source's surrounding text credits "scaling models and datasets".
- [@barrett2012climate] (DOI 10.1073/pnas.1208417109, via PMC): 10 groups per treatment;
  "Catastrophe was avoided 8 of 10 times in the Certainty treatment"; under threshold uncertainty only
  1 of 10 groups reduced the chance of catastrophe below certainty. Matches.
- [@gan2026clock] (arXiv 2611.04272): the deterrence condition m >= xi / w, xi = ln[(T - R)/(C - R)]
  at payoffs (2.5, 3.2, 1.0, 0.6), a 12-month window, "the participation bound is m_max = 1.5/27", and
  payoffs that "are chosen game inputs, not estimates". Matches the inputs and the paper's caveat.
- [@koopmanschap2026gpu] (arXiv 2607.22619), sec. 5.3.2: "on the order of a million chips unaccounted
  for", an "approximate bound on the size of the largest hidden cluster". Matches the input; M1 is
  about how the paper uses it.
- [@davidson2023enhancements] (arXiv 2312.07413): most enhancements beat "a 5x increase in training
  compute, some by more than 20x", the paper's [0.7 OOM](../numbers.md#comp-oneoff-lo-oom) and
  [1.3 OOM](../numbers.md#comp-oneoff-hi-oom). Matches.
- [@anthropic-rsp-v3-announcement-2026] (URL): "We found pre-set capability levels to be far more
  ambiguous than we anticipated". The quotation is exact.
- [@juniewicz2026smuggling] (URL): 660,000 H100e smuggled through 2025, 90% interval 290,000 to
  1.6 million, at a median detection rate of 25%. Matches (the source's footnote gives a slightly
  different detection range, its own inconsistency).
- [@buenodemesquita2026agirace] (URL, PDF): "restricting resources may backfire". The quotation is
  exact.

**Checks and experiments rerun.**

- `python3 tools/formal/run_all.py`: all fourteen checks pass (4 minutes 38 seconds on one core),
  among them `c1_drift_attempts.py` (47,355 instances of Propositions 1.10 and 1.11 and Corollary
  1.10a) and `c7_coalition.py` (129,339 instances).
- An independent check of my own, written from the statement in the proofs appendix and not from the
  project's code: 200,000 random two-path instances of Proposition 1.8 with two-stretch plans and
  exact success probabilities. The largest excess of success over the bound was at rounding error, so
  the bound holds and is attained.
- E5, E24 and E26 rerun in a scratch copy of the repository with the project's environment
  (`tools/exp/e05_detection.py`, `e24_response_latency.py`, `e26_footprint_hazard.py`, under 20
  seconds each): each result file is byte-identical to the committed one.
- Model variants with `--set org-dprk-months=26.96` and `=38.9` (M2), which write nothing.
- E3's `--check` was not run: it fine-tunes models and takes longer than the brief allows.

## Where this review disagrees with the earlier levels

Written after the five sections above, on reading `research/07-verification.md`, the first fresh
review (`l6-fresh-review.md`), the level 5 record (`l5-paperwright.md`) and the red team's report
(`l4-red-team.md`) where it bore on a finding above. Nothing above was changed after reading them,
except M4's wording, corrected against E4's result labels before they were opened.

**Agreed.** The verdict of the first fresh review (major revision, nothing fatal) and of level 5's
reviewer (major revision). Every standing in the record except C4's reason and C5's novelty label.
The first review's findings that the paper took up are now correctly carried: the covert times as
central estimates (its M1), Gan's consent bound (M2), only the declared path evaluable (M3), C\*
inside the time axis (M4), C1(b) and C3 as textbook (M5), C5 and C8 downgraded (M6, M7), theft
ranked and the grades called judgements (M8), detection independent of intensity stated (M9), and
its minor points on Barrett and Dannenberg, censoring, E21's refuter, the copy count and the
secondary citation. I found each of these fixed in the paper.

**Disagreed.**

1. **E1 (C2(a)), with the first review, level 5 and the record.** The first review listed "E1's
   unidentified drift" among the paper's real negative results and traced the 2.6 to 1,512 range as
   holding, without asking why it spreads. Level 5 narrowed the wording to "an unstable fit, not shown
   unidentified", but the fix reached only the experiments section: the abstract, D3 ("no interval
   can be tabulated"), the limitations and the conclusion still say public data pin down no drift
   rate, and the record's C2 entry still says "No interval tabulated in advance can hold on public
   data". The red team had already named the mechanism (C2.3: "noisy compute estimates flatten the
   slope, which fits both the confident-only result and the collapse at high compute") and asked the
   paper to say which population the tables use. The record drew the opposite lesson, cutting (a) on
   the spread, when the mechanism says the samples with the best compute data give the usable
   interval. This review sides with the red team's mechanism (M3).
2. **C4, with the first review and the record.** The first review called "trigger cut" slightly
   harsh and asked for "fails at the only calibrated proxy; untested at real round noise". The paper
   adopted that wording, and so implies that real rounds might rescue the trigger. But the record's
   own resolution of the red team's C4.2 shows a strategic sandbagger defeating the rule even on
   favourable rounds, and E4's results show the K rule missing [90%](../numbers.md#e4-k-late-hide25-fav)
   of loops at the 95th percentile against one. The record then says, inconsistently with that
   resolution, that "E4(b), on real staged rounds, decides whether C4 reopens". It cannot alone. The
   harsher word was right, for a reason neither the first review nor the paper states (M4).
3. **The illustrative T_r, with every level.** No level, the first review included (it traced the
   7.8 and cited the 2.0-year line), noticed that the model reads the DPRK's single detection time as the
   time to 95% detection ([4.0/yr](../numbers.md#prot-lambda-declared)). Level 5's reviewer had the
   T_r called "a placeholder from one case", which is true but does not say the placeholder is read
   in the unsafe direction (M2).
4. **"Every party fails the line", with the first review and level 5.** The first review's M3 asked
   the paper to say that every party fails on at least three paths, and level 5's reviewer asked that
   the verdict be made conditional on its conventions. Both were done. This review goes a step
   further: under conventions chosen to be safe, the result is a failure to certify, not a finding
   that parties are inside the line, and the paper should say so and show the line once with the pool
   apportioned (M1).
5. **The pool, with every level.** No level raised attrition. The record and level 5 treat E27 as
   the test of the first footing ("fails at historical rates"), which it is only for surrender and
   registration of durable goods (M5).
6. **C5's novelty, with level 1 and the first review.** Both have C5 extending prior work, by "both
   rates per named budget, over a defined population of organisms, as the pass-fail rule of a
   trigger". Reporting a miss rate and a false-alarm rate per method on a stated population of
   organisms is what Hofstätter et al. and the auditing-game work do in substance
   [@hofstatter2025elicitationgame; @taylor2025auditinggames]; turning it into a pass-fail rule is
   the application. A small difference; the standing (an untested design) is the same.
7. **Form, with the first review and level 5.** The first review asked for the paper to be cut to
   about half; level 5's reviewer suggested splitting it, which the record leaves to the owner. The
   paper has grown since, with three appendices, and remains about 34,000 words. This review agrees
   with both and finds the request unmet (M6).
8. **Smaller points.** Level 5's coverage figures (289 sources cited, 129 with only a URL) are now
   stale: the paper cites 307, 140 with only a URL, so some cited works postdate the last check by
   any desk. Level 5 lists three quotations without a page as open (Anthropic's announcement, Heim
   and Koessler, Gan); I opened all three, and Anthropic's and Heim and Koessler's quotations are
   exact in their texts, while "Agreements have a clock" is Gan's title. The record's C1 entry still
   says Propositions 1.7 and 1.8 "are not proved for a run whose speed rises with drift"; Proposition
   1.10 and Corollary 1.10a now cover that case, and I checked their proofs. Proposition 1.11's
   attempt count under the lapse rule (m1) and the pathway table's ranking rule (m2) were raised by no
   level.

**What this review adds that no level raised:** M1's reading as a failure to certify, M2, M3's
mechanism carried to a conclusion, M4's omission from the paper, M5, and m1, m2, m4, m5 and m8's
current counts.
