# Formal results

Below is what is proved and under what assumptions. Results that are textbook, or follow from
textbook results in a line, are marked so and credited. The proofs appendix proves every result
stated here, the longer arguments in full and the short ones compressed from the research record.
Fourteen seeded public checks search random and edge-case instances for counterexamples to the
numerical statements, and all pass. They test statements, not proofs, and only some compute what a
result bounds by a route its proof does not take; the methods appendix says which.

## The line, breakout time and detection (C1 to C3)

Let the first confirmed finding on path p have a continuous nondecreasing cumulative hazard Phi_p,
the evader's best case, and T_d(p) = inf{t : Phi_p(t) >= ln(1/beta)}. If a finding halts the
breakout T_resp(p) later, success has chance at most beta iff T_b(p) >= T_d(p) + T_resp(p) (Lemma
1.1, an identity); at a constant rate mu, this is Gan's prevention condition [@gan2026clock]. If
estimates err unsafely by factors of at most e_b and e_r, an admitted path stays safe when
e_b * e_r <= m (Proposition 1.2), as in the partial-factor format of structural design
[@jrc2008eurocodes].

Phi_p is assumed independent of intensity, though faster breakouts leave larger footprints, and two
biases in E5's covert rate pull opposite ways. If the hazard rises with footprint, a rate fitted to
slow programmes understates it for a fast run, which would protect guarantees that a path is
stopped. But the record holds only programmes found or disclosed in the end, so the rate overstates
a careful evader's, which protects only verdicts that a path fails. E26 cannot sign the first and
nothing sizes the second, so no verdict that rests on E5's rate holds in either direction: not a
guarantee that a covert path is stopped, nor a verdict that its detection is too slow. The verdicts
that unregistered chips fail the line rest on response alone: they hold no licence to lapse, and
E24's response quantile is not reached within follow-up.

