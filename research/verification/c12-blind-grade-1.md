# C12 blind grade 1: pathways to superintelligence

Grader 1 of 3, 2026-11-28. Written blind: I did not open the program's memo, anatomy, pathway,
novelty, claims, formal, protocol or verification files, the ledger, the paper, data, model, site
or tools, or any other grader's file. I read `research/notes/*.md` and `research/sources.toml`, and
I opened every source named in the table below on 2026-11-28 (RAND and Koopmanschap and Barten as
full PDFs, the rest as abstract, HTML or web page). Numbers below are quoted from those sources;
they are not ledger values, because the brief forbids opening the ledger. Where a reason leans on
a survey note rather than a source I opened, it says so.

## How I graded

**Effect (0 to 3)** is how far the pathway shortens T_b for the party it helps most, today and in
the tail the evidence cannot exclude:

- 3: can shorten T_b by an order of magnitude or more, today or in a tail the evidence leaves open;
- 2: shortens T_b by a large factor for the party it helps, but is capped by something the regime
  already holds (for example, it cannot carry a party past the frontier model it copies);
- 1: small today, and its large tail runs mostly through another pathway on this list;
- 0: negligible.

**How T_b and T_r effects were compared.** Both act on the ratio T_b / (m T_r), so a factor k off
T_b is worth a factor k on T_r. But a pathway's T_r effect is almost entirely set by which channels
miss it, which is the hiddenness criterion. To avoid counting that twice, the effect grade is the
T_b effect; the T_r effect enters through hiddenness. Where a pathway acts mainly on T_r
(continual learning, self-replication), its effect grade is the T_b effect of what it enables at
the scale the evidence shows.

**Hiddenness (0 to 3)** is how badly the five channels (chip accounting, power and facility
monitoring, developer declarations, capability evaluations, intelligence including insiders) see
the pathway in operation, for a state-level party that is trying to break out. 0: at least one
channel sees it well. 3: no channel sees it reliably. Seeing a capability in an evaluation is not
the same as seeing the pathway in use, and I graded the use.

## 1. Grades

| # | Pathway | Effect | Conf. | Hidden | Conf. | Evidence that decided effect | Evidence that decided hiddenness |
|---|---|---|---|---|---|---|---|
| 1 | Continual learning | 1 | low | 2 | medium | SEAL, the clearest weight self-editing result, still forgets: "performance on earlier tasks gradually declines as the number of edits increases" (Section 5). arXiv 2506.10943 | Power side channels catch training at 99% or more for three of four disguises, but diluted LoRA updates, the shape of a deployed system's small updates, only 48 to 88% with a hardened classifier. arXiv 2609.00309 |
| 2 | Theft of weights | 2 | medium | 3 | medium | Reproducing frontier weights needs all the compute, data and algorithms that went into them, but once stolen, only the compute for inference is needed (RAND, PDF p. 13). DOI 10.7249/RRA2849-1 | "Most APTs persist for years before discovery" (PDF p. 29), and "Achieving SL5 is currently not possible" (PDF p. 42). DOI 10.7249/RRA2849-1 |
| 3 | Scaling of declared compute | 3 | high | 0 | high | "At the frontier, 80-90% of performance differences are explained by higher training compute." arXiv 2602.07238 | Compute is "detectable, excludable, and quantifiable"; on declared, registered chips that is what chip accounting counts. arXiv 2402.08797 |
| 4 | Self-replication and resource acquisition | 1 | medium | 2 | low | Models "do not currently pose a credible threat of self-replication"; they fail at KYC checks and robust persistent deployment, though "improving rapidly". arXiv 2504.18565 | Replication shown by a 14B model "which can run on personal computers", far below any facility signature. arXiv 2503.17378 |
| 5 | Recursive self-improvement | 3 | medium | 2 | low | At fixed compute, the modelled software intelligence explosion has about 60% chance to compress more than 3 years of progress into under 1 year, and about 20% to compress more than 10. https://www.forethought.org/research/how-quick-and-big-would-a-software-intelligence-explosion-be | The one measurement of AI-led R&D inside a lab (26% of tasks) is a developer self-report, judged by its own models, with compute labels "best-effort, not verified". https://www.anthropic.com/institute/measuring-pace-of-ai-development |
| 6 | Long-horizon autonomy | 1 | medium | 1 | medium | "Time horizon growth must be proportional to compute growth" under the authors' model: autonomy is mostly downstream of scaling. arXiv 2511.19492 | Every frontier model is measured, but the latest p50 horizon is 1,045 minutes with a CI of 509 to 3,304, and the page is "no longer actively updated". https://metr.org/assets/benchmark_results_1_1.yaml |
| 7 | Distillation from a stronger model | 1 | medium | 1 | low | About 800k teacher samples lift a 32B student to 72.6% on AIME 2024, against 47.0% for large-scale RL on the same base, but still below the teacher's 79.8%. arXiv 2501.12948 | Over 16 million exchanges through about 24,000 fraudulent accounts were detected and attributed to three named labs, one campaign "while it was still active". https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks |
| 8 | Undeclared compute | 3 | high | 3 | medium | A median of 660,000 H100e (90% CI 290,000 to 1.6 million) was smuggled into China through 2025, "roughly a third of China's total compute". https://epoch.ai/blog/chip-smuggling | Satellites reliably detect facilities above 10 MW and "might fail below"; on the order of a million chips are unaccounted for; Epoch's modelled detection rate for diversion is a median 25% (10 to 80%). arXiv 2607.22619 |

