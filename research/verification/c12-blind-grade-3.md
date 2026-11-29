# Blind grade 3 of the pathways

Written 2026-11-28 by a grader who had not seen the program's own grades or order. Read before
grading: the brief, `research/notes/` (the raw survey) and the sources named below, each opened on
this date. Not read: any research file other than the notes, the paper, the data, the model, the
site, or another grader's file.

Figures quoted here are the sources' own, copied from the page named beside them. They are not
ledger numbers: a blind grader may not open the ledger. Whoever uses this file should replace them
with ledger links or check them against the sources.

## Grades

Effect and hiddenness are integers from 0 to 3. Confidence is given as effect / hiddenness.

| # | Pathway | Effect | Hiddenness | Confidence | Evidence that decided the effect grade | Evidence that decided the hiddenness grade |
|---|---|---|---|---|---|---|
| 1 | Self-replication and resource acquisition | 1 | 2 | medium / low | Frontier models "do not currently pose a credible threat of self-replication" but pass many components (arXiv:2504.18565) | The same paper: models fail at identity checks and persistent deployment, which are gates humans hold, not regime channels (arXiv:2504.18565) |
| 2 | Undeclared compute | 2 | 3 | medium / medium | Median 660,000 H100-equivalents smuggled into China through 2025, about 3% of the global stock and a third of China's compute (https://epoch.ai/blog/chip-smuggling) | The same model assumes about a quarter of diversions are detected, with a 90% interval of roughly 10% to 80% (https://epoch.ai/blog/chip-smuggling) |
| 3 | Long-horizon autonomy | 2 | 1 | medium / medium | The 50% time horizon has doubled about every seven months since 2019 (arXiv:2503.14499) | The pathway is defined by an evaluation that exists and is run in public (arXiv:2503.14499) |
| 4 | Recursive self-improvement | 3 | 2 | low / medium | Feedback loops "are not currently strong enough to generate a self-sustaining acceleration" but are strengthening (arXiv:2609.15802) | The gain is a product of elasticities that must be estimated, not observed (arXiv:2609.15802) |
| 5 | Scaling of declared compute | 3 | 0 | high / high | Frontier training compute grew 4.2 times a year from about 2018 to May 2024, 90% interval 3.6 to 4.9 (https://epoch.ai/blog/training-compute-of-frontier-ai-models-grows-by-4-5x-per-year) | By definition the chips are registered, so chip accounting sees them (the brief's definition) |
| 6 | Continual learning | 1 | 3 | low / low | Current systems score nothing on long-term memory storage, named a critical deficit (arXiv:2510.18212) | No source I opened describes a channel that sees weight changes after an evaluation; this is a grade from absence of evidence |
| 7 | Theft of weights | 2 | 3 | medium / low | 38 distinct attack vectors, and securing weights against the most capable actors "will require significantly more investment" (https://www.rand.org/pubs/research_reports/RRA2849-1.html) | The same report: no agreed defence against top state actors, and nothing in it on detecting a theft after the fact (https://www.rand.org/pubs/research_reports/RRA2849-1.html) |
| 8 | Distillation from a stronger model | 1 | 2 | medium / medium | Three labs ran more than 16 million exchanges through about 24,000 fraudulent accounts to distil a frontier model (https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks) | The same campaigns were detected and attributed by the provider from addresses and request metadata, which is a developer's declaration, but only one if the provider looks and tells (same URL) |

## How effect was compared across T_b and T_r

A pathway that shortens T_b was graded by how far it could move a party's effective compute toward
C* in a year, today and in the tail. A pathway that lengthens T_r was graded by how much of the
relevant holdings it removes from the regime's sight. I put the two on one scale by asking the same
question of both: by what factor could this pathway change the ratio T_b / T_r for a party that used
it? That is a judgement, not a measurement. Where a pathway does both (undeclared compute, theft of
weights), the grade is for the larger of the two effects, not their sum.

## Reasons, pathway by pathway

**1. Self-replication and resource acquisition (effect 1, hiddenness 2).** The best measurement is
RepliBench (arXiv:2504.18565): the strongest model tested passed more than half of attempts on 15 of
20 task families, yet the authors conclude there is no credible threat today, because models fail at
identity checks and at keeping a deployment alive. The survey notes add the UK institute's later
figure of rising success on these components. Effect is 1 and not 0 because the trend is steep and
a replicating system would acquire holdings no party declared. It is not 2 because the compute a
system could acquire this way is small beside a state's or a lab's holdings, and because it must
still land on chips that someone owns. Hiddenness is 2: no channel is built to see it, but the
compute it rents passes an identity check and the hardware is in someone's registry. The grade
would rise if a model passed identity checks and persisted unaided, or if replication onto
undeclared chips were shown.

**2. Undeclared compute (effect 2, hiddenness 3).** Epoch's estimate (https://epoch.ai/blog/chip-smuggling)
is the only quantified hole in any channel that I found: a median of 660,000 H100-equivalents
outside any licence, a third of one large party's compute, with an assumed detection rate near a
quarter and detections that lagged the diversions by a long time. The survey notes record a case in
which dummy servers were staged to deceive an inspection. This pathway acts on both sides of the
line: the party's true T_b is shorter than the regime believes, and T_r for that stock is long or
unbounded. Effect is 2 and not 3 because the stock is about 3% of the world's, so on its own it
does not bring a party to a threshold that the declared frontier has not reached. Hiddenness is 3
because the pathway is defined as what chip accounting misses, power monitoring only covers known
sites, and the one channel that has caught it (intelligence and prosecutions) catches a minority,
late. The survey notes give simulated power-metering detection rates of 87% or more a day, which
would pull hiddenness to 2 if the sites were known and metered; for dispersed or disguised sites it
is not shown. A measured detection rate above one half would lower the grade.

**3. Long-horizon autonomy (effect 2, hiddenness 1).** The time horizon doubles about every seven
months on the 2019 to 2025 data (arXiv:2503.14499), and the survey notes record a faster doubling
since 2023. This is a capability, not a holding: it moves the line only through what it enables,
chiefly automated research and unattended operation. That indirectness keeps it at 2. The survey
notes also record that horizon growth tracks compute growth, so some of its effect is the declared
compute pathway counted again. Hiddenness is 1 and not 0 because it is measured by evaluation, and
evaluations can be gamed and are thin at long horizons (the survey notes say few tasks over eight
hours have human baselines). Evidence that a developer could hide a long horizon from a well-run
elicitation would raise hiddenness.

**4. Recursive self-improvement (effect 3, hiddenness 2).** This is the only pathway whose tail is
unbounded: if the loop gain passes 1, T_b shortens without any new chips. Today the evidence says
it has not: the economics paper (arXiv:2609.15802) finds the loops not yet self-sustaining, and the
survey notes record returns to software research that straddle 1 and fall below it after a compute
correction. So the grade of 3 is for the tail the evidence cannot exclude, not for today, where I
would give 1 or 2; that is why confidence is low. Hiddenness is 2: chip and power channels see
nothing of an algorithmic gain; declarations and evaluations see it only if developers measure and
report their own research speed-up, which some now do. A confidence interval on the loop gain that
excluded 1 for several years would lower effect to 2.

**5. Scaling of declared compute (effect 3, hiddenness 0).** Training compute at the frontier grows
4 to 5 times a year (Epoch, URL in the table). It is the measured, dominant driver of capability
today and the quantity C* is written in. Nothing else moves a party's holdings toward the threshold
as fast or as surely. It is also, by definition, what chip accounting and declarations see. The
effect grade would fall only if growth stalled for reasons of power or capital; hiddenness is fixed
by the definition.

**6. Continual learning (effect 1, hiddenness 3).** The evidence is mostly an absence: the
definition-of-AGI paper (arXiv:2510.18212) scores current systems at zero on long-term memory
storage, so the capability is not here and its size cannot be measured. If it arrived, a deployed
system would improve between evaluations, on compute that looks like inference, so an evaluation
would be stale the day it was passed and the chip, power and declaration channels would show
nothing new. That is the reasoning for hiddenness 3, and it is an argument, not a measurement: both
confidences are low. Effect is 1 because nothing I opened quantifies a gain; a demonstration of
sustained capability gain from deployment experience would raise it to 2 or 3 at once.

**7. Theft of weights (effect 2, hiddenness 3).** A theft moves a party to the victim's capability
in one step, with no training compute, so it can cut T_b by the whole time the party was behind.
It cannot take a party past the victim, which holds it at 2. The RAND report (URL in the table)
counts 38 attack vectors and says defence against the most capable actors is not in place. On
hiddenness: the stolen model runs on inference compute, which can be small and need not be
declared, so chips, power and evaluations see nothing; only the victim's own detection or
intelligence would. I found no measured rate at which thefts are detected, so confidence is low.
Evidence that frontier weights are held at a level that defeats state actors would lower effect.

**8. Distillation from a stronger model (effect 1, hiddenness 2).** The survey notes record a small
model distilled from a reasoning model beating reinforcement learning on the same base, and a
scaling-law result that distillation pays when a teacher already exists. The provider's report
shows it done at scale by three labs. Effect is 1: like theft it is bounded by the teacher, and
unlike theft it transfers only part of the teacher's capability and needs sustained access.
Hiddenness is 2 and not 3 because the teacher's provider can see the queries and in the reported
case did, with attribution; it is not lower because that sight depends on the provider looking and
reporting, and the student's training run is small. Evidence that distilled students match their
teachers on held-out tasks would raise effect to 2.

## Overall order

Ordering by the sum of the two grades, with effect breaking ties where I am willing to break them:

1. Recursive self-improvement, undeclared compute, theft of weights (tied, sum 5)
2. Continual learning (sum 4)
3. Scaling of declared compute, long-horizon autonomy (tied, sum 3)
4. Distillation, self-replication (tied, sum 3, lower effect)

Pairs I think the evidence fixes:

- Declared compute is less hidden than every other pathway (by definition).
- Undeclared compute is more hidden than long-horizon autonomy and than declared compute (a
  measured minority detection rate against a public evaluation and a registry).
- Declared compute has a larger effect today than self-replication, continual learning and
  distillation (a measured growth rate against a capability not yet present, an absent capability
  and a bounded transfer).
- Theft of weights has at least the effect of distillation (the whole model against part of it).

Pairs that are judgements:

- Recursive self-improvement level with declared compute on effect: it rests on a tail, not a
  measurement.
- The three-way tie at the top: I cannot rank them from evidence.
- Continual learning above declared compute overall: it rests on hiddenness argued from absence.
- Theft of weights against undeclared compute on hiddenness: neither has a measured detection rate
  good enough to separate them.
- Any overall order at all: summing two criteria with no common unit is a convention.

## What was ambiguous and how I resolved it

- **"Today and in the tail" is two questions.** I gave one grade that is the larger of the two and
  said in the text which one it is. Recursive self-improvement is the case where they differ most.
- **T_b and T_r have no common unit.** I compared them through the factor by which each pathway
  could change T_b / T_r, as described above.
- **Pathways overlap.** Long-horizon autonomy feeds recursive self-improvement and self-replication;
  self-replication and theft can land on undeclared compute. I graded each as if the others were
  held fixed, so effects must not be added across rows.
- **Hiddenness of a capability against hiddenness of a holding.** For capabilities (3, 4, 6) I asked
  whether evaluations and declarations would show it; for holdings (2, 5, 7) whether the physical
  channels would.
- **Whose channel.** A provider detecting distillation is not plainly one of the five channels. I
  counted it as a developer's declaration, which lowers distillation's hiddenness by one grade.
- **"Largest of any pathway" for a grade of 3.** I allowed two pathways to hold it, one for today
  and one for the tail.
- **Thin evidence.** For continual learning and for the detection of weight theft I found no
  measurement. Those grades are marked low confidence and should carry little weight.
