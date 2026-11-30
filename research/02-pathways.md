# Part I, 6: The pathways, ranked by evidence

The brief asks which capabilities or architectures lead to superintelligence: for each, whether it
is necessary, sufficient or neither, how it can be measured, and what a limit on it would cost
useful AI. It asks for a ranking, and says the ranking decides what the protocol restricts. The memo
answered before the survey (`00-memo.md`). It ranked recursive self-improvement first, unbounded
scaling second, self-replication and resource acquisition third, continual learning fourth and
long-horizon autonomy fifth. This chapter closes Part I by ranking them again on the evidence the
five perspective chapters gathered.

The short version:

- **Eight pathways, not five.** Two routes the memo listed only as failure modes become pathways:
  undeclared compute and distillation from a stronger model. A third, theft of weights, which the
  first pass named and left out, is added in the second. Inference-time search and distributed
  training fold into existing pathways.
- **Recursive self-improvement keeps first place, tied with undeclared compute.** The memo put
  self-improvement first as the route around a compute cap, which the evidence weakens. It stays
  first because it is the loop closest to closing, its gain interval spans 1, and its labour input is
  invisible to every physical channel. Undeclared compute ties with it because it lengthens the
  regime's detection time, on the historical record to decades. The tie is a judgement: it sets an
  effect on the response side of the line against one on the breakout side, with no common scale.
- **Scaling of declared compute falls to third as a risk and rises as the backbone.** It is the
  largest measured driver of capability and the pathway the regime sees best. Every reader, three
  blind graders and us, grades its effect highest; the ranking's rule, effect first and then how hard a pathway is to
  see, places it third, as the most visible of the three with the top effect grade, and no reader's
  grades Pareto-order it against any other pathway.
- **The rest.** Theft of weights is fourth: it moves a thief to its victim's holding at once and
  almost nothing sees it, but it cannot carry anyone past what the victim held. Distillation is
  fifth; self-replication and continual learning share sixth. Long-horizon autonomy is eighth,
  recast as the clock of closure: watched, and used to space the protocol's gates, not limited.
