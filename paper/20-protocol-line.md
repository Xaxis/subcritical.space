# The protocol: what it must do, and the line

Part II derives the protocol from Part I, giving each rule's mechanism, verifying channel, blind
spot and cost to useful AI. It is a design, deployed nowhere and tested against no real adversary.

## What the protocol must do

The protocol must keep every path of every party outside D4's line, T_b(p) >= m * (T_d(p) +
T_resp(p)), attempt by attempt; shorten detection and response; fix in advance how T_b is computed;
gate every edge between loops (Y3); and leave everything outside the line free to improve through
human-held gates (D6). While no party can be shown outside the line, that freedom rests on an
interim rule, not a guarantee.

## Measuring the line

T_b(p), the time from a party's holdings to C\* (the effective compute agreed to reach D1, D3), is
tabulated in advance by holding class under best-case assumptions, as the IAEA tabulates conversion
times [@iaea-glossary-2022]. The tables take a fast path for the efficiency drift; Part II's
illustrations use the Rosetta rate, [6](../research/numbers.md#comp-rosetta-algo)x a year
[@ho2025rosetta], a central rate and not a bound: on confident compute estimates below the frontier
E1's 95% interval reaches [32](../research/numbers.md#e1-sample-confident-rate-hi)x a year, and near
the frontier public data bound it by orders of magnitude or not at all (A3). Against hidden
algorithms the tables overstate T_b.

Every table is conditional on C\*, a convention the parties must agree, and Part II assumes they do;
no procedure yields C\* with a bounded error, so no operational trigger exists yet. By the
conjecture in D4, a disputed threshold may act like an uncertain one [@barrett2012climate]. While
blocs disagree, the old tables stand, and a licensor that reads them differently withholds its
signature, so the holding lapses. The costs are hold-up and tables that fall behind algorithms.
Without a first agreement there is no line, and one C\* for every path assumes effective compute is
one scalar (D3).

Detection is computed: T_d(p, beta) = ln(1/beta) / mu at detection rate mu. Response is not, and on
E24's record no response holds a prevention line (D4). So lapse is the default, following flexible
hardware-enabled guarantees (flexHEG) [@petrie2025flexheg2; @aarne2025flexheg3]: licensors outside
the holder's bloc renew expiring licences only on logged evidence, and any failure, silence or
deadlock included, stops a chip within one budget of powered time. Its price is hold-up, and the
judgement it needs where the evidence does not decide is unmeasured. Chips lapsed on a violation
stay lapsed for that party, so a second attempt starts from fewer chips but not from less progress:
weights are files, and nothing here verifies their deletion. Since no attempt reuses halted chips,
the bound on attempts is in holdings: with progress kept, a party on the line is certain to win
once the chips it commits over the regime's life reach
[20](../research/numbers.md#l6-attempts-holdings) times the line's holdings, if each halt takes one
licence period (Proposition 1.11(a)).

Illustratively, T_d comes from the [9 months](../research/numbers.md#org-dprk-months) IAEA accountancy
took to find the DPRK's discrepancy [@iaea-gc37-1084], the one historical detection time on declared
material. That one observation is read as a draw from a constant detection hazard and taken as the
hazard's mean time, its maximum-likelihood estimate, so T_d at beta is ln(1/beta) times it,
[27 months](../research/numbers.md#prot-td-declared-months). With one licence period of
[3 months](../research/numbers.md#prot-licence-months), T_r is
[2.5 years](../research/numbers.md#prot-tr-declared). At a margin of
[2](../research/numbers.md#prot-margin), a declared path must show a T_b of
[5.0 years](../research/numbers.md#prot-line-declared), or
[10.6 years](../research/numbers.md#prot-line-declared-phi-quarter) counting phi, the fall in T_b
between renewals. This T_r is a placeholder from one case. Its T_d is not E5's design figure of
[39.0 days](../research/numbers.md#e5-td-declared-days), and its response leaves out any licensor's
decision time. Both requirements, the coalition share s\* of the defection analysis, the
[30 months](../research/numbers.md#prot-notice-months) of withdrawal notice and the bound on attempts
scale with it; the verdicts on the pool, cloud and distillation do not. Reading the DPRK's time
instead as the time by which detection reaches 1 - beta shortens T_d by a factor of
[3.0](../research/numbers.md#l6-reading-factor), in the unsafe direction: the line would be
[2.0 years](../research/numbers.md#l6-q95-line-declared), the notice
[12 months](../research/numbers.md#l6-q95-notice-months), the bound
[8](../research/numbers.md#l6-q95-attempts-holdings) times the line's holdings and the coalition
share with drift and phi [58%](../research/numbers.md#l6-q95-coalition-share-inrun-phi).

Only that declared path can be evaluated today (D4). Cloud chips are registered and their chip-time
counted (L1, L2); the gap is attributing it to the renter, which rests on providers' identity checks
and rules against splitting purchases [@egan2023kyc; @heim2024cloud], whose detection rate no one has
measured and which providers outside the regime do not run. Distillation has no measured channel. By
the convention that gives both no detection, no party able to rent compute or query a stronger model
can be shown outside the line, and these paths are restricted at the source (L1, L2, L4); a measured rate for
identity checks, at every provider, would let the cloud path be lined. On undeclared paths E5's
detection times are transfers from weapons programmes, which E26 cannot carry to a fast covert run.
The verdicts on unregistered chips rest on response alone: those chips hold no licence that could
lapse.

## The margin, and prevention near the line

The margin m, set by negotiation, budgets error in estimating T_b and T_r as the partial-factor
format of structural design does [@jrc2008eurocodes]. It does not cover C\*, deliberate misreporting,
phi, or the transfer of weapons-programme rates to AI.

Prevention near the line is a design choice that Gan's model, at its illustrative payoffs, does not
support (D4) [@gan2026clock], and its monitoring exposes secrets [@coe2020arms]. So channels are
sized for prevention only near the line, where the interval on a path's T_b overlaps m * T_r or the
path could cross the line within one tabulation period on the fast efficiency path; elsewhere the
regime deters.

## No loop-gain trigger, and elicited capability

With no working trigger on the loop gain (D2), the rule is the prior-work ban
[@miotti2025narrowpath; @redlines-2025]: AI-run changes to a frontier-scale system's training inputs
need logged human gates (L3), on all highly closed inputs together, since closures do not multiply.

Capability is judged on D5's elicitation, under a budget named in advance, at every declared
checkpoint and before deployment. Its rates hold only against hiding that does not adapt: a model
that games its own evaluation opens every gate keyed to it. Against hardened locks, a system is
placed by its compute plus E1's [2.8 OOM](../research/numbers.md#e1-gpqa-overlap-oom) overlap, a
weak fallback that errs toward false alarms.
