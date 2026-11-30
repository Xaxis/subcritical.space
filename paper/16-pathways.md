# Which pathways lead there, ranked

A pathway is a route by which a party's holdings cross the line (D4), by shortening T_b or
lengthening T_r. It is necessary if no route to D1 avoids it within a regime's planning horizons,
and sufficient if it alone takes a holding across the line (the proofs appendix, after Corollary
6.5). Neither can be settled for
D1, since C\* is a convention (D3) and no system has reached D1, so every verdict below is a
judgement on proxies.

## Eight pathways and two criteria

To the five candidates first proposed, the perspectives added undeclared compute, distillation from
a stronger model [@deepseek2025r1; @remler2026distillation] and theft of weights [@nevo2024securing].
Inference-time search with a cheap verifier [@villalobos2023tradeoff] and the hardware and economic
loops fold into scaling, and distributed training into undeclared compute [@rahman2026]. The
criteria, fixed before the evidence, are how much a pathway moves the line and how hard it is to
see; the cost of a limit to useful AI sets the response (Part II), not the rank. Without agreed
weights, only pairs in which one pathway leads on both are ordered (Proposition 12.1): a partial
order, listed below. The ranks in @tab:pathways-ranking go further, as a judgement, by one rule: our effect grade
first, then, among equal effect grades, how hard the pathway is to see, with equal grades on both
sharing a rank. The table departs from the rule once: the rule would put undeclared compute, graded
harder to see than self-improvement, first alone, and the tie at the top is a judgement (below). The
table also gives each pathway's necessity, sufficiency, channel and response.

