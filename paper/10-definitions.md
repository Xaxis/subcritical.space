# What superintelligence is: six definitions

A prohibition needs a thing to prohibit. Neither the Statement on Superintelligence nor the Global
Call for AI Red Lines defines its line operationally
[@fli-superintelligence-statement; @redlines-2025], and Anthropic found its own pre-set capability
levels "far more ambiguous than we anticipated" [@anthropic-rsp-v3-announcement-2026]. Precision
matters to compliance itself. In Barrett and Dannenberg's experiment, with
[10 groups](../research/numbers.md#def-bd-groups) in each treatment, catastrophe was avoided by
[8 groups](../research/numbers.md#def-bd-known-avoided) when its threshold was known, and was certain
for [9 groups](../research/numbers.md#def-bd-uncertain-catastrophe) when the threshold's location was
uncertain [@barrett2012climate]. We conjecture that a line the parties dispute behaves like an
uncertain one; the experiment varied uncertainty about the threshold, not disagreement over it.

A trigger must meet three tests. It must be measurable early, which a definition by harm is not
[@ca-sb53-analysis-2025; @scher2025agreement]. It must track risk and be hard to game: training
compute is measurable early but "only a very crude proxy for risk" [@heim2024thresholds], and a score
a model can depress is open to gaming. And it must be verifiable among rivals, which a threshold the
measured party judges is not [@anthropic2026rsp; @gdm-fsf-v3-1-2026]. To capability and risk
thresholds [@koessler2024risk] these definitions add one in time. None is new at its core (where we
write "not found", that is a claim about our search), and none has been tested against a real
adversary.

## D1. Superintelligence, the endpoint

**Definition.** A system S with resources R is superintelligent at level alpha on a battery B if, in
at least a fraction alpha of the N_d decisive clusters (AI research, cyber operations,
weapons-relevant science, persuasion and strategy, economic production), its elicited score (D5)
beats that of a named organisation O_k for cluster k, both given wall-clock time t_k and a money
budget psi_k, on a refreshed battery the regime holds and S's developer has not seen, with O_k's
tools frozen at a declared vintage [@genewein2026agiasi]. Verdicts flip with these parameters: on
RE-Bench, the lead passes from agents to experts as the time budget grows [@wijk2024rebench]. The
crossover budget t\*, the largest tested budget at which S matches O_k, is censored where S wins at
every budget tested, and never extrapolated.

**Test.** D1 passes if its verdict survives a change of organisation within its class and the
fraction won rises smoothly with effective compute. Public data cannot test that: E21 met no
institution in the [3 clusters](../research/numbers.md#e21-clusters) with a public comparison. On
MLE-bench the verdict depends on the rank named (Part III), and t\* rises only while a battery's
baselines last. This work fixes none of alpha, O_k, t_k and psi_k: like C\* and m, the parties would
set them by agreement. Since C\* is the compute that reaches D1, they pass into the line, and how far
C\* moves with each is unmeasured, so D1 is operational in form, not yet in use.

**Prior work.** Comparison with organisations [@genewein2026agiasi; @ngo2023tagi], at matched cost
[@anthropic2026rsp] or matched wall-clock time [@openai2025preparedness], and a human-AI crossover
[@wijk2024rebench; @robinson2026horizons] are prior work. Our search did not find time and money
matched together against a named organisation, on a regime-held battery across clusters, with alpha
and a censored t\*, so D1 extends prior work narrowly (C10). D1 cannot give early warning: it holds
only once a system beats an institution.

## D2. Loop gain

**Definition.** A round is one research cycle at fixed compute, data and time, run by the system the
previous round produced, with capability on a log compute-equivalent axis. D2 measures K, which
exceeds 1 exactly when the loop compounds with the human-held inputs fixed. It does not measure the
ratio of successive gains, which tends to 1 below criticality and so would in time trip any threshold
below 1 (Part III). An exact round identity gives b, the returns exponent, and runs at one, two and four
times the agent budget give lambda, the return to input; K is their ratio times the closure (D6).

**Test.** Staged runs, with the agent elicited since it can sandbag [@gasteiger2025subtlesandbag].
E4 simulated the rule that restricts while K's upper bound exceeds a placeholder margin of
[0.90](../research/numbers.md#e4-gstar), at the only noise calibrated on data (a human speedrun's
record-to-record spread). At that noise the rule fires almost as often on a loop well below 1 as on
one at the corrected 95th percentile, so the trigger fails at that proxy. Rounds far tighter, which
no real staged run has shown, would let it tell the two apart, but on them an agent that withholds
gain in a pattern silences it, and more rounds only narrow the interval around the biased estimate
(Part III). So the trigger is cut, and real rounds alone cannot restore it; that would also need
elicitation that catches patterned withholding, which D5 does not bound. The prior-work ban on
closed-loop training research at frontier scale decides [@miotti2025narrowpath].

**Prior work.** The condition, its threshold and its use as a trigger
[@cunningham2026rsi; @burtsev2026criticality; @yudkowsky2013iem; @anthropic2026rsp; @openai2025preparedness],
the rule on a reproduction number's upper bound [@blumberg2020supercritical], repeated measurement
against error bias [@ashenfelter1992twins], a public harness [@zhao2025speedrun] and a staged test
of an AI research loop [@srikanth2026aide2] are prior work. What extends it, narrowly (C4), is the
round identity and budget ladder as a design for measuring K, whose interval under-covers at the
calibrated noise.

## D3. Breakout time

**Definition.** For a party with holdings H (chips, weights, data, human and AI research labour),
T_b(p) is the shortest time on path p to accumulate the effective compute C\* agreed to reach D1:
physical compute times algorithmic efficiency, which grows with research labour (D2) and depends on
scale. Each path (own fleet, cloud, purchase, smuggling, distillation) is computed and the minimum
taken. C\* cannot be measured before someone reaches D1, so it is a convention, as IAEA conversion
times are [@iaea-glossary-2022]. T_b inherits all of C\*'s uncertainty: one OOM of C\* moves T_b by
[2.3 years](../research/numbers.md#comp-years-per-oom-ho) at Ho et al.'s central rate and fixed
physical compute [@ho2024algorithmic], [47%](../research/numbers.md#l6-oom-over-line) of Part II's
illustrative line of [5.0 years](../research/numbers.md#prot-line-declared). D3 also rests on two assumptions it cannot
support. The first is that effective compute is one scalar across training, inference, post-training
and distillation, so one C\* serves every path. Part I's exchange rates run against it: they differ
by technique and hold over bounded spans, and distillation's worth depends on the teacher
[@snell2024testtime; @deepseek2025r1]. If it fails, C\* becomes a convention per path, or a vector
with D1 reached on a frontier of combinations; either multiplies what the parties must agree, and
E10, which would draw that frontier, has not run. The second, which nothing in Part I shows, is that
the parties agree on C\* and the tables; by the conjecture above, a disputed C\* may behave like an
uncertain threshold, and E6's test of compliance with T_b drawn from an interval has not run.

**Test.** The largest efficiency gains need scale [@gundlach2025origin], and E1 bounds the drift
rate only below the frontier: at or above [1e+24 FLOP](../research/numbers.md#e1-scale-test-flop)
confident compute estimates give it no upper bound, and most of the most capable models have no
public compute estimate (A3). So no interval can yet be tabulated for holdings near the line. D3's stated backtest has [0 days](../research/numbers.md#e18-oc-evaluable-days) of
public data to run on; E18's substitute bears against a constant rate.

**Prior work.** Breakout time is arms-control vocabulary [@sastry2024compute], defined for AI
[@barnett2025governance], computed from holdings [@miotti2025narrowpath; @fithian2026hardwired] and
from a calibrated model [@gan2026clock], with additive accounting of post-training, inference and
distillation [@pistillo2025loopholes] and the span a cheap verifier opens [@villalobos2023tradeoff].
D3 combines prior work and stays as accounting, claiming nothing (C2).

## D4. Weapons-grade: the line

**Definition.** A holding H is inside the line, weapons-grade in the definition's name, if on some
path p

T_b(p) < m * T_r(p), with T_r(p) = T_d(p) + T_resp(p),

in years. T_d(p) is the time by which the regime's channels on p detect a breakout with probability
at least 1 - beta, beta being the tolerated chance that it succeeds; T_resp(p) runs from a confirmed
finding to an effective halt, or is a high quantile of that time; the margin m, at least 1, covers
estimation error. A holding outside the line on every path is useful AI and may keep improving
through human-held gates (D6). The name marks a position against the line, in a race between
two clocks, not a material property, as enrichment is, nor a verdict on capability.

Where progress can move between paths, as a checkpoint can, the safe test sets the shortest T_b
against the longest T_r. The line can be evaluated today only on the declared path, with
illustrative inputs. Under two conventions chosen to be safe, no party can be shown outside it: the
whole untraced chip pool is charged to every party, and cloud compute and distillation, which have no measured channel,
are given no detection. That is a failure to certify, not a finding that every party is inside
(Part II shows the line with the pool apportioned). If T_b and T_r err unsafely by factors e_b and
e_r, a margin m >= e_b * e_r keeps the guarantee per attempt (Part III); no margin covers error in
C\*.

Beta, [5%](../research/numbers.md#def-prevent-beta) here, is a design choice that no source fixes. At
a fixed detection rate T_d scales with ln(1/beta): at [1%](../research/numbers.md#frame-beta-strict)
it is [1.5](../research/numbers.md#frame-td-factor-strict) times as long, and Part II's illustrative
declared line rises from [5.0 years](../research/numbers.md#prot-line-declared) to
[7.4 years](../research/numbers.md#frame-line-declared-strict). Beta bounds one attempt. Over
[10 attempts](../research/numbers.md#frame-attempts) across parties and years, an illustrative count,
independent attempts at [5%](../research/numbers.md#def-prevent-beta) succeed at least once with
chance [40%](../research/numbers.md#frame-aggregate-attempts); holding the total to beta lengthens
T_d [1.8](../research/numbers.md#frame-td-factor-budget) times (Proposition 1.9). Attempts are bounded
only by halts that delete progress, which nothing yet verifies (Proposition 1.11).

**Measurement.** T_d comes from the channels, with the evader choosing the path that minimises
detection [@baker2025verifying]. E5 puts it at
[39.0 days](../research/numbers.md#e5-td-declared-days) on the declared path, a design figure. On
undeclared paths its figures, decades for a path only the historical channels see, are central
estimates under a transfer from covert weapons programmes, not bounds or measurements (Part III).
They assume detection does not depend on a breakout's speed or intensity, though its footprint grows
with its speed. A guarantee that a path is stopped holds as a one-sided bound where the hazard used
is a lower bound, but a verdict that a path fails the line may not; the verdict on unregistered chips survives on the
response time alone (Part II), but the T_d figures for a fast covert run do not. In E24,
[25%](../research/numbers.md#e24-halt-share-never) of in-treaty findings were not followed by a halt
within what the sources cover, so the 95th percentile is not reached within follow-up, and so few
findings could not fix it on any record (Part III). A halt waits on rival states' political
decision, which no drill times.

**Evidence.** In Gan's model [@gan2026clock], prevention at a tolerance of
[5%](../research/numbers.md#def-prevent-beta) (this work's choice, not Gan's calibration) needs, on
our arithmetic, [7.8](../research/numbers.md#def-gan-prevent-multiple) times the monitoring that
deters. Over the model's window that is [4.5](../research/numbers.md#prot-gan-prevent-over-consent)
times the most its parties consent to, [0.056/month](../research/numbers.md#prot-gan-consent-rate).
Prevention near the line, chosen because the endpoint is irreversible, is a design choice that Gan's
model, at its illustrative payoffs, does not support.

**Prior work.** Timely detection per adversary path, with a measured response time and a margin, is
nuclear physical-protection practice from 1977 [@snell2007itc20] and Nitze's 1988 standard
[@hafemeister2008ctbt]. IAEA timeliness goals imply a margin of at most
[1.00](../research/numbers.md#def-iaea-m-irr-high) and time detection only
[@iaea-glossary-2001; @iaea-glossary-2022; @cochran-2005]. In AI the line is stated in words
[@barnett2025governance], underlies deterrence by sabotage [@hendrycks2025superintelligence],
appears as Gan's prevention condition at m = 1 under Poisson detection [@gan2026clock], and is
applied per route [@miotti2025narrowpath; @fithian2026hardwired]. The margin as an error budget is
the partial-factor format of structural design (EN 1990), whose load and resistance factors multiply
into the overall margin [@jrc2008eurocodes]. D4 is prior work applied; ours (C1) is the application
to AI holdings.

## D5. Elicited capability, robust to hiding

**Definition.** For thresholds, a system's capability is its score after an elicitation protocol E
(named methods at stated budgets), run by the regime's evaluators with weight access or in a trusted
enclave. E carries a miss rate, the share of model organisms with hidden capability above the
threshold that E leaves below it, and a false-alarm rate, the share of benign models it lifts over.
The guarantee holds only where E's methods work, only for hiding that does not adapt to E, and only
for the population sampled.

**Test.** Naive locks yield to a few demonstrations
[@greenblatt2024password; @taylor2025auditinggames]; hardened ones resist elicitation substantially
better than earlier organisms [@finke2026robustorganisms], though fine-tuning still elicited a
circuit-broken organism's hidden code capability [@hofstatter2025elicitationgame]. Elicitation
sometimes also lifts benign models [@taylor2025auditinggames]. Above
expert level there are no demonstrations, so the guarantee weakens toward D1; and at any level a
frontier model's hiding, emergent or trained, is not drawn from the regime's organisms on small open
models. E3, which would measure both rates, has run only as a CPU pilot too small to measure either, so D5
is an untested design. It fails if no
affordable budget brings both rates below stated targets on RL-locked organisms.

**Prior work.** Thresholds on elicited capability
[@anthropic2023rsp; @openai2025preparedness; @gpai-code-of-practice-2025], a fixed budget
[@anthropic2023rsp] and the statistics of diagnostic tests [@fda2007diagnostic] are prior work, and
the closest work already compares elicitation methods on password-locked and circuit-broken
organisms [@hofstatter2025elicitationgame]. What is ours (C5) is only their application to elicitation:
both rates per named budget over a defined population, as a pass-fail rule among rivals.

## D6. Closure

**Definition.** For each input to the next model (compute, weights, data, research labour, money,
transfers between parties), closure is the share of increments, in the input's own unit, obtained
without passing a human-held gate whose passage is logged and verifiable, such as licence renewal or
approval of training launches. A narrow system feeding a covered one counts as part of it. In the
loop's exponent closures add, weighted by input shares, as in the task-based model of automation
[@aghion2017ai]: under complements the least-closed input sets the gain, under substitutes the
most-closed (Part III). That theorem treats closure as an elasticity, while D6 defines it as a share
of ungated increments; reading one as the other is for E4(d) to check. Until it does, the safe bound
takes the largest closure among ungated inputs.

**Test.** By audit, with seeded requests that a working gate must refuse; gates on research labour
rest on a developer's self-report [@anthropic2026pace]. In early 2025 the frontier models evaluated
struggled to pass identity (KYC) checks [@black2025replibench], though success on simplified
self-replication tasks was rising through 2025 [@aisi2025trends]. E4(d), not yet run, tests whether
the gain under a set of gates follows from closures measured one gate at a time; if not, closure by
input is framing.

**Prior work.** Closure as the share of gain surviving the pipeline, which D6 decomposes
[@burtsev2026criticality], loops classed by closure [@chen2026rsisurvey], a ban on AI building AI
[@miotti2025narrowpath], unauthorised self-improvement as a red line [@redlines-2025], and gating
every input together, the rule under that bound [@scher2026research], are prior work. What extends
it, narrowly (C11), is closure input by input against verifiable gates.
