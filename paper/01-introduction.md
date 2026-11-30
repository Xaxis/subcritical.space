# Introduction

Public statements now call for a prohibition on developing superintelligence, or for red lines on
AI, but leave undefined what is to be prohibited [@fli-superintelligence-statement;
@redlines-2025]. This paper asks what such a prohibition would have to trigger on, and how compliance
could be verified among parties that do not trust each other, while AI that is useful stays allowed
and keeps improving. Its answers are mostly negative. It is the written account of an open research
program, Subcritical. Its numbers come from the program's public model, many of them from design
choices or assumptions rather than measurements (the methods appendix gives each key input's status),
and its experiments rerun from public code with fixed seeds.

## What cannot yet be measured

No operational trigger exists yet. The paper moves the trigger from a capability threshold to a race
between two clocks, but the race is run against C\*, the effective compute agreed to reach the
endpoint, and no procedure yields C\* with a bounded error. Nor do today's data give:

- the drift rate of algorithmic efficiency near the frontier (E1);
- a loop-gain trigger: the estimator cannot tell a loop below 1 from one above 1 at the only
  calibrated noise, and an agent that withholds gain in a pattern silences it even on far tighter
  rounds (D2);
- a bounded response time, which the arms-control record lacks (E24);
- covert detection times other than transfers from weapons programmes, central estimates of decades
  (E5);
- a way to close the untraced chip pool: no historical rate of amnesty or registration would (E27),
  nor attrition while drift continues at any rate A3 gives (E28).

So the line can be evaluated only on the declared path, and under two conventions, which charge the
whole untraced pool to every party and give cloud compute and distillation no detection, no party
can be shown outside it today. That is a failure to certify, not a finding that every party is
inside; Part II shows the line once with the pool apportioned, to separate what the conventions
decide from what the evidence does. The protocol of Part II is the worked design that exposes these requirements.

## Why time is the axis

A capability threshold says where the danger lies, not whether a regime could stop a party that
approaches it. That depends on a race between two clocks: how fast a party could reach the endpoint
from what it holds (its breakout time, T_b), and how fast the regime could detect the attempt and
halt it (T_r = T_d + T_resp, the detection time plus the response time). A holding is inside the line
when T_b < m * T_r on some path the party could take, with a stated margin m. Definition D4 calls such
holdings weapons-grade: the term names a position against the line, not a property of the material
or a verdict on capability. Useful AI is defined only as what lies outside the line; while no
party can be shown outside it, useful AI is kept by an interim rule with no guarantee, at costs listed but not
estimated (Part II).

The time axis does not remove the capability threshold; it moves it into C\*, which cannot be
measured before someone reaches the endpoint and whose error neither a bound nor the margin covers.
D1, the endpoint, leaves its own parameters to agreement, and how far C\* moves with them is
unmeasured. A change of one order of magnitude (OOM) in C\* moves T_b by
[2.3 years](../research/numbers.md#comp-years-per-oom-ho) at fixed physical compute, [47%](../research/numbers.md#l6-oom-over-line) of the illustrative line of
[5.0 years](../research/numbers.md#prot-line-declared); a party whose compute
grows at the frontier's rate crosses one OOM in
[0.9 years](../research/numbers.md#frame-years-per-oom-growing). What the axis would buy, once the
parties agree C\*, is a quantity they can compute and audit from holdings, and a response time that
enters the test instead of being assumed.

The idea is old. It appears as timely detection in nuclear physical protection [@snell2007itc20] and
in Nitze's 1988 standard for effective verification [@hafemeister2008ctbt], and it has been stated
for AI in words and as a formula [@barnett2025governance; @gan2026clock].

## The approach

The work defines superintelligence and its mechanisms first, and derives the protocol from them.
Part I gives six operational definitions, among them the endpoint, breakout time and the line. It
then explains the mechanisms that form superintelligence from five perspectives (physical and
energetic, computational and algorithmic, dynamical, cognitive and functional, organisational and
economic), and ranks eight pathways by how much each moves the line and how hard it is to see. Part II
derives the protocol: a limit for each mechanism, its channel, what that channel cannot see, and its
cost to useful AI. Part III gives what can be proved, the experiments and the limitations, and appendices give the
methods, the proofs and the verification record. An H100-equivalent (H100e) counts compute in units of one H100's throughput. The appendix of labels and symbols lists every code and symbol the paper uses.

## What the paper offers

Twelve claims were put to six levels of verification, from an independent prior-art search to a
referee who had not seen the work; all six have run, the third only in part and the fifth resolved by
us but not re-reviewed. None passed all six,
none is new, and none remains a candidate: six are applications of prior work to AI and six were
downgraded to a design, a definition, a framing or a judgement (the verification record, an
appendix). What the paper offers is therefore a synthesis and a set of negative results. The synthesis is an
account of how superintelligence would form, drawn from prior work, and a line and protocol
assembled from credited parts, which show where those parts do not yet fit together.

The negative results come from the paper's experiments and proofs, and @tab:negative-results lists
them, with how strong each is and what would overturn it. Each names something a prohibition needs
that cannot yet be measured, or a guarantee that holds only under a condition nothing yet meets.
They matter beyond this programme because any rule that triggers on capability or compute and must
be verified among parties that do not trust each other, whether a treaty, a red line or a
developer's own threshold, needs what the line needs: an agreed point where danger starts, a time
by which an attempt is found, and a time by which it is stopped. The results say which of these the
public record cannot yet supply, and what measurement would supply each; none shows that a
prohibition is impossible. Two tests on real data support parts of the design: a licence verifier
ran over Bitcoin's whole header chain, though the rate floor it tested only added false stops
(E25), and a supply bound from chip-making capacity held for every chip sale and output observed
(E22).

Table: The paper's negative results, how strong each is, and what would overturn it {#tab:negative-results}

| Result | How strong | What would overturn it |
|---|---|---|
| No procedure yields C\*, the agreed effective compute that reaches the endpoint, with a bounded error, so no operational trigger exists yet (D3) | An argument from the definition: C\* cannot be checked against D1 until a system reaches D1, so no margin covers its error | A procedure that yields C\* with a stated error the margin can carry |
| No party can be shown outside the line today (C1, Part II) | A failure to certify, not a finding that any party would break out: it rests on two conventions chosen to be safe, the whole untraced pool charged to every party and no detection for cloud compute and distillation, and on a response time no record bounds | A count or agreed apportionment of the pool, a measured channel on cloud compute and distillation, and a bounded response time |
| Public data bound the drift of algorithmic efficiency only below the frontier, and widely (E1) | One public dataset, missing compute for most of the most capable models: the estimator is unstable on samples truncated on compute, and the sample with the most reliable compute estimates gives a wide interval | Compute estimates for the most capable models, and an estimator robust to truncation and to noise in compute |
| No loop-gain trigger works yet (D2, E4) | Simulation at the only noise calibrated on data, a proxy from a human training speedrun, where the rule fires almost as often on loops well below 1 as on dangerous ones; even on favourable rounds, a sandbagging agent that withholds part of its gain keeps it silent on most dangerous loops | A staged run on real rounds (E4(b)), together with elicitation that survives patterned withholding |
| The arms-control record bounds no response time (E24) | [8 findings](../research/numbers.md#e24-halt-findings) made inside a treaty, too few to estimate a high quantile whatever they showed; some were not halted within the sources' coverage | A drilled and timed decision by the licensors |
| Covert detection times are transfers from weapons programmes, not bounds (E5, E26) | The record holds only programmes found or disclosed in the end, and whether a larger footprint is found sooner cannot be signed, so no verdict that rests on these times holds in either direction | A detection rate measured for an AI channel against an evader |
| No amnesty or registration rate on record, nor attrition at any rate measured on accelerator fleets, would close the untraced chip pool (E27, E28) | [13 cases](../research/numbers.md#e27-recovery-cases), mostly firearms, a transfer to chips that is not measured; the pool's size is an assumed order of magnitude; attrition is measured on one fleet, whose GPUs carried a defect, to [5.7 years](../research/numbers.md#e28-record-years) of age | A count of the pool, or lifetimes past that span showing attrition that outruns drift |
| No certificate that the coupled loops are below runaway can issue today (C6, E11) | A count, not a test: [5 entries](../research/numbers.md#e11-entries-unbounded) of the loop graph's [10 entries](../research/numbers.md#e11-entries) have no bound | A measured bound on every entry |
| A training cap leaks in jumps, not at a constant rate (E18) | A substitute backtest on public frontier records; the lag of open behind closed models that it stands in for cannot be tested on public data | Public compute estimates for open and closed models over the same period |
| The line's guarantee is per attempt and needs more than a per-path test (Propositions 1.8 and 1.11, Corollary 1.6a) | Proved under stated assumptions and checked on random instances: an evader that moves progress between paths beats the per-path test, a line at launch speed fails against a run that absorbs drift, and attempts are bounded only by halts that delete progress and retire holdings; short arguments that may be known | An error in the proofs; for attempts, a verified deletion of progress |
| Superintelligence as D1 defines it cannot yet be measured (C10, E21) | No public battery compares a system with an organisation at matched budget, and each battery's crossover budget stops at its ceiling | A battery with organisational baselines and a ceiling the systems do not reach |
| A published proposition on racing under private information fails as stated at its own parameters (E6) [@emeryxu2024uncertainty] | A numerical reconstruction on a grid of types, matched by a second solver written from the paper alone; uniqueness is not settled, and the paper's proof appendix could not be opened | An equilibrium at those parameters that both solvers missed |

The protocol is a design, deployed nowhere and tested against no real adversary: not a defecting
state, a secret laboratory, a model that hides its capability, or an evaluation built to be gamed.
The experiments use public data, small models and simulation, and several that the claims depend on
have not run.