If the evader can move progress between paths, findings come at constant rates and every precursor it can see counts as a finding, the line becomes c_min * x\* >= ln(1/beta), with c_min
the smallest mu_p * T_b(p) and x\* = 1 - max_p T_resp(p) / min_p T_b(p) (Proposition 1.8), by a
stopping argument: before a first finding, the evader's randomised plan is fixed. If the line is
stated on a run's launch-speed time T_b0(p), its work over its speed at launch, and checked at
declarations between which T_b0(p) can fall by at most a factor phi0, it must require
T_b0(p) >= phi0 * G(m * T_r(p)), with G the integral of the largest factor by which a run's speed can
rise as it absorbs drift: that keeps T_b(p) >= m * T_r(p) throughout and cannot be weakened
(Corollary 1.6a). At the protocol's margin and declared T_r, G(m * T_r) is
[28.2](../research/numbers.md#formal-inrun-line-factor) times m * T_r at the central drift rate and
[1105.0](../research/numbers.md#formal-inrun-line-factor-high) times at the high end, both upper bounds.

The arguments extend to speeds varying below a cap 1 / T_hat(p), T_hat replacing T_b, while the
finding rate rises no faster than speed, since slow work then meets no fewer findings (Proposition
1.10); re-checks holding each path's launch-speed time at L(p) or more, with speed rising at most Gamma
between them, give T_hat = L / Gamma (Corollary 1.10a). Without re-checks, and if findings occur
only while it works, an evader can wait for drift and win with certainty; with findings on holding
time, as in E5, and with g bounding the speed available at each time after launch whether the party
ran or waited, as it does at a constant drift rate, Corollary 1.6a at m = 1 is exact for a single
path (Corollary 1.10b); a mix of the two kinds of path is unproved. Attempts are bounded only if halts delete the progress and retire the holdings they act
on, from a finite lifetime supply (A1.8); then, at a constant rate and beta <= 1/e, the union bound
caps all attempts' success at beta times lifetime holdings over the line's largest (Proposition
1.11). With progress kept, a party on the protocol's line is certain to win within
[20 attempts](../research/numbers.md#formal-attempts-progress-kept) on the same holdings if each
halt takes one licence period; under lapse, which retires the chips a halt acts on, the bound is in
holdings: once those it commits reach [20](../research/numbers.md#l6-attempts-holdings) times the
line's. These are short stopping and union-bound arguments, which may well be known.

If every input but C\* raises log effective compute throughout, two corners of an input box bound
T_b(H) exactly (Theorem 2.1, elementary monotonicity). The leak under a cap (Corollary 2.3) assumes a
constant rate; E18 finds jumps, so a cap's line needs the largest jump possible within m * T_r.

With channels independent given the evader's strategy sigma, the evader is missed with chance max
over sigma of prod_c q_c(sigma) (Theorem 3.1): the inspection game's non-detection game
[@avenhaus2002inspection], and with disjoint channel sets Baker et al.'s weakest link
[@baker2025verifying]. A scalar common cause raising every miss chance can only raise the joint miss
above the product (Theorem 3.2, Harris's inequality). Merged channels have at least the largest
rate, and at most the sum under positive dependence (Theorem 3.3): Fréchet's bound on a union
[@frechet1935bounds], with risk assessment's common-cause practice [@mosleh1998nureg5485]. All three
are textbook in substance.

## Loops, elicitation and coalitions (C4 to C7)

With b the returns exponent and each round's input fixed, the round gains Delta_k obey an exact
identity whose first-order form is ln(Delta_(k+1) / Delta_k) = b * (K - 1) * Delta_k (Lemma 4.1). A
fixed threshold below 1 on their ratio fires on long subcritical loops, where the ratio tends to 1
(Proposition 4.3); a rule on K's upper bound misses a loop above K\* with chance at most zeta, by the
textbook duality of tests and intervals (Proposition 4.4); the interval's coverage is unproved. The
growth law and threshold are prior work
[@bloom2020ideas; @besiroglu2024returns; @cunningham2026rsi; @burtsev2026criticality].

The exact Clopper-Pearson bound needs [22 organisms](../research/numbers.md#claim-d5-organisms)
without a miss for a [10%](../research/numbers.md#claim-d5-miss-target) target at
[90%](../research/numbers.md#claim-confidence) confidence (Theorem 5.1); Ville's inequality makes a
sequential test valid under any stopping rule (Proposition 5.2). Both are textbook and hold only on
the population sampled (Proposition 5.3).

If |K_ij| <= U_ij jointly with chance 1 - zeta, then rho(K+) <= rho(U), K+ being the couplings'
nonnegative part (Theorem 6.2, by textbook Perron-Frobenius monotonicity). Nonnegative couplings with
rho(K) > 1 diverge in finite time, Davidson et al.'s condition for explosive growth in Part I's
normalisation [@davidson2026feedback]; under any with rho(K+) < 1 the log stocks grow at most logarithmically, the stocks at most polynomially, so a signed
rho(K) > 1 shows nothing (Theorem 6.4).

At a fixed fleet the largest admissible coalition share is s\* = min(1, h_w / G(m * T_r)), h_w the
whole fleet's time to the breakout budget at launch speed and G as above (Proposition 7.1), the hardwired-pause
threshold solved for the share [@fithian2026hardwired]. At fixed algorithms G(x) = x, and s\* = min(1, h_w / (m * T_r)),
the drift-free case Part II also gives. While breakout time is at least T_r, no deviation by a coalition of two or more is self-enforcing if each
member is paid R_i > beta * V_i for reporting, V_i its value of success, and no deviation profits a
party with beta * V_i <= (1 - beta) * P_i, P_i its penalty if caught (Theorem 7.2, after
[@bernheim1987coalition; @ali2019coalitions]).

## Floors, licences and what experiment decides (C8 to C12)

A run of C operations within T needs at least C / (r_bar * T) chips of peak r_bar, by summing each
chip's work (Theorem 8.1, elementary; the framing is [@rahman2026; @koopmanschap2026gpu; @scher2025]):
at the lowest trainable precision, [800 H100e](../research/numbers.md#formal-floor-bound-1e26-pause)
for [1e+26 FLOP](../research/numbers.md#phys-rahman-1e26-local) under a pause.

A chip licensed for L blocks that stops at its expiry height, or once its height falls behind xi_min
blocks per unit of powered time less a slack s, runs at most (L + s) / xi_min of powered time
whatever headers it is fed (Proposition 9.1): the powered-time counter's bound
[@petrie2025flexheg2], which needs no chain; the height adds only an expiry for chips that are
online. With log roots anchored in the chain and linked by consistency proofs, every auditor sees the
same logged entries in the same order once they are d blocks deep, while honest miners hold most of
the hash power; if every entry behind every anchored root is also published, an audit that finds no
licence for a chip and period proves none was issued (Proposition 9.4) [@laurie2013ct;
@tomescu2017catena].

The crossover budget t\* is well defined, censored when the system wins at every budget (Proposition
10.1); on RE-Bench no ratio can pass [1.006](../research/numbers.md#e21-rebench-ceiling-32h) at 32
hours, so t\* needs an unsaturated battery. The loop gain is (lambda / b) * sum_i s_i * chi_i, a
share-weighted mean of input closures, so closures add (Theorem 11.2); the least-closed input sets
the gain under complements, as some of the evidence suggests
[@gundlach2025origin; @whitfill2025bottlenecks] (Whitfill and Wu's baseline model instead finds
substitutes), and the most-closed under substitutes, the case for holding every input together
[@scher2026research]. Positive weights can rank either of two pathways first when each leads on one
criterion, so without agreed weights only pairs ordered on every criterion are fixed (Proposition
12.1, elementary).

## Compliance, and what the proofs do not establish

If a member complies each period for w or attempts a breakout worth dev, then with continuation
chance delta and no known last period, complying forever is subgame perfect iff w / (1 - delta) >=
dev, by one-shot deviation (Theorem E.1); with a known last period and dev > w, a party attempts in
it, the end effect of recursive inspection games (Theorem E.2) [@vonstengel2016recursive].
Prevention implies the inspection game's condition for legal behaviour, at false-alarm chance zeta,
only for a large enough penalty P (Propositions E.3, E.4) [@avenhaus2002inspection]. All of this is
textbook.

The gap between theorem and claim is the assumptions: no AI channel's detection rate against a real
evader, nor any regime's response time, coupling or payoff, is measured; nothing verifies the
deletion that bounds attempts; and the margin does not cover error in C\*. Outside every model are
unlisted paths, a party that leaves and races, sabotage, and errors in the proofs.
[Full list](https://subcritical.space/research/formal#what-the-proofs-do-not-establish).