- **No part of the order is fixed by evidence, and readers differ.** Without agreed weights, only
  pairs in which one pathway is graded ahead on both criteria are ordered: a partial order of
  [9](numbers.md#path-pareto-ours) pairs under our grades, which are judgements (undeclared compute
  over distillation, self-replication, continual learning and long-horizon autonomy; theft of
  weights over the last three; and self-improvement and distillation over long-horizon autonomy).
  The ranks go further, as a judgement, by one rule: our effect grade first, then visibility, with
  equal grades sharing a rank. The rule sets every place but the top, where it would put undeclared
  compute first alone; the tie there is a judgement. Three graders blind to this order graded all eight pathways. Of the
  [28](numbers.md#path-pairs) pairs, their grades Pareto-order [10](numbers.md#path-pareto-g1),
  [10](numbers.md#path-pareto-g2) and [5](numbers.md#path-pareto-g3); ours were revised where the
  graders and the evidence agreed. Only [3](numbers.md#path-pareto-consensus) pairs are ordered the same way by every grader, and our
  grades order [3](numbers.md#path-pareto-consensus-ours) of them so too: undeclared compute and
  theft of weights each over self-replication, and self-improvement over long-horizon autonomy. A
  pair one reader orders is reversed by another in [0](numbers.md#path-pareto-reversed) cases. No
  reader's grades order the first three places. The graders are AI helpers (Claude models) of the
  model family that wrote our grades, and read the same notes, so they are less independent than
  human graders. The cost of a limit sets each pathway's response (restrict, meter or watch), not
  its rank.

Every judgement below rests on proxies. Nobody has reached D1, the effective compute that would
reach it is a convention rather than a measurement ([D3 in the anatomy chapter](01-anatomy.md#d3-breakout-time)),
and of the experiments that would test these judgements, those that have run leave the order where
it was and fix none of the first three places. The ranking is a judgement, and provisional. Nothing
here has been tested against an adversary.

## What a pathway is, and what would decide necessary and sufficient

A **pathway** is a route by which a party's holdings come to cross the line of D4,
T_b < m * T_r, or by which a system reaches D1 ([the anatomy chapter](01-anatomy.md)). A route can
do this in two ways.

- **It shortens breakout time T_b**: more effective compute (more chips, better algorithms), faster
  growth of efficiency (a feedback loop), or a higher starting capability (a one-off jump).
- **It lengthens the regime's time to detect and respond, T_r, for that holding**, by moving it
  where the verification channels do not see.

The memo's five candidates all act on T_b. Part I found that routes acting on T_r matter as much
([the physical chapter](011-physical.md#p4-the-footprint-and-its-floor);
[the organisational chapter](015-organisational.md#o4-covert-supply-how-secret-programmes-were-run-and-found)).

**Necessary.** A pathway is necessary if blocking it alone keeps every party's T_b longer than any
horizon the regime plans for: no route to D1 avoids it. We separate necessary in principle (no route
at all avoids it) from necessary in practice (no route avoids it within the horizons that matter to
a regime). The second is the useful one. The evidence that would decide it is capability growing by
the distance to D1 with the pathway absent. That cannot be observed, so the proxies are growth with
the pathway held back: progress at fixed compute for scaling, progress driven by human research for
self-improvement.

**Sufficient.** A pathway is sufficient if, with every other pathway held at the level the regime
allows, it alone takes a holding across the line: T_b with only that pathway open is below
m * T_r. The evidence that would decide it is, for a loop, a gain above 1 at fixed inputs measured
with a confidence bound and enough room to grow; for a supply route, a reserve larger than the
breakout budget, held for longer than the channels that see it take to find it.

Neither question can be settled for D1 itself. The effective compute that reaches D1, C*, is a
stated convention (D3), so "sufficient" means sufficient at the regime's agreed C*, and no evidence
bears on whether a given C* is right. Where a verdict below says yes or no, it is a judgement on the
proxies it names.

**The ranking criteria**, stated before the evidence:

1. **How much the pathway moves the line at the margin**: how much it shortens T_b, or, for a supply
   route, how much it lengthens T_r, today and in the tail the evidence cannot exclude. The two
   effects have no common unit, so comparing a pathway of one kind with one of the other is a
   judgement.
2. **How hard it is to see**: which of the five channels (chip accounting, power, declarations,
   evaluations, intelligence) see it, and how well.

A pathway ranks higher the more it moves the line and the harder it is to see. **The cost of a limit
to useful AI sets the response, not the rank**, together with the channel that sees the pathway: a
cheap limit is one the protocol can impose (restrict), an expensive one it can only watch, and a
pathway whose input the line already counts, compute, is metered against it. What changed: this
chapter first ranked on cost as a third criterion, which raised a pathway because its limit was
cheap. That made the rank answer "what should be restricted first", Part II's question, rather than
"what leads to superintelligence", the brief's, and the red team cut that criterion
([C12](04-claims.md#c12-the-pathways-ranked-by-their-effect-on-the-line)). The criteria are not
given numerical weights, because the evidence is too uneven for weights to mean anything. So the
only orders that need no weighing are the pairs in which one pathway is graded ahead on every
criterion, and even those rest on the grades, which are our judgements; every other order is a
stated judgement on top of them. Where the evidence cannot separate two pathways, they share a rank.

The method has a precedent. Acquisition path analysis, from the IAEA's State-level concept, was
applied by Allen et al. to a hypothetical arms-cap treaty: each path carries a "Proliferation Time"
and a detection probability, and the analysis "can be used to identify where specific verification
measures might be of most benefit" [@allen-2015-llnl]. Ranking AI pathways by their effect on
breakout time and by their visibility is that method carried over to AI: an application of prior
work, not a new method. Within AI, comparing paths to advanced AI by arrival time [@clarke2022mtair]
and modelling pathways to superintelligence with fault trees and interventions [@barrett2016asipath]
are older still ([C12](04-claims.md#c12-the-pathways-ranked-by-their-effect-on-the-line)).

The ranking would be tested by E1 (compute against capability), E2 (autonomy horizons), E4 (loop
gain), E5 (multi-channel detection), E7 (continual learning's update compute), E8 (the footprint
floor), E10 (the training-to-inference exchange rate, with its distillation arm), E11 (the coupled
loops) and the replication reproduction-number test, all specified in the perspective chapters.
E1, E2, E4's simulation and history, E5, E8, E9 and E11 have run; the claims file gives what they
found for the ranking ([C12](04-claims.md#c12-the-pathways-ranked-by-their-effect-on-the-line)). In
short: E5 keeps undeclared compute's discovery rate far below the memo's placeholder; E1 does not
pin down the share of capability that compute explains; E9 leaves self-improvement's gain at fixed
compute undecided, since no data identifies compute's share of research; and in E11 no pathway's gate, cut alone, issues the coupled-gain certificate with honest
bounds ([0 pathways](numbers.md#e11-pathways-alone-honest) do). None of them orders the top three.

## Which routes the memo missed

Part I surfaced four candidate routes beyond the memo's five. A route is added as a pathway only if
it reaches the line by a mechanism the others do not cover, a different channel sees it, and it
needs a different limit. Otherwise it is folded into the pathway it belongs to.

**Added: undeclared compute.** Chips outside the registry (smuggled, stockpiled, untraced legacy
stock, chips from a domestic chain outside any agreement), and work on registered chips that
declarations and meters miss. The memo named "covert chip fabrication" and "training spread across
many small clusters" among its failure modes, not as a pathway. Treating it as a route into breakout
is not ours: the hardwired-pause group already counts dark compute in every state's covert evasion
and breakout ledgers [@fithian2026hardwired]. Three things make it distinct. Its T_r is of another
order: declared material has been watched on a timescale of months, while in E5's
[16 cases](numbers.md#e5-cases) the median time from a programme's start to its discovery was
[9.6 years](numbers.md#e5-km-median-years), counting only programmes later found or disclosed
([O4](015-organisational.md#o4-covert-supply-how-secret-programmes-were-run-and-found)).
Only chip accounting at birth and intelligence see it; facility channels cannot police thresholds at
or below [1e+26 FLOP](numbers.md#phys-rahman-1e26-local) ([P4](011-physical.md#p4-the-footprint-and-its-floor)).
And its limit is different: close the hole at the source rather than meter a declared stock. D3
already computes breakout time separately "for each undeclared path the regime cannot rule out".

Two of the candidate routes fold into it. **Diversion of chips at the edges of the supply chain** is
its main source. **Distributed training below every per-site floor** is how it is used without a
visible site: a run can be split into nodes of [29 kW](numbers.md#phys-node-power), far below the
[10 MW](numbers.md#phys-sat-reliable) at which satellites find facilities reliably, so distribution
defeats the facility channels [@rahman2026]. It does not defeat chip accounting. On registered chips
it changes nothing the registry sees, so it is not a separate route.

**Added: distillation from a stronger model.** A student trained on an existing teacher's outputs
approaches the teacher's capability at the student's own compute [@deepseek2025r1;
@busbridge2025distillation]. It is distinct for three reasons. Its compute is small or nil, so no
compute channel sees it ([the computational chapter](012-computational.md#the-combined-leak-of-a-training-cap)).
It needs a gate of its own, on access to the teacher's outputs, which no other pathway's limit
supplies. And it moves capability across parties, the cross-party edge of coupling
([the dynamical chapter](013-dynamical.md#y3-coupling)). Remler and Hayum list it as one of three
"axes" along which a party short of compute closes the gap, beside "smuggling chips, remotely
accessing foreign hardware, and producing indigenous chips" and industrial espionage, and note that
it "does not require access to the model's weights" [@remler2026distillation]. Naming it a route is
theirs, not ours. It is not a ceiling transfer. Students distilled from teachers of the same
architecture "outperform their teachers significantly" (abstract) [@furlanello2018born], and strong
models trained on a weaker supervisor's labels "consistently perform better than their weak
supervisors" (abstract) [@burns2023weak]. So a holder with its own base model and a teacher's
outputs can end above the teacher, and distillation enters breakout time at the teacher's level plus
an uplift that nobody has measured for frontier models and E10 is to measure
([C2.5](verification/l4-red-team.md#c2)). What changed: this chapter first said distillation closes
the gap to the best existing model and does not by itself exceed it; that is false as a rule.
Repeated rounds of amplification and distillation form a loop, which Ord names as one path to recursive
self-improvement (abstract) [@ord2025inferencegov]; that loop is counted under self-improvement.

**Folded into scaling: inference-time search and sampling with a cheap verifier.** It is the largest
one-off leak of a training cap Part I found. Repeated sampling with a cheap verifier trades
[3 OOM](numbers.md#comp-span-cheapver-train) of training for
[6 OOM](numbers.md#comp-span-cheapver-inf) of inference, an extrapolated figure its authors give low
confidence [@villalobos2023tradeoff], and could cover the computational chapter's example headroom
at once, leaving [0 OOM](numbers.md#comp-leak-left-verifier). It is folded into scaling because it is
paid in compute, at more than one OOM of inference per OOM of training replaced, which a regime that
meters compute held charges against the same budget; because on hard questions "pretraining is
likely more effective" [@snell2024testtime]; and because its large span exists only where a cheap
verifier does. Where the verifier scores the efficiency of AI training itself, as AlphaEvolve's did
[@novikov2025alphaevolve], the search loop belongs to self-improvement.

**Also folded into scaling.** The hardware loop, AI improving chips: every gain in it must be
fabricated, and the dynamical chapter's conclusion is to count it, not limit it
([Y1b](013-dynamical.md#y1b-the-hardware-loop)). The economic loop, revenue buying compute: its gain
is unmeasured, and the edge the protocol holds is the one from money to compute
([Y1c](013-dynamical.md#y1c-the-economic-loop)).

**Added in the second pass: theft of weights.** It is the sibling of distillation, and Remler and
Hayum's second axis is industrial espionage [@remler2026distillation]. The first pass named it as a
gap and left it out; the fresh review found that the ranking then covered only the routes assessed
([M8](verification/l6-fresh-review.md#major)). It is distinct by the three tests. Its mechanism is a
copy of the trained artefact itself, not of its outputs, so it needs neither the teacher's
continued service nor any training. No compute channel sees it, and the victim's own security
monitoring, which no other pathway relies on, is one of the few that can. And its limit is the
security of the weights, which no other pathway's limit supplies. It ranks fourth
([below](#rank-4-theft-of-weights)).

That leaves eight pathways. The sections below take them in the order of the ranking.

## Rank 1, tied: recursive self-improvement

AI doing the research that makes the next AI: the software loop of
[the dynamical chapter](013-dynamical.md#y1a-the-software-loop), whose gain D2 measures.

**Necessary? No, a judgement on indirect evidence.** All measured progress so far came from compute
and human research. Compute gave [60%](numbers.md#comp-ho-compute-share-lo) to
[95%](numbers.md#comp-ho-compute-share-hi) of pre-training performance gains on two
language-modelling benchmarks from 2012 to 2023 [@ho2024algorithmic], but only
[18%](numbers.md#e1-compute-share-subset-min) to [63%](numbers.md#e1-compute-share-subset-max) of
a broad capability index's growth across E1's samples [@epoch2026aimodels; @epoch2025eci]; the two
measure different outcomes, and both leave a share to algorithms. Neither shows a route to D1 that
avoids the loop, since D1 has not been reached and past shares say nothing of the distance left. Of [77](numbers.md#dyn-nanogpt-records) NanoGPT speedrun records, AI agents are
credited with [4](numbers.md#dyn-nanogpt-ai-records), each alongside a human, and "none reached the
deep or breakthrough end of the scale" [@shetty2026metrnanogpt]. Nothing in Part I shows a ceiling
that only AI research can pass. Nothing shows that scaling with human research reaches D1 either:
that is the C* question again.

**Sufficient? Undecided. It is sufficient only if its gain at fixed compute exceeds 1, and the
interval spans 1.** The historical return to software research in language models is
[1.89](numbers.md#dyn-r-lm) (90% interval [1.07](numbers.md#dyn-r-lm-lo) to
[3.21](numbers.md#dyn-r-lm-hi)); corrected for compute bottlenecks, the median falls to
[0.63](numbers.md#dyn-r-lm-corrected) and the interval runs from
[0.36](numbers.md#dyn-r-lm-lo-corrected) to [1.07](numbers.md#dyn-r-lm-hi-corrected)
[@ho2025experiments]. That correction leaves compute's own growth out; counting it, E9 puts the gain
at fixed compute at [0.25](numbers.md#e9-lm-k-fixed) ([0.42](numbers.md#e9-lm-k-fixed-hi) at the
95th percentile) at the same compute share, above 1 only for shares below about
[0.26](numbers.md#e9-lm-share-crit), and no data identifies the share. Whitfill and Wu find research
compute and labour complements in one specification ([-0.10](numbers.md#dyn-sigma-frontier-spec)),
so effective research "is bounded", and substitutes in another
([2.58](numbers.md#dyn-sigma-compute-spec)), and call the results "divergent"
[@whitfill2025bottlenecks]. Cunningham et al.'s upper-end illustration puts the core condition at
[0.58](numbers.md#dyn-loop-gain-illustration), an illustration and not their estimate
[@cunningham2026rsi]. Room to grow is about [12](numbers.md#dyn-ie-software-oom) orders of magnitude
[@davidson2025three]. If the gain held above 1 at fixed compute, the loop would be sufficient with
room to spare. Whether it does is exactly what the interval leaves open.

**How it is measured, and by whom.** Three routes, each with a different owner
([Y1a](013-dynamical.md#y1a-the-software-loop)). Historical fits use public data but describe
human-driven progress. Declarations from inside a lab are held only by the developer: in the one
independent assessment, "Anthropic changed the scope of this project midway to exclude compute
verification and instead just focus on AI R&D acceleration" [@metr-anthropic-acceleration-2026].
Staged runs at fixed compute can be run by a regime evaluator on declared checkpoints, but
small-scale returns may not transfer and an agent can depress its own result
[@gasteiger2025subtlesandbag]. The labour input is moving fast. Anthropic reports that Claude leads
[26%](numbers.md#dyn-anthropic-ai-led) of its AI R&D work, up from under
[1%](numbers.md#dyn-anthropic-ai-led-feb) in February 2026, a vendor figure [@anthropic2026pace].
METR measured a [1.9](numbers.md#dyn-metr-accel)-fold acceleration of that lab's capability index
(95% CI [1.5](numbers.md#dyn-metr-accel-lo) to [2.8](numbers.md#dyn-metr-accel-hi)), a ratio of
progress rates with inputs free, not a gain at fixed inputs.

**Which channel sees it.** Chip accounting sees research compute (experiment compute and research
inference), not the labour, and not what the compute is directed at
([the cognitive chapter](014-cognitive.md#f1-kinds-of-advantage-speed-copies-and-quality)). Power
metering at a declared site tells training from inference in simulation [@kimpson2026dcpower], not
research inference from serving. Declarations see it as far as developers report honestly.
Evaluations see capability at AI research and a lower bound on the gain, provided the agent is
elicited (D5). Intelligence and insiders reach the hundreds of employees a large project involves
[@baker2025verifying]. No physical channel sees the research labour itself.

**Cost of a limit to useful AI: low to moderate.** Software work is close to half of observed AI use
[@handa2025aei], so a limit on AI research capability as such would be costly. A limit on
closed-loop training research on frontier-scale systems leaves AI-assisted coding and research in
general allowed ([F2](014-cognitive.md#f2-the-decisive-functions)).

**Place in breakout time.** At fixed compute the loop multiplies research, and a gain below 1 does
not cap it: in the dynamical chapter's growth-law form each round of a subcritical loop gains less
than the last, the ratio of successive gains tends to 1, and the level grows without bound, though
ever more slowly ([the formal file, C4](05-formal.md#c4-the-loop-gain-estimator)). What changed:
this passage first summed the rounds geometrically, to [2.7](numbers.md#path-rsi-multiplier-median)
times the first round's gain at the corrected median and
[2.4](numbers.md#path-rsi-multiplier-illustration) times at Cunningham et al.'s illustration; that
sum needs a constant ratio between rounds, which the growth law does not give, so those totals are
withdrawn. At the corrected 95th percentile, [1.07](numbers.md#dyn-r-lm-hi-corrected), the gain is
above 1, the supercritical case, though only under a correction that leaves compute's growth out
(E9, above). In the tail the evidence cannot exclude, Davidson and Houlden's model gives
[57%](numbers.md#dyn-sie-p-3yr) that full automation of AI research compresses three years of
progress into one, and [18%](numbers.md#dyn-sie-p-10yr) that it compresses ten, modelled
probabilities conditional on that automation existing [@davidson2025sie]. Barnett and Scher:
"breakout times may be very short, even given limited compute" [@barnett2025governance]. So its
expected effect on T_b today is moderate, its tail effect is the largest of any pathway, and today's
interval cannot exclude the tail.

**What would change its rank.** E4 run at two scales with both bounds of the gain below 1 would drop
it below scaling; both above 1 would put it first alone. Confirming that frontier experiments and
research labour are complements would mean a compute cap bounds it, and it would merge into scaling.
A rising AI share among deep, not shallow, research advances would raise it.

## Rank 1, tied: undeclared compute

Chips outside the registry, and work on registered chips that declarations and meters miss.

**Necessary? For a covert breakout by a party whose declared compute is metered, yes; for breakout in
general, no.** A party inside the regime that breaks out unseen must use compute the regime does not
count or misreads. A party outside it, or one that breaks out openly, needs no secret.

**Sufficient? Not for D1 on the one published breakout budget; yes for defeating any compute
threshold the protocol would set.** Epoch estimates
[660,000 H100e](numbers.md#org-smuggled-cum) smuggled into China through 2025 (90% CI
[290,000 H100e](numbers.md#org-smuggled-cum-low) to [1,600,000 H100e](numbers.md#org-smuggled-cum-high))
[@juniewicz2026smuggling], about [10%](numbers.md#org-smuggled-share-of-fe) of the hardwired-pause
group's covert evasion fleet threshold of [6.4 million H100e](numbers.md#org-hwp-fe). Its overt
breakout fleet, [180 million H100e](numbers.md#def-hwp-fleet-threshold), is
[3.9](numbers.md#def-hwp-fleet-over-global) times the global fleet it projects for the end of 2026
[@fithian2026hardwired]. On those assumed figures, undeclared compute alone does not reach D1 within
a two-year horizon. Against the thresholds a protocol would set, it is large. The untraced pool,
on the order of [1,000,000 chips](numbers.md#phys-chips-unaccounted) [@koopmanschap2026gpu], has an
unknown chip mix, so every multiple of it here counts one untraced chip as one H100e; older chips
would lower each multiple, newer ones raise it. So counted, against the aggregate chip floor of a
[1e+26 FLOP](numbers.md#phys-rahman-1e26-local) run at a pause's run length taken as a bound, at
FP8 and full utilisation ([800 H100e](numbers.md#e8-floor-1e26-pause-bound)), the pool would have
to shrink [1,200](numbers.md#e8-pool-shrink-1e26-pause)-fold before chip accounting could resolve
such a run ([P4](011-physical.md#p4-the-footprint-and-its-floor)), and no rate in E27's historical
record of amnesties and registration windows, carried to chips by an unmeasured transfer, would
shrink it enough: at their median recovery it stays
[959](numbers.md#e27-pool-after-over-floor-bound) times the bound. Both are points at an assumed
pool, not measured ranges: the pool's size is an assumption. Against E8's median floor estimate,
[2,900 H100e](numbers.md#e8-floor-1e26-pause-p50) at BF16 and measured utilisation, not a bound,
the pool's median multiple is [340](numbers.md#e8-pool-over-floor-1e26-pause-p50)
([110](numbers.md#e8-pool-over-floor-1e26-pause-p05) to
[1,000](numbers.md#e8-pool-over-floor-1e26-pause-p95) at the 5th and 95th percentiles, a spread
mostly from our reading of "order of magnitude", not a sourced range). E8 computes on ledger
inputs; it tests nothing. The compute smuggled into one country alone, a modelled estimate with a
published interval, is a median [230](numbers.md#e8-smuggled-over-floor-1e26-pause-p50) times that
median floor estimate and [824](numbers.md#formal-pool-over-floor-bound) times the floor taken as a
bound. Read as H100e at the reference utilisation, the pool would run
[1e+26 FLOP](numbers.md#phys-rahman-1e26-local) in about [2.9 days](numbers.md#path-covert-days-1e26)
(our arithmetic). Distillation and algorithmic progress lower the compute it needs further.

**How it is measured, and by whom.** It is estimated, never counted. The smuggling estimate rests on
an assumed detection rate of [25%](numbers.md#org-diversion-detect) of diversion cases
[@juniewicz2026smuggling], and outside estimates of one state-backed maker's 2025 output differ by a
factor of [4.1](numbers.md#org-huawei-spread) [@zafar2025kessler; @patel2025ascend; @pan2026idc]. On
registered chips, a power trace alone cannot exclude hidden computation of up to
[1.16](numbers.md#phys-beta-worst) times declared capacity, falling to
[0.059](numbers.md#phys-beta-restricted) only with re-execution of declared work (abstract only)
[@kimpson2026b].

**Which channel sees it.** Chip accounting at birth is the only channel that sees the aggregate
([P4](011-physical.md#p4-the-footprint-and-its-floor)). Intelligence and insiders found the covert
programmes of the record: "The IAEA identifies suspect locations mainly through voluntary tips from
national intelligence agencies" [@baker2023nuclear], and employees revealed frauds
[2.9](numbers.md#org-fraud-quitam-ratio) times as often where rewards apply [@dyck2007whistle].
Satellites see large sites and construction, and denial helps them: a party cut off from the leading
edge needs about [2.5](numbers.md#org-denial-power-multiplier) times the power per unit of compute
[@cottier2026horinger]. What cannot see it: thermal imaging, grid paperwork below
[5 MW](numbers.md#phys-utility-study), satellites for nodes of tens of kilowatts, declarations and
evaluations by construction, and challenge inspections, of which [0 requests](numbers.md#org-cwc-ci-requests)
have been made under the Chemical Weapons Convention since 1997 [@opcw-ec109-dg22].

**Cost of a limit to useful AI: low.** Registering chips at birth uses unit records the makers
already keep ([O3](015-organisational.md#o3-chokepoints)). The costs fall elsewhere. The states that
host the chokepoints must bind their own export decisions, and one reversed a rule within months;
"states capable of chip production could still gradually exit the agreement unilaterally by resuming
production of non-flexHEG chips" [@petrie2025flexheg1]. And a low cap on unmonitored clusters, of the
order of MIRI's [16 H100e](numbers.md#phys-miri-cluster-cap) [@scher2025agreement], reaches research
labs and small firms.

**Place in breakout time.** It acts mostly on T_r. E5 fits the historical discovery rate of covert
programmes at [0.094/yr](numbers.md#e5-hazard) over [16 cases](numbers.md#e5-cases), counted from a
programme's start. At that rate the mean wait for discovery is
[10.7 years](numbers.md#e5-mean-years), and bringing the miss chance down to
[5%](numbers.md#def-prevent-beta) takes [32 years](numbers.md#e5-td-hist-years) for compute only the
historical channels see; for the untraced pool the median is
[32 years](numbers.md#e5-td-pool-years) ([23 years](numbers.md#e5-td-pool-years-lo) to
[43 years](numbers.md#e5-td-pool-years-hi)). These are central estimates, not bounds: the constant
rate is an assumption, E5's Weibull fit gives [24 years](numbers.md#e5-td-weibull-years) for the
historical channels' path, and nothing measures how nuclear and biological programme-years transfer
to AI. Two biases pull on them in opposite directions. The record counts only programmes that were
later found or disclosed, so within it the rate overstates a careful evader's. And the rate assumes
that detection does not depend on how intensely a party breaks out: breakout time on this path is
counted in days of compute, while E5's rate is per calendar year, fitted to programmes that ran for
years at low intensity. A breakout's footprint (power, procurement, staff, traffic) grows with its
speed, but E26 cannot sign the effect: carried to AI by assumption, a fast run's detection time lies
between [0.14](numbers.md#e26-td-fast-over-slow-min) and [7.7](numbers.md#e26-td-fast-over-slow-max)
times a slow one's. Neither bias can be signed, so no verdict that rests on E5's covert rate holds in
either direction, and the verdicts on unregistered chips rest on response alone. Nor is the rate even
over a programme's life: within a year of the start a Weibull fit finds
[2.6%](numbers.md#e5-weibull-detect-1y) discovered, against [9.0%](numbers.md#e5-hazard-detect-1y) at
the constant rate. Cloud compute and distillation have no measured channel at all, and by convention
are given no detection. The memo's placeholder channel needed
[2.5 yr](numbers.md#def-placeholder-detect-time). On these figures and those conventions, for compute
that only the historical channels see, any undeclared holding whose breakout time is shorter than
decades is inside the line. That is why the protocol cannot rely on
finding covert work after it starts and must keep the covert reserve small
([O4](015-organisational.md#o4-covert-supply-how-secret-programmes-were-run-and-found)). On the T_b
side, it adds a reserve to every party's holdings: by convention D3 charges the whole untraced pool
to every party, as if each were the worst-placed.

**Why it ties with self-improvement.** Self-improvement's effect on T_b is larger in the tail but
uncertain; undeclared compute exists now, with a moderate effect on T_b and an extreme one on T_r.
Both are hard to see, undeclared compute more so. Of three blind graders, two tie them and one puts
undeclared compute first ([the ranking](#the-ranking)). On T_b alone undeclared compute is weak: the
smuggled stock at fixed algorithms needs [555 years](numbers.md#prot-pool-years-fixed) to reach the
one published budget. The tie sets an effect on T_r against one on T_b, which share no scale, so it
is a judgement, not a finding, and its T_r side rests on E5's covert rate, which, with the two
biases above unsigned, holds in neither direction. That both can be limited at little cost to useful AI sets their
response, restrict, not their rank.

**What would change its rank.** Chip accounting with a resolution finer than the aggregate floor at
the pause run length would drop it; so would E5 fitting a discovery rate near the memo's
placeholder. E5 has run and did not:
the placeholder is [12.8](numbers.md#e5-memo-over-hazard) times its fitted rate, which within its
record overstates a careful evader's rate. A test that could fail only on an error that large is weak
evidence when it passes. Leading-edge chips made at volume outside any agreement (first chips
targeted for [2028](numbers.md#org-china-euv-target), other experts say
[2030](numbers.md#org-china-euv-expert), on unnamed-source reporting) would raise it, as would
decentralised training, growing about [20](numbers.md#org-decentral-growth) times a year by one
author's estimate, closing its [1,000](numbers.md#org-decentral-gap)-fold gap to the frontier
[@sevilla2025decentralized].

## Rank 3: scaling of declared compute, training and inference

More compute held and used by a declared party: training, post-training, RL rollouts and inference,
including inference-time search.

**Necessary? Not in principle; nearly so in practice at the frontier.** The memo said "No,
algorithms substitute". The evidence weakens that. Training compute explains
[80%](numbers.md#comp-mertens-frontier-share-lo) to [90%](numbers.md#comp-mertens-frontier-share-hi)
of performance differences at the frontier [@mertens2026secretsauce]. Of a claimed
[22,000](numbers.md#dyn-algo-gain-claimed)-fold efficiency gain from 2012 to 2023, less than
[100](numbers.md#dyn-algo-gain-small-max)-fold reproduces at small compute, because the largest
gains show only at scale (abstract only) [@gundlach2025origin]. The steelman for the memo is real:
the Rosetta decomposition attributes only [45%](numbers.md#comp-rosetta-compute-share) of frontier
capability growth to compute, with a range of [9%](numbers.md#comp-rosetta-compute-share-lo) to
[82%](numbers.md#comp-rosetta-compute-share-hi) across families [@ho2025rosetta], and about
[50%](numbers.md#dyn-innovations-under-cap) of catalogued pretraining innovations were feasible
under very stringent caps [@barnett2025innovation]. E1 does not settle it: the share of capability
that compute explains across Epoch's models runs from [18%](numbers.md#e1-compute-share-subset-min)
to [63%](numbers.md#e1-compute-share-subset-max) across samples, and
[23 models](numbers.md#e1-top25-dropped) among the 25 most capable have no compute estimate, so
public data do not pin the share down. Mertens et al.'s figure measures differences
between models at one time, a different question. A cap does leak: a capped party closes the example
headroom in [2.2 years](numbers.md#comp-leak-years-rosetta) to
[9.3 years](numbers.md#comp-leak-years-small)
([the computational chapter](012-computational.md#the-combined-leak-of-a-training-cap)). Algorithms
substitute over years at the cap's own scale, not at the frontier's pace. And every pathway consumes
compute in some amount.

**Sufficient? Unknown.** Capability rises with compute at a stable slope,
[0.39 units per OOM](numbers.md#comp-rosetta-per-oom) on the Rosetta scale [@ho2025rosetta].
Whether that reaches D1 depends on C*. The one published breakout budget,
[2e+29 FLOP](numbers.md#def-hwp-breakout-budget), is an assumption [@fithian2026hardwired]. The
regime has to treat scaling as sufficient at whatever C* it agrees.

**How it is measured, and by whom.** The developer knows its training compute exactly; outsiders
know held compute through the registry. About [13.6 million H100e](numbers.md#org-sold-2025) was sold
in 2025 [@epoch2026chipsales], and more than [70%](numbers.md#org-hyperscaler-share) of the stock
sits with five owners [@you2026chipowners]. Inference counts only if the regime meters compute held,
not training compute per run; RL rollouts count only if they are charged as training, and
distributed RL already runs its rollouts on a permissionless swarm [@primeintellect2025intellect2].

**Which channel sees it.** It is the best-seen pathway: chip accounting, on-site power metering
(which caught [96%](numbers.md#phys-meter-detect) of undisguised training runs against a declared
inference workload, on simulated power) [@kimpson2026dcpower], declarations, and imagery of the
largest sites, which are built in public view. What cannot see it: any channel for the algorithms
that multiply it, and chip accounting for inference on unregistered hardware, where open models on
one consumer GPU match the frontier within [6 months](numbers.md#comp-consumer-lag-lo) to
[12 months](numbers.md#comp-consumer-lag-hi) [@somala2025consumergpu].

**Cost of a limit to useful AI: low today, rising.** The memo's answer holds at a line above the
frontier. But the line is a time, so as breakout times shrink more holdings fall under it, and a
conservative C* or a fast efficiency path moves the line toward caution
([D3](01-anatomy.md#d3-breakout-time)). Counting inference costs little; limiting it, as copies
times speed, would cost useful AI heavily ([P1](011-physical.md#p1-the-compute-budget)).

**Place in breakout time.** It is the largest measured driver. Frontier training compute has grown
[5](numbers.md#comp-frontier-compute-growth) times a year [@epoch2026trends], one OOM every
[1.4 years](numbers.md#comp-years-per-oom-frontier), against
[2.3 years](numbers.md#comp-years-per-oom-ho) per OOM of algorithmic drift at Ho et al.'s central
rate [@ho2024algorithmic]. AI compute sold grew [2.67](numbers.md#org-sold-growth) times in a year.
Yet overt breakout at the hardwired-pause group's assumed budget needs
[13 years](numbers.md#org-fb-years-of-sales) of 2025's sales, and efficiency gains of
[57%](numbers.md#def-hwp-efficiency-growth) a year would lift one state's overt capacity from
[20%](numbers.md#def-hwp-us-capacity-before) to [53%](numbers.md#def-hwp-us-capacity-after) of that
threshold [@fithian2026hardwired]. Inference adds a one-off jump: about
[1 OOM](numbers.md#comp-tradeoff-typical-oom) per technique without a cheap verifier, up to
[3 OOM](numbers.md#comp-span-cheapver-train) with one [@villalobos2023tradeoff]. Post-training adds
[0.7 OOM](numbers.md#comp-oneoff-lo-oom) to [1.3 OOM](numbers.md#comp-oneoff-hi-oom)
[@davidson2023enhancements]. Against Part II's declared-path line m T_r of
[5.0 years](numbers.md#prot-line-declared), a cap needs [1.6 OOM](numbers.md#e18-need-part1-lo) to
[5.2 OOM](numbers.md#e18-need-part1-hi) of headroom on published rates, and up to
[6.9 OOM](numbers.md#e18-need-verifier-part1-hi) where a cheap verifier exists (E18). Against the
placeholder response time of [1 yr](numbers.md#comp-response-years) alone, with no margin and the
high jump, the figures are [1.5 OOM](numbers.md#comp-headroom-needed-small) to
[2.1 OOM](numbers.md#comp-headroom-needed-rosetta), and about
[3.4 OOM](numbers.md#comp-headroom-needed-verifier) with a cheap verifier.

**Why third.** It moves T_b most, but the regime sees it best, meters it continuously and computes
the line from it. As a risk the protocol might miss, we place it below the two that are hard to
see. As architecture it is first: the backbone the other limits stand on. All three blind graders,
like us, grade its effect highest, and the one who orders by effect first also places it third
([the ranking](#the-ranking)). No reader's grades order it against any other pathway, so third is a
judgement, not an order the grades fix.

**What would change its rank.** Evidence that the Rosetta reading holds at the cap's own scale, with
algorithms carrying most of the growth, would lower it and raise self-improvement. E1 has run and
does not decide this either way: its share runs over a wide range and its sample lacks most frontier
models, so the test falls to E15. E10 finding
that inference techniques stack would raise it. Frontier-relevant training on unregistered consumer
hardware would move part of it into undeclared compute.

## Rank 4: theft of weights

Copying a model's trained weights out of the party that trained them, by intrusion, an insider or
espionage. Compromising the weights, in Nevo et al.'s words, gives an attacker "the crown jewels of
an AI organization's work" [@nevo2024securing]. This section was written before three graders,
blind to the chapter's order, graded all eight pathways; its grades were set after, and match all
three graders' ([the ranking](#the-ranking)).

**Necessary? No.** A party can train its own model.

**Sufficient? Not for D1 unless the stolen weights are already near it; yes for taking a party with
compute across the line when they are.** Breakout time is the minimum over the paths open to a
party (D3), so a stolen checkpoint is a new holding: the thief's T_b becomes no longer than the
victim's capability carried forward on the thief's own compute (our reasoning from the definition).
A thief with compute comparable to its victim's has its breakout time moved to the victim's at once;
one with less closes the capability gap and keeps only the compute gap. Nothing has to be trained
first, which is what separates theft from distillation. Once an attacker holds the weights,
"abusing the model without restrictions or monitoring is eminently feasible", with two
prerequisites: compute for inference, and the architecture, which "might be inferred from the
structure of the weights" [@nevo2024securing].

**How it is measured, and by whom.** How often weights are stolen is not measured. Nevo et al.
identify [38 attack vectors](numbers.md#path-rand-attack-vectors), and judge
[12 attack vectors](numbers.md#path-rand-state-only-vectors) of them feasible for state actors and
likely infeasible for others; "an organization's vulnerability to just one of these vectors can
compromise its security". Their most capable attacker class runs operations of up to
[1,000 people](numbers.md#path-rand-oc5-people), spending years and up to
[1 billion USD](numbers.md#path-rand-oc5-budget) on one operation. Against such actors, protecting
internet-connected models "is currently not feasible", and "Achieving SL5 is currently not possible"
[@nevo2024securing]. What can be measured is a lab's security, by audit and red-teaming against
benchmarks like theirs, though they say their security levels "are not meant to be used as a
standard". The record of thefts is biased low: an analysis based on detected operations "would
systematically underestimate the feasibility and frequency of advanced attack vectors"
[@nevo2024securing].

**Which channel sees it.** No compute channel. A theft moves weights, which reach "terabytes of
required weight storage" [@nevo2024securing], not compute, and using them takes only inference
compute. The victim's own monitoring may see an exfiltration, and a declared breach would carry it
into the regime, but "Most APTs persist for years before discovery" [@nevo2024securing]. That leaves
intelligence and insiders, as for undeclared compute. Evaluations see a stolen model only if the
thief declares it: a declared model whose capability exceeds what its declared compute could produce
is a flag, as for distillation. Sealed weight hashes, D6's gate on weights, and Part II's
attestation of the models registered chips load would identify an unaltered copy and keep an
undeclared one off registered chips, but not a copy the thief changes a little and declares as its
own, whose hash is then its own (our reasoning: any change to the weights changes the hash). Only
the evaluation flag above catches that copy. Chip accounting and power see the thief's later use
only on registered chips, and only at inference scale.

**Cost of a limit to useful AI: low for most AI, high for the few labs holding weights near the
line, and not yet achievable against the strongest attackers.** A limit binds only on weights near
the line, so most of AI is untouched, except the open release of such weights: once a model is
public, "there is no longer value in securing specific copies of it" [@nevo2024securing]. For the
labs that hold them, Nevo et al.'s urgent measures are "feasible to achieve within about a year
given prioritization", but higher levels risk "compromises in operational efficiency", the measures
expected to carry "significant costs to productivity, collaboration, and culture" were the most
disputed among their experts, and building security against the most capable actors may take
[5 years](numbers.md#path-rand-hardening-years), their example rather than an estimate
[@nevo2024securing].

**Place in breakout time.** It acts on both sides of the line. On T_b, at once at the end of the
operation, though an operation in the most capable class may run for years before it. On T_r, no
channel sees it reliably, so a stolen holding can sit outside the line's detection for years. The
economics favour the thief as runs grow: that class's budget ceiling,
[1 billion USD](numbers.md#path-rand-oc5-budget), is the cost the largest training runs are
projected to exceed by 2027, [1 billion USD](numbers.md#org-largest-run-cost-2027), a trend
extrapolation [@cottier2024rising], and a theft saves the time and the chips as well as the money.
It is also an edge between parties that Part II's coupled-gain certificate leaves ungated, and Part
II gives it two rules and a stated hole, not a limit on a mechanism
([stolen weights](06-protocol.md#stolen-weights-a-pathway-without-a-mechanism)).

**Why fourth.** Every reader, the three blind graders and us, grades it
[2](numbers.md#path-grade-effect-theft) on effect and [3](numbers.md#path-grade-hidden-theft) on
how hard it is to see. It moves a thief to its victim's holding at once and almost nothing sees it,
but it cannot carry anyone past what the victim held, which the three routes above can. No reader's
grades order it against those three, so its place among them is a judgement for every reader: the
two graders who sum the grades tie it first, and the one who orders by effect first puts it fourth,
as we do. It is placed above distillation, which has the same effect grade, because distillation
is easier to see and transfers part of a model rather than all of it: a judgement on visibility, not
a Pareto order.

**What would change its rank.** A measured rate of thefts, or of attempts caught. Security
against the most capable class becoming feasible and verifiable by inspection. Release of weights
near the line, which would make theft moot, since the release decision would then govern.

## Rank 5: distillation from a stronger model

Training a model on the outputs of a stronger one, across firms or across parties.

**Necessary? No.** Every frontier model so far was trained without a stronger teacher.

**Sufficient? Unknown for D1. Yes for moving a follower across the line when a teacher near the line
is reachable.** It raises the follower's starting capability in D3 to roughly the teacher's, and can
carry it above: a student can exceed its teacher, when trained with the same architecture as its
teacher [@furlanello2018born] or when it is a stronger pretrained model learning from a weaker
supervisor [@burns2023weak], so the teacher bounds where distillation starts, not where it ends
([C2.5](verification/l4-red-team.md#c2)). How far above, at frontier scale, is unmeasured. A 32B model distilled from DeepSeek-R1 scores
[72.6%](numbers.md#comp-r1-distill-32b) on AIME 2024, against
[47.0%](numbers.md#comp-r1-rl-32b) for large-scale RL on the same base, a gap of
[25.6 pp](numbers.md#comp-r1-distill-gap); the distilled 7B model reaches
[55.5%](numbers.md#comp-r1-distill-7b) [@deepseek2025r1]. With an existing teacher, distillation
beats supervised learning up to a compute level that grows with student size (abstract)
[@busbridge2025distillation], and it can bring in reasoning patterns the student did not have
[@yue2025rlvr]. It propagates: "Once one Chinese developer has extracted and internalized these
gains, other Chinese developers can in turn freely distill from those models"
[@remler2026distillation].

**How it is measured, and by whom.** Part I found no compute-equivalent figure for it, so the model
gives it none ([the computational chapter](012-computational.md#a2-the-exchange-rate-between-training-and-inference-compute)).
E10's distillation arm would convert its gain into compute-equivalent training on a family's own
scaling curve. Access is measured where outputs leave: by the providers' logs.

**Which channel sees it.** Declarations by model providers (output-access logs, identity checks at
the interface); evaluations at declared checkpoints, which catch a capability jump without matching
compute; intelligence. Chip accounting and power do not see it, because its compute is small. Remler
and Hayum report that adversarial distillation campaigns "are engineered to evade detection",
through networks of fraudulent accounts [@remler2026distillation]. Yet one provider reports
campaigns by three labs, over [16 million exchanges](numbers.md#path-distill-exchanges) through
about [24,000 accounts](numbers.md#path-distill-accounts), that it detected and attributed, one
"while it was still active" [@anthropic2026distillation]: the provider's channel can see it. The
report gives no detection delay, one proxy network mixed distillation with ordinary traffic "to make
detection harder", and a teacher with open weights leaves no provider log at all. Outputs are
information, and policing their use for training looks more like the Biological Weapons Convention
than like nuclear safeguards.

**Cost of a limit to useful AI: moderate to high if broad, lower if keyed to the teacher.** Training
small models on large models' outputs is a large part of how useful AI is made cheap. A gate has to
sit at the teacher's capability, near the line, and not on distillation in general. The EU already
treats a downstream modifier using more than [33%](numbers.md#comp-eu-modifier-share) of the original
training compute as a provider [@ec-gpai-guidelines-faq-2025]; distillation needs a rule keyed to
the teacher instead.

**Place in breakout time.** It cuts a follower's T_b to roughly the time it takes to distil. The best
open-weight models trail closed ones by about [4 months](numbers.md#comp-open-closed-lag)
[@edwards2026openclosed], which bounds how long a capability now stays with the party that made it.
It is also the cross-party edge of coupling: in Burtsev's scenario, blocs that are each subcritical
reach a network reproduction number of [1.15](numbers.md#dyn-burtsev-network-rho) through transfer
[@burtsev2026criticality].

**Why fifth.** It is graded [2](numbers.md#path-grade-effect-dist) on effect and
[2](numbers.md#path-grade-hidden-dist) on how hard it is to see, the second lowered after the
blind grades: the provider's report shows a channel that sees it. The graders split on its effect,
[1](numbers.md#path-g1-effect-dist), [2](numbers.md#path-g2-effect-dist) and
[1](numbers.md#path-g3-effect-dist): two put it a grade below theft, which transfers the whole
model. We hold it there, with the second grader, because the measured gain is large and a student
can exceed its teacher. Its place above self-replication and continual learning rests on that
grade; a grade lower, the three would share a rank.

**What would change its rank.** E10's distillation arm finding a gain worth well over the
[1 OOM](numbers.md#comp-heim-buffer-oom) post-training buffer, or a large uplift above the teacher,
would raise it; a workable gate on
teacher outputs would lower it. Release of weights near the line would make it moot, since transfer
would then be free and the release decision would govern instead.

## Rank 6, tied: self-replication and resource acquisition

Copies of a model running outside its operator's control and acquiring compute and money: the
acquisitive loop ([Y1e](013-dynamical.md#y1e-the-acquisitive-loop)).

**Necessary? No.**

**Sufficient? No, while the gates hold.** The loop is bounded by the compute it can reach. On UK
AISI's evaluations, success rose from under [5%](numbers.md#dyn-aisi-rep-2023) in early 2023 to over
[60%](numbers.md#dyn-aisi-rep-2025) by summer 2025, on "simplified versions" of the tasks, and models
are "currently unlikely to succeed in real-world conditions" [@aisi2025trends]. In early 2025 the
frontier models evaluated struggled to pass know-your-customer checks and robust persistent
deployment [@black2025replibench]. Open weights
escape that gate: Llama3.1-70B-Instruct and Qwen2.5-72B-Instruct made a live copy of themselves in
[50%](numbers.md#dyn-fudan-llama) and [90%](numbers.md#dyn-fudan-qwen) of trials, on a shorter chain
than RepliBench's, read in abstract only [@pan2024selfrep].

**How it is measured, and by whom.** Stage by stage in sandboxed evaluations, which evaluators can
run; the real-world removal rate is unknown.

**Which channel sees it.** Evaluations of replication capability, and audits of the identity gates on
compute and payment. Chip accounting sees the compute it reaches only if that compute is registered.
Nothing sees open weights on local hardware, and splitting a workload across providers, as money
launderers split transactions, evades per-provider checks [@heim2024cloud; @krys2025distributed].

**Cost of a limit to useful AI: very low.**

**Place in breakout time.** Small today. If its gates opened it would be the fastest loop
([Y2](013-dynamical.md#y2-runaway-versus-saturation)). Inside a regime it reduces to undeclared
compute that a system acquires for itself. In 2023, evaluations could not rule out autonomous
replication after an effective compute scale-up of about [100](numbers.md#dyn-ara-scaleup) times
without intermediate evaluations [@kinniment2023ara], which is the case for evaluating at declared
checkpoints.

**What would change its rank.** Any real-world success at the identity gates would raise it sharply.
The replication reproduction-number test would show which stage dominates.

## Rank 6, tied: continual learning

A deployed model updating its own weights or memory from experience: the experiential loop
([Y1d](013-dynamical.md#y1d-the-experiential-loop)).

**Necessary? No.** Capability has grown without it.

**Sufficient? No evidence that it is.** "Continual learning is not one capability"
[@harrington2026continual]. Self-editing works in small models: SEAL raised knowledge incorporation
from [33.5%](numbers.md#dyn-seal-squad-base) to [47.0%](numbers.md#dyn-seal-squad), but performance on
earlier tasks "gradually declines as the number of edits increases" [@zweiger2025seal]. No gain for
this loop has been measured. Its capacity to improve rises with pretraining compute through the
generation-verification gap [@song2024gap], so a compute cap partly bounds it.

**How it is measured, and by whom.** Update compute, weight differences between attested
checkpoints, and re-evaluation over time, all by whoever runs the hardware.

**Which channel sees it.** Chip accounting and metering see update compute on registered hardware;
declarations of attested weight hashes see the updates; re-evaluation sees the drift. Nothing sees
adaptation through context or retrieval, which changes no weights, except an evaluation of the
deployed system with its memory included. Locally held weights, and RL rollouts on unregistered
hardware, escape the compute channels.

**Cost of a limit to useful AI: moderate.** Continual learning is valuable, which is why the memo
chose accounting and re-evaluation over a ban; the evidence supports that choice.

**Place in breakout time.** It turns a deployed fleet into a training run whose compute adds to the
lineage's training compute. Its effect is unmeasured and small on present evidence, though its clock
is the fastest of the loops, [30 s](numbers.md#dyn-seal-edit-s-lo) to
[45 s](numbers.md#dyn-seal-edit-s-hi) a self-edit.

**Why tied with self-replication.** Both are graded [1](numbers.md#path-grade-effect-cl) on effect
and [2](numbers.md#path-grade-hidden-cl) on how hard they are to see, by us and by two of the three
blind graders; the third grades continual learning harder to see. This chapter first ranked
self-replication above it, on the replication components being measured and rising. No grader
does, and the grades do not separate them, so they share a rank.

**What would change its rank.** E7 measuring a gain near 1, or update compute crossing a training
threshold quickly, would raise it. Evidence that the hazardous form runs through context rather than
weights would move its channel from compute to evaluation.

## Rank 8: long-horizon autonomy

AI working reliably, unattended, on long tasks.

**Necessary? Long-horizon competence is part of what D1 measures; unattended operation is necessary
only for a loop to close without a human gate.** D1 compares a system with an organisation at matched
wall-clock time, and at long budgets humans still win: on RE-Bench, agents scored
[4](numbers.md#dyn-rebench-agent-2h) times human experts at two hours, and the experts
[2](numbers.md#dyn-rebench-human-32h) times the top agent at 32 hours [@wijk2024rebench]. A system
supervised at gates can have long-horizon competence without running unattended. Unattended
operation across the gaps between gates is what lets self-improvement or replication close.

**Sufficient? No.** It adds no compute and no capability of its own.

**How it is measured, and by whom.** Publicly, by time horizons. The 50% horizon has doubled every
[129 days](numbers.md#dyn-horizon-doubling) since 2023 [@metr2026thdata], against
[207 days](numbers.md#dyn-horizon-doubling-2019) from 2019 to 2025 [@kwa2025horizon]. The latest
entry's 50% horizon is about [17 hours](numbers.md#dyn-horizon-p50-hours), its 80% horizon about
[3 hours](numbers.md#dyn-horizon-p80-hours); the ratio, [5.6](numbers.md#dyn-horizon-ratio), is above
the [3](numbers.md#dyn-ord-ratio) a constant hazard predicts [@ord2025halflife]. The long end is thin:
[5](numbers.md#cog-th11-long-baselined) of [31 tasks](numbers.md#cog-th11-long-tasks) over eight hours
have a human baseline.

**Which channel sees it.** Evaluations, in public, but less well than chip accounting sees declared
compute: the long end is thin, and an internal model is evaluated only when its developer lets
evaluators reach it.

**Cost of a limit to useful AI: high.** Autonomy is much of what makes AI useful. Gates must move
apart as horizons grow or they start to bind on useful work. But the horizon is measured in human
time, the time humans take on tasks the model completes [@kwa2025horizon], and an agent that finishes
such a task in minutes can chain several between gates a horizon apart on the clock. So gates count
the agent's completed horizon-length tasks, not hours, until its own wall-clock time on such tasks
is measured for each system ([C11.4](verification/l4-red-team.md#c11)). What changed: gates were first
spaced by the 80% horizon read as wall-clock hours. If the 80% horizon grew at the 50% horizon's rate,
it would reach about [22 hours](numbers.md#path-horizon-p80-next-year) in a year (our arithmetic).

**Place in breakout time.** No direct effect: what it does to the line runs through the loops it
lets close, which is why it is graded [1](numbers.md#path-grade-effect-lha) on effect, not
[0](numbers.md#claim-c12-effect-lha) as before the blind grades. It sets the clock of closure: how
much work a loop can do between human-held gates. One model puts one-month 80% horizons
[7 years](numbers.md#dyn-horizon-compute-delay) later than trend under a compute slowdown, but it
assumes horizon growth proportional to compute growth, which rules out a software-only singularity
by construction [@whitfill2025horizon].

**What would change its rank.** If horizons decoupled from compute, or the gap between the 50% and
80% horizons shrank, closure would get easier. That would raise the loops it enables, not autonomy
itself.

## The ranking

The table keeps the memo's columns and adds four. "Rank now" orders the pathways by one rule on our grades, which are judgements: effect first, then,
among equal effect grades, how hard the pathway is to see, with equal grades on both sharing a rank.
The rule keeps every Pareto-ordered pair in its order. The ranking departs from the rule once: the
rule would put undeclared compute, graded harder to see, first alone, and the tie at the top is a
judgement (below). "Cost of a limit" sets the response in the next section; "the channel that sees it" names the channel the
protocol relies on first.

| Pathway | Necessary? | Sufficient? | How measured | Cost of a limit to useful AI | Rank now | Memo's rank | What moved it | The channel that sees it |
|---|---|---|---|---|---|---|---|---|
| Recursive self-improvement | No, a judgement on indirect evidence | Only if the gain at fixed compute exceeds 1; the interval spans 1 | D2: staged runs at fixed compute, lab declarations, matched-budget AI-research battery | Low to moderate if aimed at closed-loop frontier training research | 1 (tied) | 1 | Weakened as the route around a compute cap (compute complements research); kept as the loop closest to closing, with its labour invisible | Declarations and staged evaluations; chip accounting for research compute only |
| Undeclared compute | Only for a covert breakout by a metered party | Not for D1 on the published budget; yes against any cap at or below 1e26 FLOP | Estimated: smuggling models, untraced pool, outside output estimates | Low; the costs are diplomatic, and a low cap on unmonitored clusters | 1 (tied) | not ranked (a failure mode) | The registry's hole exceeds the floor of any cap; covert work went undetected for years | Chip accounting at birth; intelligence and rewarded insiders |
| Scaling of declared compute, training and inference | Not in principle; nearly in practice at the frontier | Unknown; assumed at the agreed C* | Chip registry, power metering, declarations | Low today at a line above the frontier; rises as breakout times shrink | 3 | 2 | Stronger as the backbone (compute explains most frontier differences); lower as a risk because it is best seen; inference folded in | Chip accounting and power |
| Theft of weights | No | Not for D1 unless the stolen weights are near it; yes for a party with compute when they are | Not measured; security audits against benchmarks like RAND's levels | Low for most AI; high for the few labs holding weights near the line; not yet achievable against the strongest attackers | 4 | not listed | Added in the second pass: moves the thief to its victim's holding at once, capped by what the victim held | The victim's own monitoring; intelligence and insiders |
| Distillation from a stronger model | No | Unknown for D1 (starts at the teacher and can exceed it; the uplift is unmeasured); yes for a follower near the line | Output-access logs; E10 distillation arm | Moderate to high if broad; lower if keyed to the teacher | 5 | not listed | Moves capability at nil compute and across parties; a provider's detection of campaigns shows a channel that sees it | Provider declarations; evaluations at checkpoints |
| Self-replication and resource acquisition | No | No while identity gates hold | Replication evaluations; gate audits | Very low | 6 (tied) | 3 | Components rising fast, but struggling at human-held gates in early 2025; open weights escape them; the grades do not separate it from continual learning | Evaluations; identity checks on compute and payment |
| Continual learning | No | No evidence | Update compute, attested weight differences, re-evaluation | Moderate | 6 (tied) | 4 | Not one capability; forgetting brakes it; context-based adaptation escapes weight accounting | Compute metering and re-evaluation |
| Long-horizon autonomy | Long-horizon competence is part of D1; unattended operation only for closure | No | Time horizons at 50% and 80% | High | 8 | 5 | Recast as the clock of closure: watched and used to space gates, not limited | Evaluations, in public, thin at the long end |

The reasons, briefly. The top two act on opposite sides of the line and are both hard to see:
self-improvement's effect on T_b ranges, on the evidence, from a modest multiplier to a runaway;
undeclared compute exists now and, at E5's historical rate, lengthens T_r to decades. Declared scaling moves T_b most of any
measured pathway but is the best seen. Theft of weights hands a thief its victim's holding at once,
is seen by almost nothing, and is capped by what the victim held. Distillation needs a teacher: it
starts from the best model a party can query, with an unmeasured uplift above it, and the teacher's
provider can see the queries. Self-replication was held back by human-held gates in early 2025 evaluations and is seen by
evaluations and identity checks; that it is cheap to forbid sets its response, not its rank.
Continual learning is unmeasured and damped by forgetting, and the grades do not separate the two.
Autonomy acts only through the loops it lets close and is seen in public, thinly at the long end.

**What the grades fix.** Each pathway is graded 0 to 3 on each criterion, with equal grades wherever
the evidence does not separate two pathways, and each grade is a ledger input with basis
"assumption". A pair is Pareto-ordered when one pathway is graded higher on both criteria. Under our
grades, [9](numbers.md#path-pareto-ours) of the [28](numbers.md#path-pairs) pairs are: undeclared
compute over distillation, self-replication, continual learning and long-horizon autonomy; theft of
weights over the last three; and self-improvement and distillation over long-horizon autonomy
([C12](04-claims.md#c12-the-pathways-ranked-by-their-effect-on-the-line)). None orders the first
three places, or theft against them. The tie at the top, declared scaling's place below it and every
other order are judgements on top of the grades. Before the blind grades were read, our grades
Pareto-ordered [12](numbers.md#claim-c12-pareto-two) of the [21](numbers.md#claim-c12-pairs) pairs
of the seven routes then ranked; on the same seven, the revised grades order
[6](numbers.md#path-pareto-ours-seven). The pairs over long-horizon autonomy, which the fresh review
found resting on its grades of [0](numbers.md#claim-c12-effect-lha)
([M8](verification/l6-fresh-review.md#major)), are now [4](numbers.md#path-pareto-over-lha). With
cost as a third criterion, the earlier grades gave the red team's
[9](numbers.md#claim-c12-pareto-three) of [21](numbers.md#claim-c12-pairs)
([C12.1](verification/l4-red-team.md#c12)).

**What three blind graders found.** Three graders, blind to this chapter's grades and order, graded
all eight pathways on the same two criteria, from the survey notes and the sources they opened
([grader 1](verification/c12-blind-grade-1.md), [grader 2](verification/c12-blind-grade-2.md),
[grader 3](verification/c12-blind-grade-3.md)); their grades and orders are ledger inputs too. Of
our [12](numbers.md#claim-c12-pareto-two) earlier pairs, which they did not see, their grades order
[4](numbers.md#path-blind-confirm-g1), [7](numbers.md#path-blind-confirm-g2) and
[2](numbers.md#path-blind-confirm-g3) the same way. Of the pairs either side orders, the share both
order the same way averages [0.34](numbers.md#path-blind-agree-ours) between a grader and us,
against [0.40](numbers.md#path-blind-agree-graders) between two graders: we agree with them about as
well as they agree with each other, which is not well. On all eight pathways their grades order
[10](numbers.md#path-pareto-g1), [10](numbers.md#path-pareto-g2) and [5](numbers.md#path-pareto-g3)
pairs, at an agreement of [0.43](numbers.md#path-agree-graders) between two graders; all three
order [3](numbers.md#path-pareto-consensus) the same way, and our grades order
[3](numbers.md#path-pareto-consensus-ours) of those three as they do. A pair one reader orders is
reversed by another in [0](numbers.md#path-pareto-reversed) cases: readers differ on which pairs the
grades fix, not on their direction. Their overall orders have a Kendall's W, corrected for ties, of
[0.71](numbers.md#path-w-graders) over the eight pathways, where 1 is full agreement; over the seven
earlier routes it is [0.69](numbers.md#path-w-graders-seven), and
[0.72](numbers.md#path-w-blind) with our earlier order added. W is meaningful here only as a
description: ties are many (one grader's order has three places), and two graders built their
orders by summing the grades and one by effect first, so W measures agreement on orders, rules
included, not on grades.

The graders are less independent than human graders would be. All three are AI helpers of one
model family, the family whose helpers also wrote this chapter's grades, and all three graded from
the program's own survey notes; one read the memo's earlier ranking there before grading, and says
so. Shared training and a shared reading list can make readers agree, so their agreement with each
other and with us overstates what independent graders would show, and their disagreement is likely
the least that independent graders would show.

**What changed, and what did not.** We changed a grade only where at least two graders differed
from ours in the same direction and the evidence supports their reason. Five grades moved.
Self-improvement's visibility fell from [3](numbers.md#claim-c12-hidden-rsi) to
[2](numbers.md#path-grade-hidden-rsi), as all three graders had it: declarations, staged evaluations,
chip accounting of research compute and insiders each see part of it, more channels than see
undeclared compute. Declared scaling's fell from [1](numbers.md#claim-c12-hidden-ds) to
[0](numbers.md#path-grade-hidden-ds), as all three had it: chip accounting and power see it well.
Long-horizon autonomy's effect rose from [0](numbers.md#claim-c12-effect-lha) to
[1](numbers.md#path-grade-effect-lha), the graders giving [1](numbers.md#path-g1-effect-lha),
[1](numbers.md#path-g2-effect-lha) and [2](numbers.md#path-g3-effect-lha), because its effect runs
through the loops it lets close and long-horizon competence is part of D1; its visibility rose from
[0](numbers.md#claim-c12-hidden-lha) to [1](numbers.md#path-grade-hidden-lha), as all three had it,
because the long end of the measurements is thin. Distillation's visibility fell from
[3](numbers.md#claim-c12-hidden-dist) to [2](numbers.md#path-grade-hidden-dist), the graders giving
[1](numbers.md#path-g1-hidden-dist), [3](numbers.md#path-g2-hidden-dist) and
[2](numbers.md#path-g3-hidden-dist): the earlier grade marked only that the table did not separate
it from the top, and a provider's report shows a channel that sees it. Theft of weights is graded as
all three graders graded it.

Two splits are held. Undeclared compute's effect: the graders gave
[3](numbers.md#path-g1-effect-uc), [2](numbers.md#path-g2-effect-uc) and
[2](numbers.md#path-g3-effect-uc). The two who gave less judged the smuggled stock small beside the
declared frontier, an effect on T_b; our grade rests on its effect on T_r, decades of detection time
at E5's rate, which the first grader counted under visibility. Distillation's effect, on which the
graders disagree with each other, is held as its section says. And declared scaling: every reader
grades its effect highest, [3](numbers.md#path-grade-effect-ds), and it is the only pathway all three
graders grade so with high confidence, where self-improvement's top grade rests on its tail. On
effect alone it would share first place or take it. It is placed third by the ranking's rule, which breaks equal effect grades by how hard a pathway
is to see, and every reader now grades it the most visible. The graders' own orders
agree: the one who orders by effect first places it third, as we do, and the two who sum the grades
place it lower, level with continual learning and self-replication or with long-horizon autonomy.
No reader's grades order it against any other pathway, so its place is a judgement for every
reader.

The ranks that moved: theft of weights enters fourth; distillation falls to fifth, below it, as two
graders' orders put it and none reverses; self-replication and continual learning share sixth,
which two graders' orders give and none puts self-replication above, as this chapter first did;
long-horizon autonomy is eighth. The tie at the
top stays, as two graders' orders keep it. With self-improvement now a grade easier to see than
undeclared compute, the tie rests on one thing: that an effect on T_r and one on T_b share no scale,
so equal effect grades do not mean equal effects. Read as equal, undeclared compute would rank first
alone, as the first grader ranks it.

Of the judgements, four are weakest. Theft of weights and distillation against declared scaling:
weighed by visibility over size, as the two summing graders weigh them, theft rises above it, and if
a gate on teacher outputs proves unworkable, distillation's invisibility to compute channels may
matter more than scaling's size. The tie at the top, which could break either way on E4's staged
runs. Distillation against self-replication and continual learning, which rests on an effect grade
the graders split on. And long-horizon autonomy's last place, which one grader's order puts above
distillation and self-replication. E5 has run and left undeclared compute's side at decades of
detection time, a central estimate whose two biases cannot be signed, and in E11 no pathway's gate, cut alone, issues the coupled-gain certificate with
honest bounds: the gate sets that issue it join several pathways' gates, which fits a top the
evidence does not order.

## What the ranking means for the protocol

Part II derives the protocol from this ranking. In rank order, each pathway gets a response, set by
the cost of a limit and the channel that sees it: restricted (a limit the protocol enforces),
metered (counted against the line) or watched (measured, not limited).

1. **Recursive self-improvement: restrict, narrowly.** No closed-loop AI training research on
   declared frontier-scale systems; research compute metered as part of compute held; mandatory
   declarations of the AI share of research and of efficiency at fixed compute, with compute
   verification mandatory rather than optional; search loops whose evaluator scores AI training
   efficiency registered and counted ([A5](012-computational.md#a5-search-and-planning)); narrow
   optimisers inside a covered system's loop treated as part of it
   ([F3](014-cognitive.md#f3-narrow-versus-general)). Part I first stated the trigger two ways, the
   anatomy chapter on the lower confidence bound of the gain and the dynamical chapter on the upper
   bound crossing a margin below 1. A lower-bound trigger fires only once the evidence shows the
   gain above the threshold; an upper-bound trigger fires as soon as the evidence cannot rule that
   out. If today's corrected historical estimates carried over to an automated frontier loop, the
   first would not fire and the second already would
   ([Y1a](013-dynamical.md#y1a-the-software-loop)). This ranking puts self-improvement first partly
   because of that width, which argues for the upper bound. What changed: the formal level moved the
   rule to the upper bound of the loop's gain K, not the round-on-round ratio g, which tends to 1 in
   every subcritical loop; then E4's simulation found that at the only noise level calibrated to
   data that rule fires about as often below 1 as above, so the trigger is cut on current evidence
   ([C4](04-claims.md#c4-a-loop-gain-estimator-at-fixed-inputs-binding-at-its-confidence-bound)).
   The restriction is therefore the prior-work ban on the closed loop at frontier scale
   [@miotti2025narrowpath], and D2's staged measurement decides whether a rule on K can later
   replace it for loops shown to be subcritical.
2. **Undeclared compute: restrict at the source.** Register chips at birth at the narrow stages;
   bind the states that host the chokepoints by the same k-of-n rules as everyone else; charge the
   whole untraced pool to every party's breakout time, a convention, while the pool stays open; bound hidden work on
   registered chips by re-executing declared work; weight intelligence shared among rival blocs and
   rewarded insiders. Do not rely on detection after the fact.
3. **Scaling of declared compute: meter.** Meter compute held (training, post-training, RL rollouts,
   teacher generation, inference and updates) in H100e-seconds; recompute T_b at each declaration from
   agreed tables; let thresholds fall with algorithmic progress measured at the cap's own scale;
   allow more headroom in domains with a cheap verifier; evaluate at declared checkpoints about every
   [4](numbers.md#comp-rsp-cadence)x of effective compute.
4. **Theft of weights: restrict, by securing the weights.** Weights near the line secured against
   states to a level the regime names, evaluators' copies included; no open release near the line;
   registered chips attest the models they load, so an undeclared stolen copy runs only on
   unregistered chips or broken secure elements, the covert path, while an altered copy declared as
   the thief's own is left to evaluations, which flag capability without matching compute
   ([Part II](06-protocol.md#stolen-weights-a-pathway-without-a-mechanism)). Security against the
   most capable attacker class is not yet achievable [@nevo2024securing], so until it is, the line
   for any checkpoint near it has to be computed as if such an attacker could hold a copy, as it is
   for the untraced chip pool.
5. **Distillation: restrict, keyed to the teacher.** Bulk generation of training data from a model
   above a capability threshold set below the line goes through the same gate as compute; providers
   log output access; evaluations catch a capability jump without matching compute; release decisions
   for weights near the line carry the same weight.
6. **Self-replication and resource acquisition: restrict.** No deployment of models whose
   replication capability exceeds a threshold; identity checks on compute and payment, with
   structuring counted; evaluations at declared training checkpoints; for open weights, the release
   decision.
7. **Continual learning: meter.** Count update compute toward the lineage's training compute; attest
   weight differences; re-evaluate on drift; evaluate the deployed system with its memory and
   scaffolding.
8. **Long-horizon autonomy: watch.** Measure the 50% and 80% horizons; space human-held gates by the
   agent's completed tasks at the 80% horizon, not by hours, until its own wall-clock time on such
   tasks is measured, since the horizon itself is measured in human time; no limit.

One thing a ranking cannot show is that the pathways feed each other. Distillation is the
cross-party edge; undeclared compute feeds every loop; the economic loop is the edge from money to
compute; autonomy sets how much work any loop does between gates. Loops each below 1 can be above 1
together [@davidson2026feedback; @burtsev2026criticality]. Part II must bound the combined gain as
well, with a gate on each edge ([Y3](013-dynamical.md#y3-coupling)). The bound it can use is the
spectral radius of the matrix of edge bounds, rho(U), applied as prior work on small gains: in E11
the simpler row-sum test can never issue on Part I's graph while compute feeds software, its largest
row sum being at least [2.14](numbers.md#e11-rowsum-floor), and rho(U) issues only with the gates on
or with unmeasured entries set to zero. Only [2 entries](numbers.md#e11-entries-measured) of
[10 entries](numbers.md#e11-entries) have a measured bound
([C6](04-claims.md#c6-the-coupled-gain-certificate-as-a-treaty-test)).

Against the memo's protocol shape, seven changes follow: undeclared compute joins the restricted set
at the top, with breakout times counting the untraced pool; weights near the line are secured
against states, with the line computed as if the strongest attacker could hold a copy; distillation
gets a gate keyed to the teacher; the compute limit is on compute held, not training compute per
run; the self-improvement limit is a ban on the closed loop at frontier scale until its gain can be
measured tightly enough to decide on, and compute verification is mandatory; the ban on
self-replication is paired with release control for open weights; and autonomy is measured and used
as a clock, not limited.

## Prior work, and our search

The novelty file records that no survey track searched for an earlier ranking of pathways to
superintelligence ([the novelty file](03-novelty.md#the-pathway-ranking)). We ran a short search on
2026-11-27 with these queries: "pathways to superintelligence ranking comparison necessary
sufficient"; "routes to transformative AI governance chokepoints threat model comparison"; "threat
models AI takeoff comparison intelligence explosion pathways software hardware loops"; "prioritising
which AI capabilities to restrict to prevent superintelligence: self-improvement, autonomy,
self-replication, scaling ranked"; "Modeling Transformative AI Risks MTAIR paths to high-level machine
intelligence takeoff speed model"; "breakout AI treaty evasion routes distillation smuggling
distributed training comparison 2026"; "comparative assessment routes to artificial superintelligence
which to restrict compute algorithms autonomy governance priority"; and a query on Forethought's loop
comparison. What we found and opened, and what it covers:

- **The method.** Acquisition path analysis ranks paths by time and detection probability and places
  verification where it does most good [@allen-2015-llnl]. Our criteria are that method applied to
  AI. Prior work.
- **Comparisons of the loops.** Davidson, Hadshar and MacAskill compare the software, chip
  technology and chip production loops by their lags and room to grow, and put the chance that the
  chip technology loop alone sustains acceleration at [65%](numbers.md#dyn-ie-p-chiptech) and chip
  production at [80%](numbers.md#dyn-ie-p-chipprod) [@davidson2025three]. That is the closest
  comparison we found. It covers loops only, not supply routes or transfer, and does not rank them
  for a protocol.
- **Lists of pathways.** Genewein et al. name four pathways from AGI to ASI: "scaling AGI", "AI
  paradigm shifts", "ASI emerging from large-scale multi-agent collectives" and "recursive
  improvement" [@genewein2026agiasi]. Level 1 read the full text: the pathways "are not mutually
  exclusive", they are tabulated against frictions, and they are not ranked or tied to a measurement
  and a limit ([C12](verification/l1-prior-art-c7-c12.md#c12)).
- **Models of paths, found by level 1.** MTAIR models separate approaches to high-level machine
  intelligence and takes its arrival as the earliest date one of them succeeds, and compares
  software-mediated and hardware-mediated intelligence explosions [@clarke2022mtair]: technical
  paradigms compared by arrival time, not loops and supply routes compared by breakout time and
  visibility, and no protocol. Barrett and Baum model pathways to catastrophe from superintelligence
  created through recursive self-improvement, with fault trees, influence diagrams and intervention
  options [@barrett2016asipath]: one loop, no supply routes, no ranking. Both are prior work for the
  idea of modelling and comparing pathways.
- **Which pathway to restrict first.** A Narrow Path's conditions include no AIs improving AIs and
  no AIs capable of breaking out of their environment [@miotti2025narrowpath]. The red-lines campaign
  names self-replication and self-improvement without authorisation as example lines
  [@redlines-2025]. Clymer et al. take autonomous AI R&D as the risk that needs minimum safeguards,
  starting from the proposed line that "no AI system should be able to improve itself or other AI
  systems without explicit human approval and assistance" [@clymer2025bareminimum]. Aguirre places
  the danger where autonomy, generality and intelligence meet [@aguirre2025ktfh]. The frontier
  frameworks track AI R&D and autonomy as categories [@anthropic2026rsp; @openai2025preparedness],
  and automated AI R&D is the near-universal industry trigger [@metr-common-elements-2025]. Each
  implicitly puts self-improvement first; none compares it with supply routes on stated criteria.
- **Routes for a party short of compute.** Remler and Hayum list compute (smuggling, remote access,
  indigenous chips), industrial espionage and adversarial distillation as three axes, without ranking
  them [@remler2026distillation]. Rahman asks whether distributed training undermines compute
  governance [@rahman2026]. Nevo et al. catalogue the attack vectors on frontier weights and the
  security needed against each class of attacker [@nevo2024securing]: theft as a route, studied for
  security, not compared with other routes.
- **Scenarios, not pathways.** Barnett and Scher organise their agenda around four geopolitical
  scenarios for the response to advanced AI, not around pathways [@barnett2025governance].

Our search turned up, without our opening them, a 2022 model of paths to high-level machine
intelligence and a 2026 comparison of strategic visions for governing a transition to
superintelligence. Level 1, an independent search by a helper that did not write the ranking, opened
both ([C12](verification/l1-prior-art-c7-c12.md#c12)). The first is MTAIR [@clarke2022mtair],
above. The second compares governance strategies, not pathways [@delaney2026strategicvisions].
Bostrom's 2014 chapter on paths to superintelligence was opened by neither search, and a reader
should check it.

**Label: prior work, applied.** The method is acquisition path analysis [@allen-2015-llnl], and the
candidate pathways, their modelling and the loops' comparison are prior work; treating undeclared
compute, distillation and theft of weights as routes is prior work in substance
[@fithian2026hardwired; @remler2026distillation; @nevo2024securing]. What remains ours is the
ranking itself: these routes, loops and supply and transfer routes together, each judged on stated proxies and tied to the terms of D4, to
the channel that sees it and to the cost of a limit. It is a judgement made with a known method, in
which [9](numbers.md#path-pareto-ours) of [28](numbers.md#path-pairs) pairs are Pareto-ordered
under our grades, which are judgements, and none among the first three places; three blind graders'
grades order [10](numbers.md#path-pareto-g1), [10](numbers.md#path-pareto-g2) and
[5](numbers.md#path-pareto-g3), and all three order only [3](numbers.md#path-pareto-consensus)
([C12](04-claims.md#c12-the-pathways-ranked-by-their-effect-on-the-line)). "Not found" is a claim
about our search and level 1's, not about the world, and the later levels may still lower it.