## 2. Reasons, pathway by pathway

**1. Continual learning (effect 1, hiddenness 2).** Weight self-editing exists and works on narrow
tasks (SEAL's 47.0% against 33.5% on knowledge incorporation, in the survey note), and test-time
training gives large gains on ARC (survey note, akyurek2024ttt). But the opened evidence shows a
brake: edits make the model forget earlier tasks, each edit costs a fine-tune and an evaluation,
and the 2026 survey note (harrington2026continual) finds "continual learning is not one
capability". The update compute still runs on chips the regime counts, so it cannot add effective
compute the chips do not have; what it can do is move capability outside the declared training
runs the regime evaluates. That is mostly a T_r effect, hence effect 1. Hiddenness 2: chip
accounting sees the chips, not what the weights do; the power channel distinguishes training from
inference well except for small diluted low-rank updates (48 to 88%), which is what a deployed
system learning from experience looks like; capability evaluations at declared checkpoints go
stale after deployment; the developer knows, so a declaration would see it if made. **What would
change it:** a demonstration that a deployed fleet's merged updates add as much capability as a
training generation would raise effect to 2; a rule that every weight update is a declared,
evaluated checkpoint, enforced on-chip, would lower hiddenness to 1.

**2. Theft of weights (effect 2, hiddenness 3).** Theft hands the thief the victim's position at
the price of inference compute, which skips the thousands of GPU-years RAND counts for a frontier
model. That can cut the thief's T_b by years if its own route is slow. But it cannot carry anyone
past what the victim held, and under a regime the victim is held behind the line. Today the gain
is also smaller than it looks: open-weight models lag the closed frontier by about four months on
the Epoch Capabilities Index (https://epoch.ai/data-insights/open-closed-eci-gap). The tail, a
stolen model able to automate AI research running on undeclared chips, is a combination of this
pathway with pathways 5 and 8 and is graded there; hence 2, not 3. Hiddenness 3: chip accounting
and power monitoring do not see weights move; capability evaluations do not see a copy;
declarations require the victim to know; intelligence is the only channel aimed at it, and RAND's
experts say most advanced persistent threats run for years before discovery and most state
operations they knew of were never made public. A leak that someone posts is seen because it is
posted; the case that matters is a state that does not post. **What would change it:** evidence
that frontier developers reach RAND's SL4 or SL5 would lower hiddenness to 2; a regime that let
frontier models sit well ahead of open ones near C* would raise effect to 3, since the prize grows
with the gap.

**3. Scaling of declared compute (effect 3, hiddenness 0).** This is the measured backbone:
compute explains 80 to 90% of performance differences at the frontier (opened), compute's share of
language-model gains is 60 to 95% (survey note, ho2024algorithmic), frontier training compute grows
about 5x a year (survey note, epoch2026trends), and inference scaling on the same chips leaks a
training cap by about one order of magnitude per technique (survey note, villalobos2023tradeoff).
Nothing else on the list moves T_b this much today, so effect 3 with high confidence. Hiddenness 0
by construction: declared, registered chips are what the chip accounting channel counts, and
facility power metering separates training from declared inference in at least 96% of undisguised
runs (survey note, kimpson2026dcpower). The one soft spot is that the capability bought by more
inference on declared chips shows up only in evaluations, not in the chip count. **What would
change it:** nothing in the opened evidence would lower the effect; hiddenness would rise only if
declared chips could run undeclared work, which is pathway 8 in another form.

**4. Self-replication and resource acquisition (effect 1, hiddenness 2).** The components are
rising fast (UK AISI, in the survey note: under 5% success in early 2023 to over 60% by summer 2025
on 11 of 20 RepliBench evaluations), but end to end the models fail at the steps that need
resources: KYC and persistent deployment. A replicating copy of a model below C* does not cross
C* by replicating; it would have to acquire chips at frontier scale, and then it is pathway 8 or 5.
So the T_b effect is small, and its large tail runs through other pathways: effect 1. Hiddenness 2,
low confidence: capability evaluations see the capability well and repeatedly, but the act does
not show. A 14B model runs on a personal computer, a 100 kW load hides among millions of commercial
customers (Koopmanschap and Barten, arXiv 2607.22619, opened), and KYC is weak against fraud at
scale (the 24,000 fraudulent accounts in the distillation case were a human campaign). At the scale
that would matter for C*, the copy would need tens of thousands of chips that chip accounting and
cloud KYC are built to see, which keeps it off 3. **What would change it:** an end-to-end
replication that passes real KYC and acquires paid compute would raise effect to 2; identity-checked
compute enforced at the chip would lower hiddenness to 1.

**5. Recursive self-improvement (effect 3, hiddenness 2).** Today the loop is open: the one
calibration finds feedback loops "not currently strong enough to generate a self-sustaining
acceleration, though they appear to be strengthening" (arXiv 2609.15802, opened), AI-credited
NanoGPT records are 4 of 77 and shallow (survey note, shetty2026metrnanogpt), and a
compute-bottleneck correction puts all estimated returns below 1 (survey note, ho2025experiments).
On today's evidence alone this would be 2. The grade is 3 because the tail cannot be excluded and
it is the largest on the list: at fixed compute, which the chip channel would not see change,
Davidson and Houlden put about 20% on compressing more than ten years of progress into one, with
returns r from 0.4 to 3.6 (median 1.2); one lab already reports 26% of its R&D tasks led by its
model, up from under 1% in February 2026. It also acts on the algorithmic-efficiency half of
effective compute, the half no channel counts. Hiddenness 2, low confidence: the compute it uses is
on declared chips, capability evaluations measure AI R&D skill, and a cooperating developer can
declare it; what no channel sees is the stock of algorithmic gains, which today is measured only by
the developer's own unverified report and becomes visible only when a model trained with it is
evaluated. For a party hiding it, this is close to 3. **What would change it:** a direct, repeated
measurement of returns at frontier scale with the compute bottleneck included, landing well below
1, would lower effect to 2; third-party verified measurement of lab algorithmic efficiency, of the
kind the Anthropic page says it has not yet built, would lower hiddenness to 1.

**6. Long-horizon autonomy (effect 1, hiddenness 1).** The trend is fast (in METR's data file, opened,
the p50 horizon doubles every 128.7 days from 2023 on, CI 104 to 158, and the frontier p50 is
about 17 hours). But the opened model derives horizon growth as proportional to compute growth, so a
compute cap slows it (1-month 80% horizons about 7 years later under a compute slowdown). Autonomy
is a capability, not an input to effective compute: it shortens T_b by enabling recursive
self-improvement and self-replication, which are graded separately. Counting it again here would be
double counting, so effect 1. Its distinct contribution is that unattended work makes a breakout
quieter, which is a T_r point and feeds into pathways 4 and 5. Hiddenness 1: it is the best measured
pathway on the list, but the measurement is weakening at the frontier: the p80 horizon (186
minutes) lags the p50 (1,045) by about 5.6x, the p50 interval spans 509 to 3,304 minutes, METR's
public page has stopped updating, and internal models are seen only when the developer allows it.
**What would change it:** evidence that autonomy grows faster than compute (a horizon jump without a
compute jump) would raise effect to 2; loss of third-party access to frontier models would raise
hiddenness to 2.

**7. Distillation from a stronger model (effect 1, hiddenness 1).** Distillation is the cheapest
transfer of capability across a cap: DeepSeek's 800k samples beat large-scale RL on the same 32B
base by 25.6 points on AIME, and distillation beats supervised training whenever a teacher already
exists (arXiv 2502.08606, opened). But the student lands below its teacher (72.6% against 79.8%),
it needs continued query access the teacher's owner can cut, and it moves a follower toward the
frontier, never past it. So its T_b effect is a smaller version of theft's, and I grade it one
below theft. Hiddenness 1, low confidence: the teacher's owner sees the queries, and the opened case
shows campaigns of 150,000 to 13 million exchanges detected and attributed by behavioural
fingerprinting, one while active. Against that, one proxy network ran more than 20,000 accounts
mixed with ordinary traffic "to make detection harder", the page gives no detection delay, and
distillation from open-weight teachers leaves no query log at all. **What would change it:**
evidence that a student can exceed its teacher at scale (iterated distillation with search) would
raise effect to 2; evidence that most campaigns go undetected, or a shift to open-weight teachers
near C*, would raise hiddenness to 2.

**8. Undeclared compute (effect 3, hiddenness 3).** This pathway changes T_b and T_r at once: the
regime computes T_b from holdings it cannot see, and its detection clock never starts. The pool is
large: a median of 660,000 H100e smuggled into China through 2025 (even the 290,000 lower bound is
several frontier-scale clusters; the survey note heim2024cloud gives about 60,000 H100s for 90 days
for a 1e26 operation run), about 3% of the global stock, plus on the order of a million chips
untraced worldwide. Low-communication training across many small sites is growing about 20x a
year (survey note, sevilla2025decentralized), at a compute cost of about 1.5x to 6x. Effect 3, high
confidence. Hiddenness 3: chip accounting is blind by definition; power and facility monitoring
work at metered, declared sites, and from orbit only above about 10 MW (about 10,000
H100-equivalents), while 100 H100-equivalents fit in a shipping container; intelligence does see
part of it (cumulative allegations of diverted or missing chips reach almost 300,000 H100e), but
Epoch's modelled detection rate is 25% with a 10 to 80% interval, and a 2026 DOJ case alleges dummy
servers staged to fool auditors and an inspection (survey note, doj2026supermicro). The grade stops
short of certainty because a single 100,000 H100e site is, in Koopmanschap and Barten's words,
"difficult" to conceal, so a party must distribute and pay the overhead. **What would change it:**
chip-level location verification retrofitted to the existing stock, or evidence that intelligence
finds most diversions, would lower hiddenness to 2.

## 3. Overall order

Rule: effect first, hiddenness breaks ties (a pathway the regime cannot see outranks one of equal
size it can).

1. Undeclared compute (3, 3)
2. Recursive self-improvement (3, 2)
3. Scaling of declared compute (3, 0)
4. Theft of weights (2, 3)
5. Continual learning (1, 2) and self-replication (1, 2), tied
7. Distillation (1, 1) and long-horizon autonomy (1, 1), tied

**Pairs the evidence fixes:**

- Declared scaling above continual learning, self-replication, autonomy and distillation on effect:
  compute explains 80 to 90% of frontier differences, horizon growth tracks compute, replication is
  not yet credible end to end, and distilled students land below their teachers.
- Undeclared compute above declared scaling on hiddenness: by construction, and by a measured
  25% (10 to 80%) modelled detection rate against a chip channel that counts declared chips fully.
- Undeclared compute above theft on effect: chips let a party train past any model it could steal;
  a stolen model is capped by what the victim held.
- Theft above distillation, on both criteria: the student is below the teacher, and distillation
  campaigns were detected and attributed while state intrusions persist for years.

**Pairs that are judgements:**

- The order among the three effect-3 pathways. Undeclared compute and declared scaling are measured
  today; recursive self-improvement is graded 3 on its tail. Someone who grades today's evidence
  only would put it below both, at effect 2.
- Declared scaling against theft. My rule ranks effect first. If the order instead asks what the
  regime would miss, theft (hiddenness 3) goes above declared scaling (hiddenness 0).
- Recursive self-improvement's hiddenness, 2 or 3: it turns on whether evaluations of trained
  models count as seeing the stock of algorithmic gains.
- Continual learning against self-replication, and distillation against autonomy: each pair is
  tied because the evidence does not separate them, not because it shows them equal.

## 4. What was ambiguous, and how I resolved it

- **Alone or in combination.** Most pathways compound: theft with undeclared compute, autonomy with
  recursive self-improvement, self-replication with resource acquisition at chip scale. I graded
  each pathway alone, with the others at today's level, and assigned each combined tail to the
  pathway that supplies the effective compute, so that no tail is counted twice. This is why
  autonomy, self-replication and continual learning sit at effect 1.
- **T_b against T_r.** Resolved as above: effect is graded on T_b; the T_r effect, which is set by
  channel blindness, is carried by hiddenness.
- **Whether declared scaling is a pathway under a regime.** A regime would see it and could stop it.
  I graded its effect as if not stopped, and let hiddenness 0 carry the fact that it is seen.
- **Effective compute.** C* is compute times algorithmic efficiency, and no channel measures the
  efficiency term directly. Distillation and recursive self-improvement act through it, so I graded
  their hiddenness on what the channels see of the result (an evaluated model), not of the term.
- **Capability seen against act seen.** For self-replication and autonomy, evaluations see the
  capability well. I graded hiddenness on the act in use, which is why self-replication is 2 while
  its capability is well measured.
- **Which party.** I graded for a state-level party, since a breakout is a state decision. This
  raises theft's hiddenness (state intrusions, not posted leaks) and undeclared compute's effect.
- **Today against tail.** Where the grade rests on the tail (recursive self-improvement's effect),
  I lowered the confidence rather than the grade, as the brief asks for the tail the evidence
  cannot exclude.
- **A possible anchor, disclosed.** The survey note `research/notes/04-dynamics.md` ends with a
  "Pathway ranking, evidence from this track" list from the earlier memo, ranking five of these
  pathways (recursive self-improvement first, then scaling, self-replication, continual learning,
  autonomy). The brief allows the notes, and that list predates the program's ranking, but I read it
  before grading. My order departs from it where the evidence did: undeclared compute and theft,
  which it does not rank, sit at or near the top here, and self-replication is not above continual
  learning.
- **Numbers and citations.** The numbers here are quoted from opened sources, not ledger links,
  because the brief forbids opening the ledger. Identifiers are given in plain text. One source, the
  Anthropic distillation page, is not in `research/sources.toml`; every other deciding source is
  (nevo2024securing, zweiger2025seal, gargiulo2026sidechannel, mertens2026secretsauce,
  sastry2024compute, black2025replibench, pan2025selfrep, davidson2025sie, anthropic2026pace,
  whitfill2025horizon, metr2026thdata, deepseek2025r1, juniewicz2026smuggling,
  koopmanschap2026gpu).