Table: The eight pathways, ranked by our graded judgement of their effect on the line, then of how hard they are to see, except the tie at the top {#tab:pathways-ranking}

| Rank | Pathway | Necessary? | Sufficient? | Seen by | Response |
|---|---|---|---|---|---|
| 1 (tied) | Recursive self-improvement | No, a judgement on indirect evidence | If its gain at fixed compute exceeds 1 | Declarations, staged evaluations | Restrict, narrowly |
| 1 (tied) | Undeclared compute | Only for a covert breakout | Not for D1; yes against any cap at or below [1e+26 FLOP](../research/numbers.md#phys-rahman-1e26-local) | Chip accounting, intelligence | Restrict at source |
| 3 | Declared scaling | Nearly, in practice | Assumed at the agreed C\* | Chip accounting, power | Meter |
| 4 | Theft of weights | No | Only if the weights are near D1 | Victim's monitoring, intelligence | Secure the weights |
| 5 | Distillation | No | Unknown for D1; yes for a follower near the line | Provider logs, evaluations | Restrict, keyed to the teacher |
| 6 (tied) | Self-replication and resource acquisition | No | Not while identity gates hold | Evaluations, identity checks | Restrict |
| 6 (tied) | Continual learning | No | No evidence | Metering, re-evaluation | Meter |
| 8 | Long-horizon autonomy | Its competence is part of D1 | No | Evaluations, thin at the long end | Watch |

## The reasons

**Recursive self-improvement** is judged not necessary: progress so far came from compute and human
research. Compute gave [60%](../research/numbers.md#comp-ho-compute-share-lo) to
[95%](../research/numbers.md#comp-ho-compute-share-hi) of pre-training performance gains on two
language-modelling benchmarks from 2012 to 2023 [@ho2024algorithmic], but only
[18%](../research/numbers.md#e1-compute-share-subset-min) to
[63%](../research/numbers.md#e1-compute-share-subset-max) of a broad capability index's growth
across E1's samples [@epoch2026aimodels; @epoch2025eci]; the two measure different outcomes, and
both leave a share to algorithms. Neither shows a route to D1 that avoids the loop, since D1 has not
been reached and past shares say nothing of the distance left. E9 puts its gain at fixed compute at
[0.25](../research/numbers.md#e9-lm-k-fixed); it would exceed 1, and so be sufficient, only if
compute's share of research input were below about [0.26](../research/numbers.md#e9-lm-share-crit),
a share no data identifies. Software efficiency has about
[12](../research/numbers.md#dyn-ie-software-oom) orders of magnitude of room to grow
[@davidson2025three]. Self-improvement's tail is the heaviest, and no physical channel sees its
labour.

**Undeclared compute** exists now. The untraced pool, an assumed
[1,000,000 chips](../research/numbers.md#phys-chips-unaccounted) [@koopmanschap2026gpu], would run a
[1e+26 FLOP](../research/numbers.md#phys-rahman-1e26-local) job in about
[2.9 days](../research/numbers.md#path-covert-days-1e26), though at fixed algorithms the stock
smuggled into one country would need [555 years](../research/numbers.md#prot-pool-years-fixed) to
reach the one published breakout budget [@juniewicz2026smuggling]. On a path only the historical
channels see, E5's detection times are decades (D4), central estimates under a transfer from weapons
programmes. They assume detection does not grow with intensity, though a run of days leaves a larger
footprint. The tie at the top sets an effect on T_r against one on T_b with no common scale, so it
is a judgement: if the two effects are read as equal, undeclared compute would rank first alone, as
one blind grader has it; two keep the tie.

**Declared scaling** is the largest measured driver: every reader, three blind graders and
ourselves, grades its effect highest. It is placed third by the rule above: it shares the top effect
grade and is the easiest of the three to see. No reader's grades Pareto-order it against any other
pathway, so the rule, a judgement, sets its place. **Theft of weights** copies the
trained model, so nothing has to be trained: a thief with compute like its victim's has its breakout
time moved to the victim's at once. No compute channel sees it, and security against the most
capable state attackers is not yet achievable [@nevo2024securing]. It is placed fourth because it
cannot carry anyone past what the victim held, as the three above can. **Distillation** needs a
teacher, though a student can exceed it, when trained with the same architecture as its teacher
[@furlanello2018born] or when it is a stronger pretrained model learning from a weaker supervisor
[@burns2023weak], and the teacher's provider can see the queries [@anthropic2026distillation].
**Self-replication** fails at the identity gates (D6), which open weights on local hardware never
meet [@pan2024selfrep]. **Continual learning** is not one capability [@harrington2026continual], and
forgetting brakes it [@zweiger2025seal]; the grades do not separate it from self-replication.
**Long-horizon autonomy** acts only through the loops it lets close.

## What the grades fix

Our grades, 0 to 3 on each criterion, are judgements entered in the ledger as assumptions. Under
them [9](../research/numbers.md#path-pareto-ours) of the [28](../research/numbers.md#path-pairs)
pairs are Pareto-ordered: one pathway is graded higher on both criteria. These pairs are the partial
order: undeclared compute over distillation, self-replication, continual learning and long-horizon
autonomy; theft of weights over the last three; and self-improvement and distillation over
long-horizon autonomy. No pair is fixed by evidence alone, since the grades are judgements, and none
orders the first three places, or theft against them. Three graders blind to our order graded all
eight; theirs order [10](../research/numbers.md#path-pareto-g1),
[10](../research/numbers.md#path-pareto-g2) and [5](../research/numbers.md#path-pareto-g3) pairs;
all three order only [3](../research/numbers.md#path-pareto-consensus) the same way, and our grades
order those [3](../research/numbers.md#path-pareto-consensus-ours) the same way. A pair one reader
orders is reversed by another in [0](../research/numbers.md#path-pareto-reversed) cases: readers
differ on which pairs the grades fix, not on their direction. The graders are AI helpers of the model
family that wrote our grades and read the same notes, so their agreement overstates what independent
graders would show. We moved a grade only where at least two graders differed from ours in the same
direction and the evidence supported them; so long-horizon autonomy's effect grade rose from
[0](../research/numbers.md#claim-c12-effect-lha) to [1](../research/numbers.md#path-grade-effect-lha).

**Prior work.** The method is acquisition path analysis [@allen-2015-llnl]. Comparing paths to
advanced AI by arrival time [@clarke2022mtair] and modelling pathways to superintelligence with
fault trees [@barrett2016asipath] are older; undeclared compute is counted as breakout capacity
[@fithian2026hardwired], distillation and smuggling are named routes [@remler2026distillation], the
routes to stolen weights are catalogued [@nevo2024securing], and the loops are compared
[@davidson2025three]. Bostrom's book, as its summaries report, compares paths to superintelligence
by feasibility and judges enablers, more hardware among them, by their effect on risk
[@bostrom2014fiveways; @grace2014srg3; @grace2014srg4; @grace2015srg27], an older judgement at
the level of technologies that bears on declared scaling's place. We did not open the book itself,
so our confidence in this reading is moderate. What remains (C12)
is the ranking of these eight routes together, a judgement under our grades.
