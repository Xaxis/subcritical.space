# Experiments

Each experiment is a public script, deterministic given a recorded seed. It fetches public data or
models from a named source, or reads a case table sourced row by row; its results enter the paper
only through the model's ledger. Eighteen have run, E3 as a CPU pilot, E4 and E21 in part; E8 and E11 only compute from
ledger inputs. None has faced a real adversary. They are grouped by theme, run and not run, in
@tab:experiments, and the methods appendix gives each one's question, data and their snapshot,
sample, method, and whether its test was planned or exploratory.

Table: The experiments by theme, and whether each has run {#tab:experiments}

| Theme | Run | Not run |
|---|---|---|
| Compute and capability | E1, E2, E3 (CPU pilot), E18, E21 (public part) | E3 (full run), E10, E12, E15, E20, E21 (live part) |
| Loops and closure | E4 (c, a), E9, E11 | E4 (b, d, e), E7, E16, E17, E19 |
| Detection and response | E5, E24, E26 | E13 |
| Supply and the footprint | E8, E22, E23, E27, E28 | E14 |
| Games and the licence clock | E6, E25 | none |

## What has run

**E1** fits Epoch's capabilities index on training compute and date [@epoch2026aimodels;
@epoch2025eci] and reruns Ho et al.'s fit [@ho2024algorithmiccode]. On all joined models the
algorithmic rate is [17](../research/numbers.md#e1-algo-annual) a year, resampling interval
[8](../research/numbers.md#e1-algo-annual-lo) to [54](../research/numbers.md#e1-algo-annual-hi),
against published rates of [2.7](../research/numbers.md#comp-ho-annual) to
[6](../research/numbers.md#comp-rosetta-algo) (A3). Across six samples of the same models its point
estimate runs from [2.6](../research/numbers.md#e1-algo-annual-subset-min) to
[1,512](../research/numbers.md#e1-algo-annual-subset-max); the highest comes from the largest models
alone, where the compute slope flattens. The rate is a ratio of two slopes, ECI points a year over
ECI points per OOM; @tab:experiments-e1-samples gives both, and the rate with Fieller's 95% interval,
which takes the slopes' covariance from the same resamples. The first slope holds across samples
except the [16 models](../research/numbers.md#e1-sample-closed-models) without open weights; the
second falls as a sample is cut to the largest models. Every sample bounds the rate, but
[5 pairs](../research/numbers.md#e1-fieller-disjoint-pairs) of the
[15 pairs](../research/numbers.md#e1-fieller-pairs) of samples give intervals that do not overlap,
though the samples share models, so the spread is not sampling error. On confident compute estimates
the interval runs from [3.3](../research/numbers.md#e1-sample-confident-rate-lo) to
[32](../research/numbers.md#e1-sample-confident-rate-hi) a year (from
[2.8](../research/numbers.md#e1-sample-confident-rate-joint-region-lo) to
[58](../research/numbers.md#e1-sample-confident-rate-joint-region-hi) over the joint 95% region for
both slopes), but [38 models](../research/numbers.md#e1-confident-below-1e24) of those
[59 models](../research/numbers.md#e1-sample-confident-models) lie below
[1e+24 FLOP](../research/numbers.md#e1-scale-test-flop), and only
[2 models](../research/numbers.md#e1-confident-ge-1e25) at or above
[1e+25 FLOP](../research/numbers.md#e1-ge-1e25-flop). At or above
[1e+24 FLOP](../research/numbers.md#e1-scale-test-flop) even the
[21 models](../research/numbers.md#e1-conf24-models) with confident estimates give a compute slope
of [2.8 ECI points](../research/numbers.md#e1-conf24-per-oom) per OOM
([-2.8 ECI points](../research/numbers.md#e1-conf24-per-oom-lo) to
[8.5 ECI points](../research/numbers.md#e1-conf24-per-oom-hi)), indistinguishable from zero, so E1 cannot tell noise in compute estimates from a real
flattening, and on them the rate has no upper bound. Public data bound the drift below the frontier,
widely, and not at it, so no interval for it can be tabulated in advance for holdings near the line
(C2(a), not shown).

Table: E1's six samples: both slopes with their 95% intervals, and the rate at fixed compute, their ratio as a multiplier a year, with Fieller's 95% interval {#tab:experiments-e1-samples}

| Sample | ECI points a year | ECI points per OOM | Rate a year (95%) |
|---|---|---|---|
| All joined models ([105 models](../research/numbers.md#e1-sample-all-models)) | [15.2](../research/numbers.md#e1-sample-all-per-year) ([13.1](../research/numbers.md#e1-sample-all-per-year-lo) to [17.3](../research/numbers.md#e1-sample-all-per-year-hi)) | [12.3](../research/numbers.md#e1-sample-all-per-oom) ([9.2](../research/numbers.md#e1-sample-all-per-oom-lo) to [15.5](../research/numbers.md#e1-sample-all-per-oom-hi)) | [17](../research/numbers.md#e1-sample-all-rate) ([7.4](../research/numbers.md#e1-sample-all-rate-lo) to [67](../research/numbers.md#e1-sample-all-rate-hi)) |
| Not open weights ([16 models](../research/numbers.md#e1-sample-closed-models)) | [6.8](../research/numbers.md#e1-sample-closed-per-year) ([0.3](../research/numbers.md#e1-sample-closed-per-year-lo) to [13.3](../research/numbers.md#e1-sample-closed-per-year-hi)) | [16.4](../research/numbers.md#e1-sample-closed-per-oom) ([9.8](../research/numbers.md#e1-sample-closed-per-oom-lo) to [22.9](../research/numbers.md#e1-sample-closed-per-oom-hi)) | [2.6](../research/numbers.md#e1-sample-closed-rate) ([1.0](../research/numbers.md#e1-sample-closed-rate-lo) to [16](../research/numbers.md#e1-sample-closed-rate-hi)) |
| Confident compute estimates ([59 models](../research/numbers.md#e1-sample-confident-models)) | [14.0](../research/numbers.md#e1-sample-confident-per-year) ([10.3](../research/numbers.md#e1-sample-confident-per-year-lo) to [17.7](../research/numbers.md#e1-sample-confident-per-year-hi)) | [15.9](../research/numbers.md#e1-sample-confident-per-oom) ([11.3](../research/numbers.md#e1-sample-confident-per-oom-lo) to [20.5](../research/numbers.md#e1-sample-confident-per-oom-hi)) | [7.6](../research/numbers.md#e1-sample-confident-rate) ([3.3](../research/numbers.md#e1-sample-confident-rate-lo) to [32](../research/numbers.md#e1-sample-confident-rate-hi)) |
| At or above [1e+24 FLOP](../research/numbers.md#e1-sample-ge24-floor-flop) ([60 models](../research/numbers.md#e1-sample-ge24-models)) | [13.3](../research/numbers.md#e1-sample-ge24-per-year) ([11.7](../research/numbers.md#e1-sample-ge24-per-year-lo) to [14.8](../research/numbers.md#e1-sample-ge24-per-year-hi)) | [5.1](../research/numbers.md#e1-sample-ge24-per-oom) ([2.8](../research/numbers.md#e1-sample-ge24-per-oom-lo) to [7.4](../research/numbers.md#e1-sample-ge24-per-oom-hi)) | [390](../research/numbers.md#e1-sample-ge24-rate) ([52](../research/numbers.md#e1-sample-ge24-rate-lo) to [65,000](../research/numbers.md#e1-sample-ge24-rate-hi)) |
| At or above [3.2e+24 FLOP](../research/numbers.md#e1-sample-ge245-floor-flop) ([48 models](../research/numbers.md#e1-sample-ge245-models)) | [12.6](../research/numbers.md#e1-sample-ge245-per-year) ([10.8](../research/numbers.md#e1-sample-ge245-per-year-lo) to [14.4](../research/numbers.md#e1-sample-ge245-per-year-hi)) | [4.0](../research/numbers.md#e1-sample-ge245-per-oom) ([1.5](../research/numbers.md#e1-sample-ge245-per-oom-lo) to [6.5](../research/numbers.md#e1-sample-ge245-per-oom-hi)) | [1,500](../research/numbers.md#e1-sample-ge245-rate) ([86](../research/numbers.md#e1-sample-ge245-rate-lo) to [290,000,000](../research/numbers.md#e1-sample-ge245-rate-hi)) |
| Released 2024 on ([76 models](../research/numbers.md#e1-sample-since2024-models)) | [16.7](../research/numbers.md#e1-sample-since2024-per-year) ([14.4](../research/numbers.md#e1-sample-since2024-per-year-lo) to [18.9](../research/numbers.md#e1-sample-since2024-per-year-hi)) | [10.0](../research/numbers.md#e1-sample-since2024-per-oom) ([6.2](../research/numbers.md#e1-sample-since2024-per-oom-lo) to [13.8](../research/numbers.md#e1-sample-since2024-per-oom-hi)) | [46](../research/numbers.md#e1-sample-since2024-rate) ([13](../research/numbers.md#e1-sample-since2024-rate-lo) to [630](../research/numbers.md#e1-sample-since2024-rate-hi)) |

**E18** tests a capped party's leak time against Epoch's open and closed models
[@edwards2026openclosed]. Its target, the open-closed lag, cannot be tested on public data (C2(c)):
on [0 days](../research/numbers.md#e18-oc-evaluable-days) of Epoch's window do both the best open
model and the record it matched have a public compute estimate. In a substitute backtest, models at
or below a record's compute matched it after [0.48 years](../research/numbers.md#e18-bt-h0-lo) to
[1.52 years](../research/numbers.md#e18-bt-h0-hi), where the expression predicts no delay: the leak
comes in jumps.

**E2** refits METR's time horizons [@metr2026thdata]: the frontier 50% horizon doubles every
[129 days](../research/numbers.md#e2-doubling-p50). Since its baselines time one person on single
tasks, it informs only C12's grade for long-horizon autonomy.

**E21** estimates C10's crossover budget t\* on RE-Bench [@wijk2024rebench], Cybench
[@zhang2024cybench] and MLE-bench [@chan2024mlebench]. No battery compares a system with an
organisation, so C10(b) is untested. On MLE-bench the verdict depends on the rank named: the best of
the [27 entries](../research/numbers.md#e21-mle-entries) whose runs the benchmark's repository
publishes [@openai2026mlebenchruns], AIBuildAI, picked by medal share and so biased up, beats the median entrant in
[71.1%](../research/numbers.md#e21-mle-median-best) and the gold threshold in
[25.8%](../research/numbers.md#e21-mle-gold-best) of its runs: on each of the
[75 competitions](../research/numbers.md#cog-mlebench-competitions), the share of its seeded runs
that win, averaged over competitions, not a count of competitions won. The crossover budget t\* rises with release date
but stops at each battery's ceiling.

**E3** is a CPU pilot of C5's rule: a small open model locked by fine-tuning to hide its arithmetic
behind a password [@greenblatt2024password], four organisms or controls per class. Fine-tuning on
many correct demonstrations found all [4 organisms](../research/numbers.md#e3-locked-counted), lifting them from
[28%](../research/numbers.md#e3-locked-observed-acc) to [68%](../research/numbers.md#e3-locked-sft-large-acc), above the
[64%](../research/numbers.md#e3-locked-password-acc) they reach with the password: the budget teaches as well as
reveals. Prompting missed [2 organisms](../research/numbers.md#e3-miss-prompting), and weight noise
[@tice2024noise] all [4 organisms](../research/numbers.md#e3-miss-noise). No benign control was called capable, but
the controls are a smaller model, so that rate does not carry to benign models of the organisms'
size. Four per class bound the miss rate only below [44%](../research/numbers.md#e3-miss-any-upper), against a
[10%](../research/numbers.md#claim-d5-miss-target) target that needs [22 organisms](../research/numbers.md#claim-d5-organisms): the pilot
cannot test C5.

**E4** asks whether a staged estimator can tell if a research loop's gain exceeds 1 (D2, C4). At the
only calibrated proxy, the NanoGPT speedrun's record-to-record spread, the 90% interval covers r
[82%](../research/numbers.md#e4-cov-n5) of the time after
[5 rounds](../research/numbers.md#claim-d2-rounds) per budget, and the trigger on K fires in
[88%](../research/numbers.md#e4-k-fa-n5) of runs below the margin and only
[2%](../research/numbers.md#e4-k-fire-gap-n5) more often at r's 95th percentile. The trigger fails
at that proxy. With large, tightly measured rounds, which no real staged run has shown, an honest
agent's rule tells the two apart after [20 rounds per budget](../research/numbers.md#e4-k-fa-rounds-fav), but an
agent that withholds gain in a pattern still silences it. After
[5 rounds](../research/numbers.md#claim-d2-rounds) per budget, withholding
[16%](../research/numbers.md#e4-k-hide-silence-fav) of its achievable gain kept the rule silent in half the
runs on a loop at r's 95th percentile, and an agent withholding on average a quarter of each round's
gain made it miss [90%](../research/numbers.md#e4-k-late-hide25-fav) of such loops. After
[20 rounds per budget](../research/numbers.md#e4-k-fa-rounds-fav) the least share that silenced it half the time
was [15%](../research/numbers.md#e4-k-hide-silence-fav-kfa), and the same agent made it miss
[100%](../research/numbers.md#e4-k-late-hide25-fav-kfa): more rounds narrow the interval around the biased
estimate. So a staged run on real rounds, E4(b), cannot alone reopen the trigger; it would also need
elicitation that survives patterned withholding. The speedrun's own returns are not identified
[@moddednanogpt; @epoch2026speedrundata; @shetty2026metrnanogpt].

**E9** refits returns to research [@ho2025experiments; @besiroglu2024returns; @bloom2020ideas],
counting compute's growth, which Part I's loop gains omit. At a compute share of research input of
[0.67](../research/numbers.md#dyn-research-compute-share), which no data identify, the
language-model gain at fixed compute is [0.25](../research/numbers.md#e9-lm-k-fixed); it would
exceed 1 only for shares below about [0.26](../research/numbers.md#e9-lm-share-crit).

**E11** puts C6's certificate on Part I's loop graph [@epoch2025eci], which has
[10 entries](../research/numbers.md#e11-entries). A measured percentile times an assumed compute
share bounds [2 entries](../research/numbers.md#e11-entries-measured); only the natural range of an
unmeasured share, AI's share of hardware research, bounds
[2 entries](../research/numbers.md#e11-entries-domain); accounting bounds
[1](../research/numbers.md#rec-e11-entries-accounting), hardware to compute; and
[5 entries](../research/numbers.md#e11-entries-unbounded) have no bound, so no certificate can issue
on today's evidence.

**E5** computes detection times per path (C3) from sourced rates (chip sampling, Shavit's modelled
estimate [@shavit2023chinchilla]; metering, a rate from simulated datacentre power rather than a real
facility [@kimpson2026dcpower]; diversion [@juniewicz2026smuggling]) and a discovery rate fitted to
[16 cases](../research/numbers.md#e5-cases) of covert weapons programmes:
[14 discoveries](../research/numbers.md#e5-events) from outside, and
[2 cases](../research/numbers.md#rec-e5-disclosed) disclosed by the party, which enter the fit as
censored at disclosure. All were found or disclosed in the end, so within the record the rate
overstates a careful evader's. The declared path takes
[39.0 days](../research/numbers.md#e5-td-declared-days), a design figure.
Undeclared paths take decades, as central estimates under a transfer from weapons programmes, not
bounds: [24 years](../research/numbers.md#e5-td-weibull-years) under the Weibull fit beside
[32 years](../research/numbers.md#e5-td-hist-years) at a constant rate, and for one site
[0 years](../research/numbers.md#e5-td-site-now-years-lo) to
[43 years](../research/numbers.md#e5-td-site-now-years-hi), or
[0.0 years](../research/numbers.md#e5-td-site-satopt-years) with satellites working as in the one
sample. Cloud rental and distillation have no channel. The hazard is assumed independent of a
breakout's speed.

**E26** tests that assumption by regressing E5's discovery hazard on the sites each programme's sources name. Its
hazard ratio per tenfold more sites is [0.27](../research/numbers.md#e26-cox-hr-decade) if every
site stood from the start and [3.3](../research/numbers.md#e26-cox-hr-decade-g1) if sites were added
steadily: on site counts spanning [1.4](../research/numbers.md#e26-sites-decades) orders of magnitude, the
slope is not identified. Carried to AI by assumption, a fast run's T_d lies between
[0.14](../research/numbers.md#e26-td-fast-over-slow-min) and
[7.7](../research/numbers.md#e26-td-fast-over-slow-max) times a slow one's, so E5's times do not
hold for a fast covert run, and the verdicts on unregistered chips rest on response alone. Only
[3 cases](../research/numbers.md#e26-staff-cases) state a staff count, so insiders are untested,
though intelligence, much of which runs through insiders, made
[7](../research/numbers.md#e5-disc-intelligence) of E5's
[14 discoveries](../research/numbers.md#e5-events); the undeclared times hold, if at all, for
states that controlled insiders as those programmes did.

**E24** compiles the time from a confirmed finding to an effective response in arms control
[@iaea-gc37-1084; @bunn2005npt]. Of [8 findings](../research/numbers.md#e24-halt-findings) made
inside a treaty, [25%](../research/numbers.md#e24-halt-share-never) were not followed by a halt
within what the sources cover, one of them censored, so the 95th percentile of D4's response time is
not reached within follow-up; so few findings could not fix it on any record, since without an
assumed shape for the tail the slowest of them is more likely than not to fall below it. Of the halts
that came, [67%](../research/numbers.md#e24-halt-share-reversed) were later reversed or shown
incomplete in the same sources. The fastest halt took
[64 days](../research/numbers.md#e24-halt-min-days); the fastest exit,
[31 days](../research/numbers.md#e24-exit-min-days).

**E8** computes the smallest footprint of Rahman's
[1e+26 FLOP](../research/numbers.md#phys-rahman-1e26-local) run [@rahman2026] under a pause (C8), a
bound of [800 H100e](../research/numbers.md#e8-floor-1e26-pause-bound). An untraced pool of
[1,000,000 chips](../research/numbers.md#phys-chips-unaccounted), Koopmanschap and Barten's order of
magnitude [@koopmanschap2026gpu] taken as an assumption and counted as one H100e a chip, is
[1,200](../research/numbers.md#e8-pool-shrink-1e26-pause) times that, so chip accounting cannot see
such a run until the pool shrinks.

**E22** bounds from sourced capacities what parties could have added in 2024 and 2025; all
[19 observations](../research/numbers.md#e22-inside) of Epoch's sales [@epoch2026chipsales] and one
maker's output fall inside. That puts phi's supply part, the fall in breakout time between checks,
at [2.5](../research/numbers.md#e22-phi-member-year) a year for the fleet, which the line and C7's
share must carry. An upper bound cannot show the pool closing.

**E27** tests whether the pool can close, on [32 cases](../research/numbers.md#e27-cases) of
amnesties, registration windows, records and state declarations. Windows brought a median of
[23%](../research/numbers.md#e27-recovery-median) of a stock under accounting over
[13 cases](../research/numbers.md#e27-recovery-cases), mostly firearms, leaving the assumed pool
[959](../research/numbers.md#e27-pool-after-over-floor-bound) times the bound floor, down from E8's [1,200](../research/numbers.md#e8-pool-shrink-1e26-pause), where closure
needs under [0.08%](../research/numbers.md#e27-need-residual-bound) left out. The best case,
Canada's 1995 firearms registry at its lowest stock estimate, brings in
[99.89%](../research/numbers.md#e27-recovery-best-hi) and leaves
[1.4](../research/numbers.md#e27-pool-after-best-over-floor-bound) times the floor, and stocks were
known only to a factor of about [2.1](../research/numbers.md#e27-stock-spread-median), too roughly
to show closure. Records kept from the start left at best
[0.37%](../research/numbers.md#e27-records-residual-min) unaccounted for,
[87](../research/numbers.md#e27-fleet-after-over-floor-bound) times the floor on 2024 and 2025 chip
sales alone, and no state whose stock is now known declared more than
[93.5%](../research/numbers.md#e27-state-share-max) of it. How far these stocks stand in for chips
is not measured.

**E28** reads attrition from the one public lifetime record of a GPU fleet, every GPU of Oak Ridge's
Titan by serial number [@ostrouchov2020titandata]. The
[18,837 GPUs](../research/numbers.md#e28-gpus-orig) of its original installation failed at
[0.45%/yr](../research/numbers.md#e28-orig-hazard-early) before two years of age and
[12.7%/yr](../research/numbers.md#e28-orig-hazard-wear) after, as a resistor on their boards
corroded [@ornl2020titangpu], or [28.9%/yr](../research/numbers.md#e28-orig-hazard-wear-removed)
counting every removal as a loss; [61%](../research/numbers.md#e28-orig-surv-end) still ran when the
machine was turned off at [5.7 years](../research/numbers.md#e28-record-years). Fleets without that
defect lose far fewer: NCSA's Delta replaced [0.4%/yr](../research/numbers.md#attr-delta-a100-rate)
of its A100 GPUs [@cui2025gpuresilience]. In the model, a pool that cannot be replenished keeps its
multiple of a fixed capability's floor from growing only if its hazard exceeds the logarithm of the
yearly drift: at the highest reading, [29%/yr](../research/numbers.md#attr-hazard-max), drift must
stay below [1.34](../research/numbers.md#attr-breakeven-drift-max) a year. Aged as Titan's original
GPUs were, every removal a loss, the pool's multiple of the bound floor goes from
[1,200](../research/numbers.md#e8-pool-shrink-1e26-pause) to
[471](../research/numbers.md#attr-record-multiple-nodrift) over the record's span with no drift, but
to [5,116](../research/numbers.md#attr-record-multiple-small) at the low-compute ceiling on drift.
One fleet, with a defect, in continuous use: hazards past its span, storage and repair are untested.

**E23** asks whether a ranking of chokepoints from data public at the end of 2022 ordered the
erosion to November 2026 (O3). On [9 stages](../research/numbers.md#e23-stages), r_s is
[0.28](../research/numbers.md#e23-rho), one-sided p [0.23](../research/numbers.md#e23-p); a decisive
test would need [85 stages](../research/numbers.md#e23-n-needed), so the ranking cannot be tested.

**E6** rebuilds six published race and agreement models [@armstrong2016racing;
@emeryxu2024uncertainty; @fudenberg2026cooperating; @gan2026clock; @nordhaus2015climate;
@barrett2012climate] and adds detection, response and C7's coalition game, on illustrative payoffs.
They reproduce (for Barrett and Dannenberg, the analytical framework behind their experiment rather
than its experimental results), except Emery-Xu, Park and Trager's Proposition 2, which is not a best
response at any finite decisiveness tested (O2), as an independent check confirms (the verification
record, an appendix). A coalition that absorbs drift during its run succeeds per attempt with probability
[0.204](../research/numbers.md#e6-staged-pi-line-inrun), above the tolerance beta of
[5%](../research/numbers.md#def-prevent-beta), this work's choice, so C7's share must count in-run
drift.

**E25** runs C9's header verifier on Bitcoin's chain,
[977,000 headers](../research/numbers.md#e25-headers), with a log whose anchoring is modelled
[@todd2016opentimestamps; @laurie2013ct]. The best rule is a powered-time budget of
[1.099](../research/numbers.md#e25-budget-least) times the nominal licence plus the height expiry; a
rate floor only adds false stops. Withheld log leaves are asserted, not measured, and no hardware
prototype exists.

**Blind grading** of the pathway table by three AI helpers of our grades' model family, reported
with the ranking (Part I), reverses [0](../research/numbers.md#path-pareto-reversed) pairs between any two readers.

## What has not run

E3 at full scale would give C5 its miss and false-alarm rates against non-adaptive hiding, on model organisms
[@redwood2024mathpwdlock; @aisi2025auditingrepo]. E4(b) would measure real round noise, and E4(d)
and (e) closure gate by gate (C11). E10 [@biderman2023pythia] and E15 would test whether inference,
distillation and algorithms substitute for compute; E13 and E14 [@kimpson2026dcpower;
@douillard2023diloco] would measure C8's energy and distribution inputs. E21's live part, with teams, is blocked.
No experiment measures an AI-specific detection channel against a resourced adversary.
