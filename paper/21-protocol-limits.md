# One limit per mechanism

Each limit holds one mechanism below the point where it would bring a holding inside the line.
Each is set out in @tab:protocol-limits with the rank of the pathway it limits, its channel, what
that channel is blind to and its cost to useful AI.

Table: The six limits and the rules on stolen weights {#tab:protocol-limits}

| Limit | Pathway rank | Channel | Blind to | Cost to useful AI |
|---|---|---|---|---|
| L1 Compute held | 3 | Registry, metering, sampling | Algorithms; consumer hardware | Low: counted, not limited |
| L2 Undeclared compute | 1, tied | Accounting at birth, intelligence, insiders | The old pool; small nodes | Low for makers; high for host states |
| L3 Closed research loops | 1, tied | Staged runs, declarations, metering | Research labour | Low to moderate |
| L4 Distillation | 5 | Provider logs, evaluations | Fraudulent accounts; open weights | Moderate |
| L5 Self-replication | 6, tied | Evaluations, gate audits | Open weights | Very low; real for open science |
| L6 Continual learning | 6, tied | Metering, weight hashes, re-evaluation | Adaptation in context | Moderate |
| Stolen weights | 4 | Insiders, intelligence, chip fingerprints | Unregistered chips; altered copies | Securing weights |

## L1. Compute held

Chip-time is counted in H100e-seconds at a reference precision across every use (P1); California's
law already counts later modifications in a model's total [@fpf-sb53-2025]. Above a declaration
filter, a lineage's training triggers sealed declaration and evaluation at every checkpoint,
extending the use of compute thresholds as an initial filter for notification and further scrutiny
such as model evaluations [@heim2024thresholds]; the EU presumes high-impact capability above
[1e+25 FLOP](../research/numbers.md#def-eu-presumption-flop) [@eu-ai-act-2024]. The filter falls at
the algorithmic rate at its own scale (A3).

## L2. Undeclared compute

No AI chip may run outside the registry or without a valid, logged licence. New chips above a
technical threshold, defined as in export rules [@bis2023advancedcomputing], get a unit identity at
the supply chokepoints (O3); the existing stock gets a registration window, then contraband status.
Off the registry, no licence lapses, and detection takes decades on E5's central estimates, so no
party may hold a covert reserve, and the registry must resolve the chip floor of the run it protects,
taken as a bound at full utilisation and the FP8 peak (P4). For a
[1e+26 FLOP](../research/numbers.md#phys-rahman-1e26-local) run that floor is
[800 H100e](../research/numbers.md#formal-floor-bound-1e26-pause) over a pause's longest run, or
[1,600 H100e-years](../research/numbers.md#e8-chip-years-1e26-bound) of chip-time at any run length.
The untraced pool, an assumed [1,000,000 chips](../research/numbers.md#phys-chips-unaccounted)
[@koopmanschap2026gpu] counted as one H100e a chip, is [1,200](../research/numbers.md#e8-pool-shrink-1e26-pause) times that chip
floor, a point estimate at the assumed pool. Nothing here closes it, nor would any rate in E27's
historical record or attrition at any rate measured on accelerator fleets (E28); charged to every
party, as the tables charge it, it leaves no party that can be shown outside the line. Facility
channels are marginal (P4).

## L3. Closed research loops

AI-run changes to a frontier-scale system's training inputs need a logged human approval that can
refuse, whatever the loop gain, while no trigger works (D2): a prior-work ban
[@miotti2025narrowpath; @redlines-2025]. The boundary is who makes the change: a training launch,
merge into the training stack, reallocation of research compute, batch of generated data or change to
the scoring evaluation made by an AI system is gated, as is a narrow optimiser scoring training
efficiency (F3); work in which a person makes each change, AI-assisted coding and research included,
is free. Gates are spaced by completed horizon-length tasks, since horizons are measured in human
time [@kwa2025horizon]. An inspector checks sampled changes against logged approvals, seeds requests
a gate must refuse (D6), and checks declared AI research share, efficiency and research spend against
metered compute and staged runs. Among rivals this rests on self-report: no physical channel sees
research labour, and only declared loops are bound.

## L4. Distillation, keyed to the teacher

Bulk training data from a model above a teacher threshold, set below the line, is a licensed, logged
use counted in the student's lineage, as model licences already do
[@gemma-terms-2026; @llama31-license], and the student is evaluated as if it could pass the teacher.
The key is the teacher, since distillation needs little compute (A2), whereas the EU keys to a
modifier's compute and leaves the parent's out
[@ec-gpai-guidelines-faq-2025; @ec2025gpaiguidelines]; our search found no threshold on the teacher's
elicited capability, so ours is a design choice. It binds while open models trail, the best by
about [4 months](../research/numbers.md#comp-open-closed-lag) [@edwards2026openclosed].

## L5. Self-replication, with release control

No model is deployed above a replication threshold, measured stage by stage, or released above a
lower one, both prior work [@redlines-2025; @bis2025diffusion]. Frontier models so far struggle to
pass the know-your-customer checks that hold replication's gates, though they can deploy cloud
instances [@black2025replibench]; such checks at compute providers are proposed
[@egan2023kyc; @heim2024cloud], and open weights escape them [@pan2024selfrep].

## L6. Continual-learning updates

Update compute after deployment counts toward the lineage [@fpf-sb53-2025], with weight-difference
hashes logged, and the system is re-evaluated with its memory at each evaluation step or on drift,
triggers that labs and the US Food and Drug Administration (FDA) already use
[@anthropic2023rsp; @gdm-fsf-v3-1-2026; @fda2025pccp]. It is metered, not banned: self-editing
degrades earlier tasks as edits accumulate [@zweiger2025seal] and no loop gain for it is measured,
though its clock is the fastest (Y1d).

## Stolen weights

With no mechanism to hold down, theft gets rules and a stated hole. Weights near the line,
evaluators' copies included, are secured against the strongest attacker the line must withstand,
though Nevo et al. judge security against top-priority state operations not yet achievable
[@nevo2024securing]; until it is, such a state is tabulated as holding every checkpoint near the
line, and nothing near the line is released openly (L5). Registered chips check a fingerprint of
each model they load against the declared hashes [@harack2025oxford], confining an unaltered copy to
L2's covert path; a slightly altered copy declared as the thief's own passes unless an evaluation
flags capability without matching compute (our reasoning). Nothing measures theft or its use, and a
party able to rob a victim near the line is near it too.

## The edges between loops

Since loops that are each subcritical can, in models, be supercritical together, the limits and D5's
evaluations gate each edge between them (Y3). The test is the small-gain certificate
[@dashkovskiy2007smallgain; @bardoscia2017pathways]: the spectral radius rho(U) of jointly valid
upper bounds on gains and cross-feeds must not exceed omega, a threshold leaving room for drift
within T_r (C6). With only [2 entries](../research/numbers.md#e11-entries-measured) of Part I's
graph bounded by measurement (E11), gates stand in for bounds: L1, L3 and L6 certify one party, and
two parties need a cross-party gate too (L4, L5 or the pool). Espionage and weight theft are edges no
gate covers. Research that changes scaling exponents at frontier scale is restricted, more narrowly
than in the MIRI draft [@scher2025agreement], since pooled research can make members supercritical
together [@burtsev2026criticality].

## What is left alone

Narrow systems that feed no covered system (F3); data, except where it closes an ungated loop (A4);
capital and talent (O1); autonomy and serving capacity, counted but not limited; weapons-relevant
science and persuasion, governed elsewhere (F2); and power, a channel no small set of suppliers
controls.
