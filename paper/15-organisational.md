# The organisational and economic perspective

This perspective asks who supplies the inputs to superintelligence and whether the supply can be
seen. Supply growth sets breakout time (D3); chokepoints and secret programmes set detection time.

## O1. The supply of inputs

**Definition.** For each input (capital, lithography, logic, memory, packaging, chips, power,
talent, data), O1 records the narrowest stage's concentration, growth, lead time and visibility; the
scarcest input bounds how fast a party adds compute. This is prior work [@sevilla2024scaling2030;
@khan2021supplychain; @epoch2026chipsales].

**Measurement.** Company reports, analyst trackers and vendor guidance; lead times from fab
construction records [@verwey2021permits].

**Evidence for and against.** The [13.6 million H100e](../research/numbers.md#org-sold-2025) of
chips sold in 2025 can be counted [@epoch2026chipsales]. Capital, talent and data are fungible,
mobile or uncountable; power, binding in the US [@rand2026queued] but not in China
[@shaw2026chinasolar], is a detection channel. Concentration may be temporary
[@varadarajan2024resilience; @counterpoint2026hbm]. E22 found all
[19 observations](../research/numbers.md#e22-observations) of output inside the supply bound, which
caps allied growth between declarations at [1.65](../research/numbers.md#e22-phi-member-quarter)
times a quarter but leaves room for [2.84 million H100e](../research/numbers.md#e22-china-slack) of
hidden Chinese output.

**Open questions.** The bound limits supply, not holdings; it is untested for a denied party without
a stockpile.

## O2. Race dynamics

**Definition.** O2 is the safety a developer gives up because others race, set in a model by rivals,
lead, decisiveness, enmity and time to decisive advantage. This is prior work [@armstrong2016racing;
@emeryxu2024uncertainty; @fudenberg2026cooperating; @buenodemesquita2026agirace], and deterrence by
preventive sabotage frames the same race [@hendrycks2025superintelligence]. Our search found no race
model with a full verification regime; closest are a bilateral pause game with costly monitoring
and secret advances [@gan2026clock] and a game-theoretic case that comprehensive hardware-enabled
agreements could remain stable [@aarne2025flexheg3].

**Measurement.** Decisiveness and enmity are assumed; only the pace is seen: the training compute of frontier language models has grown
[5](../research/numbers.md#comp-frontier-compute-growth) times a year since 2020 [@epoch2026trends].

**Evidence for and against.** Information raises risk in one model [@armstrong2016racing]; in
another public information is safer than private information except under high decisiveness
[@emeryxu2024uncertainty], though that comparison rests on its Proposition 2. In E6, a numerical reconstruction of Emery-Xu et al.'s
model on discretised types, the proposition's strategy is not a best response at the paper's own Figure 2
parameters: at every finite decisiveness tested some type gains by deviating, by up to
[0.017](../research/numbers.md#e6-ex-prop2-br-gain-max) where winning safely is worth 1, and in the
equilibrium E6 solves instead, public information is riskier than private at every decisiveness
tested, by at least [0.003](../research/numbers.md#e6-ex-public-minus-private-min). An independent
solver agrees (the verification record). This is a numerical finding, not a proof: the published proof appendix
could not be opened, the equilibrium E6 solves is not shown unique, and the proposition holds as decisiveness
grows without bound. The finding may be right, and it is for the authors to answer; O2 and Part II
rest nothing on it.

Restricting resources "may backfire" [@buenodemesquita2026agirace]. In E6,
declaring only that each party is inside the line raised risk above the no-information case in
[100%](../research/numbers.md#e6-o2-compliance-over-none) of the
[72 cells](../research/numbers.md#e6-o2-cells) of an illustrative grid of our own around Emery-Xu
et al.'s figures: capability range mu from [1](../research/numbers.md#l5-e6-grid-mu-lo) to
[3](../research/numbers.md#l5-e6-grid-mu-hi), enmity [0.5](../research/numbers.md#l5-e6-grid-enmity-lo)
or [0.9](../research/numbers.md#l5-e6-grid-enmity-hi), decisiveness from
[3](../research/numbers.md#l5-e6-grid-m-lo) to [20](../research/numbers.md#l5-e6-grid-m-hi), and the
line at [25%](../research/numbers.md#l5-e6-grid-line-lo) to
[75%](../research/numbers.md#l5-e6-grid-line-hi) of mu. The finding is structural to the models as
we rebuilt them (Emery-Xu et al.'s race, solved numerically rather than through the proposition
found wrong), not evidence about real parties, and on it alone that remedy is cut. Capping the prize,
so that no lead is decisive within detection and response, is unproved.

**Open questions.** C7 applies D4 to coalitions, following the hardwired-pause threshold
[@fithian2026hardwired]: breakout time falls inversely with a coalition's share of the fleet, so the
response time sets the largest share a coalition may hold, lowered by drift and by growth between
declarations. It has no number until a response is drilled; its guard against joint deviation,
cartel leniency's reporting condition [@aubert2006leniency], is empty for decisive-advantage payoffs
and perhaps against a major power. No real payoff is measured.

## O3. Chokepoints

**Definition.** A stage is a chokepoint when a few firms hold most capacity, output is counted per
unit at visible plants, and its erosion horizon (the years until an outsider replaces it at volume)
exceeds detection and response time; its leak fraction is the share of output escaping accounting.
Chokepoints and chip tracking are prior work [@sastry2024compute; @shavit2023chinchilla;
@scher2025agreement]; naming the two quantities is not claimed. Ranking stages by durability, and
counting denial's footprint [@cottier2026horinger] as a detection gain, were not found by our search
and are not claimed.

**Measurement.** The erosion horizon and the leak fraction are both modelled, on weak sources and
assumed detection rates.

**Evidence for and against.** The edges leak faster than the core erodes. An estimated
[660,000 H100e](../research/numbers.md#org-smuggled-cum) was smuggled into China through 2025,
assuming [25%](../research/numbers.md#org-diversion-detect) of diversions are detected
[@juniewicz2026smuggling]; estimates of Huawei's output differ by a factor of
[4.1](../research/numbers.md#org-huawei-spread) [@zafar2025kessler; @patel2025ascend; @pan2026idc];
the United States relaxed its own rules [@bis2025rescission; @james2025h200]. Denial costs about
[2.5](../research/numbers.md#org-denial-power-multiplier) times the power per unit of compute
[@cottier2026horinger] but builds substitutes [@allen2025senate]. Ranking extreme ultraviolet (EUV)
lithography as the most durable stage is a judgement with hindsight: E23 ranked
[9 stages](../research/numbers.md#e23-stages) on 2022 data and found a rank correlation r_s of
[0.28](../research/numbers.md#e23-rho) (one-sided p [0.23](../research/numbers.md#e23-p)) against
later erosion.

**Open questions.** E23's power was [0.16](../research/numbers.md#e23-power-here); a decisive test
needs [85 stages](../research/numbers.md#e23-n-needed); and follow-up from 2023 to November 2026 may
hide slow erosion, so no ranking is claimed. Whether denial lengthens the horizon is unsettled.

## O4. Covert supply

**Definition.** A covert programme runs outside a party's declarations; O4 records how long it went
undetected and how it was found. No novelty is claimed: the history comes from the table's sources,
the inspectorate's reliance on intelligence is documented [@baker2023nuclear], and the rate is our
arithmetic.

**Measurement.** The record is a convenience sample of weapons programmes, not AI ones, that were
eventually found or disclosed.

**Evidence for and against.** Intelligence, defectors, the media and disclosure found them, not
inspectors (@tab:organisational-covert-programmes).

Table: Undeclared weapons programmes {#tab:organisational-covert-programmes}

| Programme | Undetected | Found by |
|---|---|---|
| Iraq | about [10 years](../research/numbers.md#org-iraq-years) | intelligence [@albright-2002; @thorne-1992] |
| Libya | [20 years](../research/numbers.md#org-libya-years) or more | interdiction [@iaea-gov-2004-12; @crs-2004-libya] |
| Iran, centrifuges | [17 years](../research/numbers.md#org-iran-years) | media [@iaea-gov-2003-40; @iaea-gov-2003-75] |
| Iran, Fordow | [3 years](../research/numbers.md#org-fordow-years-low) to [7 years](../research/numbers.md#org-fordow-years-high) | intelligence [@whitehouse-2009-qom; @iaea-gov-2009-74] |
| Syria | about [6 years](../research/numbers.md#org-syria-years) | intelligence [@iaea-gov-2011-30] |
| Biopreparat | [16 years](../research/numbers.md#org-biopreparat-years) | a defector [@fas-biopreparat; @hoffman-2009] |
| South Africa | [15 years](../research/numbers.md#org-sa-years) and never found, as coded here; E5 codes it found in 1977, when a Soviet satellite saw its test site | disclosure [@vonbaeckmann-1995]; in E5, that satellite [@barletta1999sa] |

E5 fits a survival model to [16 cases](../research/numbers.md#e5-cases), the table's among them:
[14 discoveries](../research/numbers.md#e5-events) from outside, the rest disclosed by the party and
censored; it counts South Africa as found and runs the table's coding as a variant. Its rate, [0.094/yr](../research/numbers.md#e5-hazard) from a programme's start,
overstates a careful evader's within the record, since programmes never found are missing from it;
its use for AI is an unmeasured transfer. On that transfer a path only these channels see takes decades
to detect: a central estimate, not a bound, which assumes detection does not grow with a breakout's
speed and so does not hold for a fast covert run. Cloud and distillation have no measured channel.

**Open questions.** No channel is measured against an AI evader; withdrawal after detection is
untested.

## What this perspective gives the line

Registered compute, growing within the supply bound, sets breakout time on the declared path;
unaccounted compute is charged, by convention, to every party, since covert work is found after
years. On the published race models the protocol should cap the prize, publish the line and weigh
disclosure against the race it may sharpen.
