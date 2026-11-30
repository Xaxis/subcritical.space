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

- the drift rate of algorithmic efficiency (E1);
- a loop-gain trigger: the estimator cannot tell a loop below 1 from one above 1 at the only
  calibrated noise (D2);
- a bounded response time, which the arms-control record lacks (E24);
- covert detection times other than transfers from weapons programmes, central estimates of decades
  (E5);
- a way to close the untraced chip pool: no historical rate of amnesty or registration would (E27).

So the line can be evaluated only on the declared path, and under two conventions, which charge the
whole untraced pool to every party and give cloud compute and distillation no detection, every party
fails it today. The protocol of Part II is the worked design that exposes these requirements.

## Why time is the axis

A capability threshold says where the danger lies, not whether a regime could stop a party that
approaches it. That depends on a race between two clocks: how fast a party could reach the endpoint
from what it holds (its breakout time, T_b), and how fast the regime could detect the attempt and
halt it (T_r = T_d + T_resp, the detection time plus the response time). A holding is inside the line
when T_b < m * T_r on some path the party could take, with a stated margin m. Definition D4 calls such
holdings weapons-grade: the term names a position against the line, not a property of the material
or a verdict on capability. Useful AI is defined only as what lies outside the line; while every
party is inside it, useful AI is kept by an interim rule with no guarantee, at costs listed but not
estimated (Part II).

The time axis does not remove the capability threshold; it moves it into C\*, which cannot be
measured before someone reaches the endpoint and whose error neither a bound nor the margin covers.
D1, the endpoint, leaves its own parameters to agreement, and how far C\* moves with them is
unmeasured. A change of one order of magnitude (OOM) in C\* moves T_b by
[2.3 years](../research/numbers.md#comp-years-per-oom-ho) at fixed physical compute, more than the
illustrative line of [2.0 years](../research/numbers.md#prot-line-declared); a party whose compute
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
cost to useful AI. Part III gives what can be proved, the experiments, the verification record and
the limitations. An H100-equivalent (H100e) counts compute in units of one H100's throughput. The appendix of labels and symbols lists every code and symbol the paper uses.

## What the paper offers

Twelve claims were put to six levels of verification, from an independent prior-art search to a
referee who had not seen the work; all six have run, the third only in part and the fifth resolved by
us but not re-reviewed. None passed all six,
none is new, and none remains a candidate: six are applications of prior work to AI and six were
downgraded to a design, a definition, a framing or a judgement (Part III). What the paper offers is
therefore a set of negative results and a synthesis: the measurements above; an account of how
superintelligence would form, drawn from prior work; and a line and protocol assembled from credited
parts, which show where those parts do not yet fit together.

The protocol is a design, deployed nowhere and tested against no real adversary: not a defecting
state, a secret laboratory, a model that hides its capability, or an evaluation built to be gamed.
The experiments use public data, small models and simulation, and several that the claims depend on
have not run.
