# Blind grade 2: pathways to superintelligence

Grader 2 of 3. Written before seeing the program's own grades. I read only research/notes/*.md
(grep and section reads, not every page), research/sources.toml was not needed, and I opened the
external sources listed below. Scale: 0 to 3, integers. Effect 3 is the largest of any pathway;
hiddenness 3 means no channel of the five sees it reliably.

## 1. Grades

| # | Pathway | Effect | Conf. | Hidden | Conf. | Deciding evidence |
|---|---|---|---|---|---|---|
| 1 | Distillation from a stronger model | 2 | medium | 3 | medium | A 32B model distilled from R1 beat RL on the same base by 25.6 points on AIME (72.6 vs 47.0), per the notes' reading of arXiv 2501.12948 (the abstract I opened only says large-model reasoning can "guide and enhance" smaller models). Queries to an API appear in none of the five channels. |
| 2 | Long-horizon autonomy | 1 | medium | 1 | medium | 50% time horizon doubling about every 7 months, 50 minutes for Claude 3.7 Sonnet, arXiv 2503.14499 (opened). It is a capability measure, so capability evaluations see it directly. |
| 3 | Undeclared compute | 2 | medium | 3 | medium | Epoch: median 660,000 H100e smuggled to China through 2025 (90% CI 290,000 to 1.6 million), about a third of China's compute by Epoch's framing, with a median 25% of diversions detected, https://epoch.ai/blog/chip-smuggling (opened). |
| 4 | Continual learning | 1 | low | 2 | low | Weight self-editing works (SEAL, 47.0 vs 33.5 on SQuAD, as recorded in the notes) but forgets (notes 04, harrington2026continual); no source I opened shows frontier-scale gains. |
| 5 | Theft of weights | 2 | medium | 3 | medium | RAND, "Securing AI Model Weights": 38 attack vectors, and securing against the most capable actors "will require significantly more investment", https://www.rand.org/pubs/research_reports/RRA2849-1.html (opened). Theft produces no chip, power or declaration signal. |
| 6 | Recursive self-improvement | 3 | low | 2 | low | Tail evidence cannot exclude it (loop-gain estimates straddle 1: returns to software r from 0.8 to 1.9 in the notes), but measured contribution is shallow today (4 of 77 NanoGPT speedrun records AI-credited, notes 04). RepliBench / METR sources opened do not settle it. |
| 7 | Self-replication and resource acquisition | 1 | medium | 2 | medium | RepliBench, arXiv 2504.18565 (opened): models "do not currently pose a credible threat of self-replication"; above 50% on 15 of 20 families, but fail KYC checks and persistent deployment. |
| 8 | Scaling of declared compute | 3 | high | 0 | high | Notes 03: compute explains 80 to 90% of frontier performance differences across 809 models. Declared chips are the object of chip accounting and power monitoring. |

## 2. Reasons

**1. Distillation.** Effect: it transfers capability at a small fraction of the teacher's cost, so it
shortens T_b for any party with query access. It is capped by the teacher: it does not lift a party
above the strongest accessible model, so its largest effect is on the second tier catching up, not on
reaching C* first. That keeps it at 2. It is hidden because the compute is small and the traffic is
ordinary inference; the declarations and chip channels see nothing. Raise effect if distilled students
are shown to exceed their teachers on agentic tasks; lower hiddenness if API providers become a
reporting channel.

**2. Long-horizon autonomy.** A horizon is a measurement of capability, not a route to it; it moves
T_b only by enabling other pathways (research automation, replication). Evaluations measure it
directly, though the long-task baselines are thin (5 of 31 tasks over 8 hours have human times,
notes 04) and results may not generalize (arXiv 2503.14499). Effect 1, hiddenness 1. Up if autonomy
turns out to be the binding constraint on automated research.

**3. Undeclared compute.** The registry starts with a hole of order hundreds of thousands of H100e,
and detection of diversion is about a quarter. For the leading party this adds little to T_b; for the
regime it lengthens T_r because chip accounting cannot see it. Power monitoring might (the notes cite
at least 96% of undisguised runs and at least 87% per day of the best disguise, simulated), so I did
not give 3 on effect. Hiddenness 3 for the untraced pool: by construction outside accounting. Up if
the 1.6 million tail is right; down if power metering is validated against real disguise.

**4. Continual learning.** Plausibly a route to experiential improvement without a new training run,
which would slip past declarations (a snapshot is evaluated, a different system runs). But current
evidence is small-scale and shows forgetting. Low confidence. Up on any frontier demonstration;
hiddenness moves to 3 if updates happen on undeclared or edge hardware.

**5. Theft.** For the thief, T_b collapses to the time to run the stolen model, which is large but
bounded by the victim's capability, below C* unless the victim is already near it. The effect on the
line is therefore 2: it hands over one party's holdings to another. Intelligence and insiders are the
only channels with any view, and RAND implies top-tier actors defeat current security. Up if a leading
lab is near C*; down if SL4-level security is realized.

**6. Recursive self-improvement.** The largest tail pathway: if the loop gain exceeds 1 it shortens T_b
without bound and drives all other pathways. Today's evidence is weak (a 2025 RCT found tasks 19%
slower with AI; AI-credited speedrun records are few) and estimates straddle 1, so confidence is low.
It happens mostly inside declared facilities on declared chips, where insiders and declarations can
see the activity, but its progress is hard to measure from outside: hiddenness 2. Down if
compute-bottleneck corrections hold (dividing returns by about 3 puts them below 1).

**7. Self-replication.** Mainly a T_r effect: a system that escapes oversight lengthens response.
Present capability is limited by human-held gates (KYC, persistence), which is also a point where the
compute channel (cloud accounts) can see it. Effect 1, hiddenness 2. Up as components improve and if
the KYC gate is bypassed by stolen identity or undeclared compute.

**8. Scaling of declared compute.** The dominant driver of T_b today and fully on the registry, so
hiddenness 0. A T_b effect measured in months of breakout time and a T_r effect from hidden pathways
have no common unit; I compared them by asking which pathway most shortens the margin T_b / T_r in
the cases I can still weigh, and gave 3 to the pathway that explains most capability movement
(scaling) and to the largest tail (RSI).

## 3. My order

Effect then hiddenness, ranked by their sum with ties:

1. Recursive self-improvement (3, 2), Theft of weights (2, 3), Undeclared compute (2, 3),
   Distillation (2, 3): all 5, tied.
2. Scaling of declared compute (3, 0), Continual learning (1, 2), Self-replication (1, 2): all 3.
3. Long-horizon autonomy (1, 1): 2.

Fixed by evidence: scaling is largest in effect and fully visible; autonomy is the most visible and
least a cause. Judgements: everything inside the top tier; whether visible-but-huge scaling outranks
hidden-but-bounded theft or distillation depends on how one weighs hiddenness, which I weighted equally
with effect; and RSI's 3 rests on the tail, not on measurement.

## 4. Ambiguities

- "Effect today and in the tail": I let the tail raise the grade only where the evidence cannot
  exclude it (RSI), and capped others by what I opened.
- Theft and distillation are bounded by another party's capability; I graded the effect on the line
  for a party near the frontier, not for the strongest lab.
- "Hiddenness" for pathways inside declared facilities: I counted only channels that observe the
  activity, not channels that could be asked to.
- Several graded items (continual learning, RSI, distillation) rest on notes' summaries, not on papers I
  opened myself; confidence marks that.
