# Appendix: proofs

This appendix proves every formal result the paper states, in the formal results section's
numbering. The longer arguments are given in full: Propositions 1.8, 1.10 and 1.11, Corollaries
1.6a, 1.10a and 1.10b, Theorem 6.4, Proposition 7.1 and Theorem 7.2, with Lemma 1.1 and Propositions
1.6 and 1.7, which they use. The short results are compressed from the research record's proofs but
complete. Results that are textbook, or follow from a textbook result in a line, are marked so and
credited; their proofs are given only so that the paper is complete. Each statement is given with
its assumptions as the research record states it. Where the research record's proof leaves a step
implicit, the step is supplied here and marked as such; where a remark rests on a seeded check and
not on a proof, it says so. The seeded checks, named with each result and run together by
`tools/formal/run_all.py`, search random and edge-case instances for counterexamples to the
statements; they test the statements, not these proofs, and the methods appendix says which of them
test more than arithmetic. A proof under assumptions is only as good as its assumptions, and none of
the assumptions here has been tested against a real adversary.

## Notation

A breakout on path p takes T_b(p). D_p is the time from its start to the regime's first confirmed
finding, with cumulative hazard Phi_p(t) = -ln Pr[D_p > t]; at a constant rate mu_p,
Phi_p(t) = mu_p * t. beta, strictly between 0 and 1, is the tolerated chance that a breakout
succeeds, and T_d(p) = inf{t : Phi_p(t) >= ln(1/beta)}, which is ln(1/beta) / mu_p at a constant
rate. T_resp(p) is the time from a confirmed finding to an effective halt,
T_r(p) = T_d(p) + T_resp(p), m >= 1 is the margin, and S(p) is the chance that a breakout on p
succeeds. For a square matrix A, rho(A) is its spectral radius and A+ is A with its negative entries
set to 0; inequalities between matrices or vectors hold entry by entry. The appendix of labels and
symbols lists the rest.

In the results on loops (C4, C6 and C11), b is the diminishing-returns exponent, lambda the return
to input and chi the closure, as in Part I's common form. zeta is the error probability of a test or
a confidence statement, an inspection's false-alarm probability included. Letters used in one
section only are defined there.

## The prevention condition (C1)

**Assumptions.** (A1.1) For each path p, D_p has a continuous, nondecreasing cumulative hazard Phi_p
with Phi_p(0) = 0, and Phi_p is the evader's best case on that path: whatever evasion the path allows
is already in it. Phi_p is taken as given, independent of how fast or how intensely the evader breaks
out. A breakout's footprint grows with its speed, so its hazard may rise with intensity by an amount
nothing here measures; every result that rests on (A1.1) holds as stated only where the hazard does
not rise with intensity. (A1.2) A finding at time D halts the breakout at D + T_resp(p); the breakout
succeeds if D + T_resp(p) >= T_b(p).

**Lemma 1.1 (the prevention condition).** Under (A1.1) and (A1.2), S(p) <= beta if and only if
T_b(p) >= T_d(p) + T_resp(p).

*Proof.* By (A1.2), S(p) = Pr[D_p >= T_b(p) - T_resp(p)]. If T_b(p) <= T_resp(p), this is 1, and the
inequality fails too, since T_d(p) > 0: Phi_p is continuous with Phi_p(0) = 0 < ln(1/beta).
Otherwise, since Phi_p is continuous, D_p has no atom, so S(p) = exp(-Phi_p(T_b(p) - T_resp(p))), and
S(p) <= beta iff Phi_p(T_b(p) - T_resp(p)) >= ln(1/beta). For a continuous nondecreasing function the
set {x : Phi_p(x) >= ln(1/beta)} is the closed half-line starting at T_d(p) (empty, with T_d(p)
infinite, if Phi_p never reaches ln(1/beta)). So S(p) <= beta iff T_b(p) - T_resp(p) >= T_d(p).

At a constant rate this is T_b >= ln(1/beta) / mu + T_resp, the prevention condition of Gan's
response-window model [@gan2026clock].

**Proposition 1.2 (the margin covers error).** Assume (A1.1), (A1.2) and (A1.3): the regime's
estimates err in the unsafe direction by at most known factors, T_b(p) >= T_b_hat(p) / e_b and
T_r(p) <= e_r * T_r_hat(p), with e_b, e_r >= 1. If a path is admitted, T_b_hat(p) >= m * T_r_hat(p),
and e_b * e_r <= m, then S(p) <= beta. If the errors are known separately, T_d <= e_d * T_d_hat and
T_resp <= e_resp * T_resp_hat, then e_r = max(e_d, e_resp) will do.

*Proof.* T_b >= T_b_hat / e_b >= m * T_r_hat / e_b >= (m / (e_b * e_r)) * T_r >= T_r, and Lemma 1.1
applies. For the second part, T_d + T_resp <= e_d * T_d_hat + e_resp * T_resp_hat
<= max(e_d, e_resp) * T_r_hat.

This is the partial-factor format of structural design [@jrc2008eurocodes], for any continuous
hazard. The guarantee is per attempt, and the margin covers error in T_b and T_r as estimated, not
error in C\*, which nothing bounds. *Checked* by `tools/formal/c1_margin.py`.

## A run that absorbs drift (C1)

**Proposition 1.6 (between declarations).** Let T_b(p) be the time a run on p launched now would
take, counting the speed it gains while it runs. If the line is checked at declarations, and between
two declarations a party's T_b(p) can fall by at most a factor phi >= 1, then
T_b(p) >= phi * m * T_r(p) at each declaration keeps T_b(p) >= m * T_r(p) throughout.

*Proof.* Between declarations T_b(p) is at least its value at the last declaration divided by phi.

A line computed at launch speed, with algorithms fixed when the run starts, does not count the speed
a run gains while it runs.

**Corollary 1.6a (in-run drift).** Let T_b0(p) be the launch-speed time, a run's work divided by its
speed at launch, and suppose a run's speed can rise by at most a factor g(tau) in its first tau of
running, whatever the launch time, with g nondecreasing, g(0) = 1 and G(x) the integral of g from 0
to x. Then the run takes at least G^-1(T_b0(p)), and T_b0(p) >= phi0 * G(m * T_r(p)) at each
declaration, with phi0 >= 1 the most T_b0(p) can fall between declarations, keeps
T_b(p) >= m * T_r(p) throughout. A run whose speed follows g attains the bound, so the condition
cannot be weakened. At a constant drift rate a, g(tau) = exp(a * tau) and
G(x) = (exp(a * x) - 1) / a, so the launch-speed line must rise by the factor
(exp(a * m * T_r) - 1) / (a * m * T_r).

*Proof.* Let v0 be the run's speed at launch, so that its work is v0 * T_b0(p). By tau of running it
has done at most the integral of v0 * g from 0 to tau, which is v0 * G(tau), so it cannot finish
before the time T at which G(T) >= T_b0(p). At the last declaration T_b0(p) was at least
phi0 * G(m * T_r(p)), and since then it has fallen by at most phi0, so a run launched between
declarations has T_b0(p) >= G(m * T_r(p)). G is continuous and increasing, since g >= g(0) = 1, so
T >= G^-1(T_b0(p)) >= m * T_r(p). At speed v0 * g(tau) the work done by tau is exactly v0 * G(tau),
and the run finishes at exactly G^-1(T_b0(p)).

*Checked* by `tools/formal/c1_margin.py`, on runs whose speed rises under an exponential or a power
envelope, following the envelope or in steps below it. The check also records a run on the line of
Proposition 1.6 computed at launch speed that succeeds with more than beta.

## An adaptive evader (C1)

**Assumptions.** (A1.5) On each path p, the first event bearing on a finding that the evader can
observe arrives at a constant rate mu_p per unit of time worked on p, and that event counts as the
finding: a precursor the evader can react to (a meter anomaly, an inspector's request) starts the
response, and any confirmation delay is part of T_resp(p). (A1.6) A finding on path p at time D
halts the party's breakout on every path by D + T_resp(p). (A1.7) The evader works on one path at a
time (running two at once is a path of its own) and progresses at rate 1 / T_b(p) on path p,
progress being the share of the work done, from 0 to 1. Progress either restarts when the evader
changes path or carries over (a checkpoint is a file).

**Proposition 1.7 (adaptive evader, progress restarts).** Under (A1.5) to (A1.7), if progress
restarts and no path's breakout fits inside any path's response time, T_resp(p) < T_b(q) for all p
and q, then every strategy, adaptive ones included, succeeds with probability at most the largest
S(p) = exp(-mu_p * (T_b(p) - T_resp(p))). The per-path test is then exact.

*Proof.* Until the first finding the evader observes nothing that predicts findings, since under
(A1.5) the first event it can observe is the finding and findings come at constant rates. So up to
then its schedule is a randomised plan: a sequence of stretches, each on one path from scratch. After
a first finding at D, in a stretch on q, the halt comes by D + T_resp(q), before any fresh stretch
could finish, since every T_b exceeds T_resp(q). So success needs the stretch in progress to finish
in time, which means the finding came in that stretch's last T_resp(q). If no finding comes, success
needs some stretch to finish. Either way, success needs some stretch, on some q, to run through its
first T_b(q) - T_resp(q) with no finding. Fix the plan's randomisation and take the first stretch in
the plan that runs that far: success needs no finding before it gets there, and at the constant rate
its own first T_b(q) - T_resp(q) passes with no finding with probability S(q). Averaging over the
plan's randomisation gives at most the largest S(p), and going straight to the best path attains it.

Without the condition on response times, a finding on a slowly answered path leaves time for a fresh
attempt on a fast one, and the chances add. `tools/formal/c1_margin.py` records a chain of two paths,
each with S(p) just under beta, that succeeds with nearly twice beta; that is an instance, not a
general result.

**Proposition 1.8 (adaptive evader, progress carries over).** Under (A1.5) to (A1.7) with progress
carried over, let c_min be the smallest mu_p * T_b(p), the expected number of findings in a whole
breakout's worth of work on the best-hidden path, and x\* = 1 - max_p T_resp(p) / min_p T_b(p), the
share of the work left once the fastest path can finish the rest inside the longest response. Every
strategy succeeds with probability at most exp(-c_min * max(0, x\*)), with equality when every path
has the same T_resp, below min_p T_b(p). So the line for portable progress is
c_min * x\* >= ln(1/beta). It implies the per-path test, and the strict scalar test,
min_p T_b(p) >= max_p T_d(p) + max_p T_resp(p), implies it.

*Proof.* As in the proof of Proposition 1.7, before the first finding the schedule is a randomised
plan; fix its randomisation. Progress never falls. A share dx of the work on path p takes
T_b(p) * dx of time and meets mu_p * T_b(p) * dx >= c_min * dx findings in expectation, so when
progress first reaches x the cumulative hazard is at least c_min * x. After a first finding on a path
p at progress x, the halt comes by T_resp(p) later, and in that time even the fastest path adds at
most T_resp(p) / min_q T_b(q) of progress; later findings only bring the halt forward. So success
needs either completion with no finding, or a first finding at a progress x with
x + T_resp(p) / min_q T_b(q) >= 1, which implies x >= x\*. Either way it needs no finding before
progress reaches x\*, which has probability at most exp(-c_min * x\*) when x\* > 0; when x\* <= 0 the
bound is 1. Averaging over the randomisation keeps the bound.

With a common T_resp below min_p T_b(p), working on the path with the least mu_p * T_b(p) up to x\*
and then finishing on the fastest path attains the bound. No finding comes before x\* with
probability exactly exp(-c_min * x\*); a finding before x\* leaves more work than the fastest path can
do within T_resp; and the last stretch takes (1 - x\*) * min_p T_b(p) = T_resp, so a finding in it
comes too late to halt it, with the halt taking its full T_resp.

For the per-path test, mu_p * (T_b(p) - T_resp(p)) = mu_p * T_b(p) * (1 - T_resp(p) / T_b(p)), and
the first factor is at least c_min, the second at least x\*, which the line makes positive; so the
product is at least c_min * x\* >= ln(1/beta), which is Lemma 1.1's condition at a constant rate. For
the scalar test, let mu_min be the smallest rate, so that max_p T_d(p) = ln(1/beta) / mu_min. The
strict scalar test makes x\* positive, and c_min >= mu_min * min_p T_b(p), so
c_min * x\* >= mu_min * (min_p T_b(p) - max_p T_resp(p)) >= mu_min * max_p T_d(p) = ln(1/beta).

That the per-path test does not imply this line is shown by instances that
`tools/formal/c1_margin.py` records, the level 4 red team's among them, not by a general argument.

**Proposition 1.10 (adaptive evader, rising speed).** Keep (A1.5) and (A1.6), and let the evader's
speed on path p vary with time, from zero (idling, which meets no finding, since under (A1.5) findings
come at mu_p per unit of time worked on p) up to a cap that never exceeds 1 / T_hat(p). Then
Proposition 1.8 holds with T_hat in place of T_b: where progress carries over, every strategy
succeeds with probability at most exp(-c_hat * max(0, x_hat)), with c_hat = min_p mu_p * T_hat(p) and
x_hat = 1 - max_p T_resp(p) / min_p T_hat(p). Proposition 1.7 holds with T_hat too: where progress
restarts and T_resp(p) < T_hat(q) for all p and q, at most
max_p exp(-mu_p * (T_hat(p) - T_resp(p))). Both bounds are attained at constant speeds 1 / T_hat(p).
The same holds if the finding rate on p depends on the speed v, as a footprint that grows with speed
would make it, provided mu_p(v) / v is nonincreasing in v, with mu_p read at the cap.

*Proof.* The proofs of Propositions 1.7 and 1.8 use the speeds through two facts only, and both hold
for any speeds at or below the caps. First, a share dx of the work on p takes at least
T_hat(p) * dx of working time, so it meets at least mu_p * T_hat(p) * dx findings in expectation,
whatever the speed at which it is done. With a rate that depends on the speed, at speed v it meets
mu_p(v) * dx / v, which under the proviso is at least the value at the cap,
mu_p(1 / T_hat(p)) * T_hat(p) * dx. Idling adds time but neither progress nor findings. Second, after
a finding, a remaining share y takes at least y * min_p T_hat(p), or y * T_hat(q) on q's own stretch
where progress restarts, so the condition for finishing inside the response is no weaker than
before. Before the first finding the evader still learns nothing that predicts findings, so its
schedule is a randomised plan, and both arguments go through with T_hat in place of T_b. Where
progress carries over, the cumulative hazard is at least c_hat * x when progress first reaches x, and
success needs no finding before progress reaches x_hat. Where progress restarts, no fresh stretch can
finish inside a response, so success needs some stretch on some q to reach progress
1 - T_resp(q) / T_hat(q) with no finding, and getting there meets at least
mu_q * (T_hat(q) - T_resp(q)) findings in expectation. At constant speeds 1 / T_hat(p) the evader is
that of Propositions 1.7 and 1.8 with T_b = T_hat, which attains the bounds as there.

Reading note: "attained as there" carries Proposition 1.8's proviso. Where progress carries over,
the bound is attained when every path has the same T_resp; the research record's sentence "both
bounds are attained" leaves that proviso to the reference to Proposition 1.8.

*Checked* by `tools/formal/c1_drift_attempts.py`, with exact success computed for random plans under
speed caps that rise, vary or follow re-checks, and under a finding rate that rises with speed. Two
things there are shown by instances, not proved. Proposition 1.8's bound computed at each path's speed
at launch is beaten by plans whose caps rise, so a line at launch speed is not enough. And the
proviso cannot be dropped: under a rate rising as the square of speed, a run at a small share of its
cap succeeds with far more than beta while the bound at the cap is below it.

**Corollary 1.10a (drift with re-checks).** Let the line be re-checked at declarations on every path
the evader can use, each re-check requiring the launch-speed time at current holdings and algorithms
to be at least L(p), and let a party's speed on any path rise by at most a factor Gamma between
re-checks, from holdings and drift together (phi0 * exp(a * Delta) for re-checks every Delta at drift
rate a). Then T_hat(p) = L(p) / Gamma, and Proposition 1.10's lines hold for an adaptive evader whose
speed rises with drift.

*Proof.* With the work on p normalised to 1, a launch-speed time of at least L(p) at a re-check means
a speed on p of at most 1 / L(p) then. Until the next re-check the speed rises by at most Gamma, so it
stays at or below Gamma / L(p) = 1 / T_hat(p), and Proposition 1.10 applies with these caps.

**Where the guarantee stops.** If nothing re-checks a path and findings come only while the evader
works, it can idle until drift has made its run shorter than the response. At a constant drift rate
a, a run launched after a wait W runs, after tau of running, at exp(a * (W + tau)) times the speed
available at the start, so it finishes in a time T with exp(a * W) * (exp(a * T) - 1) / a = T_b0.
Hence T <= T_resp once W >= ln(a * T_b0 / (exp(a * T_resp) - 1)) / a, and then a finding, which can
come only while the run is under way, comes too late: the run succeeds with certainty, whatever
T_b0. `tools/formal/c1_drift_attempts.py` records such a run whose launch speed meets Corollary 1.6a's
line; under re-checks every licence period, the same evader is held to Proposition 1.10.

**Corollary 1.10b (holding hazard).** If instead findings on a path come at a rate per unit of holding
time, whether the evader runs or waits, as E5 measures covert programmes from their start, and g
bounds the speed available at each time tau after launch whether the party ran or waited, then with
a continuous cumulative hazard Phi from launch a single-path run succeeds with probability
exp(-Phi(F - T_resp)) at finish time F, and the best plan is to run at once at full speed.
Corollary 1.6a with m = 1 is then exact: success is at most beta iff T_b0 >= G(T_d + T_resp).

*Proof.* The run succeeds iff the first finding D has D + T_resp >= F, which has probability
exp(-Phi(F - T_resp)) (1 if F <= T_resp), and this falls as F grows. By any time tau after launch the
run has done at most G(tau) of its launch-speed work T_b0, with equality at full speed from launch, so
F >= G^-1(T_b0), and waiting or slower speeds only delay F. The best plan is therefore to run at once
at full speed, finishing at G^-1(T_b0), and Lemma 1.1 applies with T_b = G^-1(T_b0): success is at
most beta iff G^-1(T_b0) >= T_d + T_resp, that is, iff T_b0 >= G(T_d + T_resp).

Why the statement assumes this of g: the proof needs g to bound the speed available tau after
launch however the party has used the time, running or waiting, so that by time tau the run has done
at most G(tau) of the work. Corollary 1.6a states g only for a run's own running time, from its
launch. At a constant drift rate the speed available at time t is exp(a * t) times the speed at time
0 whether or not a run is under way, and the two readings agree; that is the case the paper
evaluates, and `tools/formal/c1_drift_attempts.py` uses the first reading throughout. For another g, the first reading is an assumption, and the corollary states it. So for a covert path that
the regime cannot re-check, the drift line holds only if the path's hazard runs on holding time; for
a declared path it holds through re-checks. An adaptive evader that combines a covert path whose
hazard runs on holding time with a declared one whose hazard runs on working time is covered by
neither argument, and that case is not proved.

## Repeated attempts (C1)

The line's guarantee is per attempt. By the union bound, n attempts meeting the line at beta_1, ...,
beta_n succeed with probability at most the sum of the beta_i, under any dependence (Proposition 1.9).

**Proposition 1.11 (attempts).** A failed attempt ends in a halt. Let T_resp_min > 0 be the shortest
time from a finding to a halt that holds, and let a party on holdings H progress at speed at most
1 / T_b(H).
(a) If halts leave progress intact, each attempt adds at least T_resp_min / T_b(H_i) of the work
before its halt, whatever the detection rate, so success is certain by the first attempt at which
these shares sum to 1: within ceil(T_b / T_resp_min) attempts on the same holdings, and, with
T_b(H) = h / H, once the holdings a party commits over the regime's life reach h / T_resp_min, the
holding that would finish the work within one response.
(b) If each halt removes the progress and the holdings it acted on, the holdings a party commits over
the regime's life total at most H_tot, every attempt meets the line with holdings at most H_line, and
the per-attempt success sigma(H) has sigma(H) / H nondecreasing on (0, H_line] with
sigma(H_line) <= beta, then the chance that any attempt succeeds is at most beta * H_tot / H_line,
however the party chooses the H_i. At a constant rate with T_b(H) = h / H, sigma(H) / H is
nondecreasing for H <= mu * h, which the line gives when beta <= 1/e, since then
mu * T_b(H_line) >= ln(1/beta) >= 1.
(c) If halts remove progress but not holdings, only the regime's life Y bounds the attempts: a failed
attempt is halted within T_b, so at least floor(Y / T_b) fit, and with S the chance per attempt the
party succeeds with at least 1 - (1 - S)^floor(Y / T_b), which tends to 1.

*Proof.* (a) An attempt works at full speed, 1 / T_b(H_i), until it finishes or until its halt, which
comes at least T_resp_min after its finding and so at least T_resp_min after the attempt starts. So
an attempt that fails adds at least T_resp_min / T_b(H_i) of the work, and in the attempt at which
these shares first sum to 1 the work left is done before the halt. On the same holdings that takes
at most ceil(T_b / T_resp_min) attempts. With T_b(H) = h / H the shares are T_resp_min * H_i / h,
which sum to 1 once the H_i sum to h / T_resp_min.

For (b): given the history before attempt i, the findings to come are still Poisson, so attempt i,
made with holdings H_i <= H_line, succeeds with probability at most sigma(H_i), and
sigma(H_i) <= beta * H_i / H_line, since sigma(H) / H is nondecreasing up to H_line and
sigma(H_line) <= beta. Summing over the attempts made, P(some success) <= E[sum_i sigma(H_i)]
<= beta * E[sum_i H_i] / H_line <= beta * H_tot / H_line, since each halt removes the H_i it acted on
and a success ends the sequence. For the condition: at a constant rate, where the line holds,
sigma(H) = exp(-mu * (h / H - T_resp)), so the derivative of ln(sigma(H) / H) in H is
mu * h / H^2 - 1 / H, which is at least 0 for H <= mu * h. The line at H_line gives
mu * T_b(H_line) >= ln(1/beta), at least 1 when beta <= 1/e, so H_line <= mu * h.

For (c): a failed attempt is halted before T_b, since an attempt not halted by then has finished, so
at least floor(Y / T_b) attempts fit in a life Y, and independent attempts, each succeeding with
chance S, all fail with probability (1 - S) raised to their number.

So the number of attempts is bounded only by a halt that deletes the progress it acted on and takes
the holdings it acted on out of use, from a supply that is finite over the regime's life: assumption
(A1.8). Without it no bound on attempts exists, by (a) and (c). *Checked* by
`tools/formal/c1_drift_attempts.py` on attempt sequences for all three parts. That (b)'s step fails
when mu * T_b(H_line) < 1 is shown by an instance the check records, not proved.

## Breakout time and the cap leak (C2)

For a path p, let L_p(t; theta) be the log10 of the effective compute a party could bring to bear on
p by time t: log10 C_p(t) + J + S_v + A_p(t), its physical compute, the post-training jump J, the
span S_v that inference adds and the drift A_p(t), under inputs theta (chip counts and their growth,
utilisation, J, S_v, the drift rate and its dependence on scale and labour). Then
T_b(p; theta) = inf{t >= 0 : L_p(t; theta) >= log10 C\*}, and T_b(H; theta) is the least of these
over the party's paths. (A2.1) Each input either raises L_p(t; theta) at every t on every path (a
raising input) or is C\*.

**Theorem 2.1 (monotone inputs).** Under (A2.1), T_b(H) is nonincreasing in every raising input and
nondecreasing in C\*. Over a box of inputs, T_b(H; theta_fast) <= T_b(H; theta) <= T_b(H; theta_slow),
where theta_fast puts every raising input at its upper end and C\* at its lower end, and theta_slow
the reverse. Both ends are attained, so the interval is exact.

*Proof.* Let theta' be at least theta in every raising input and at most theta in C\*. Then
L_p(t; theta) <= L_p(t; theta') at every t, and the level to reach is no higher under theta', so
every time at which theta reaches its level is a time at which theta' reaches its own. The infimum of
a larger set is no larger, so T_b(p; theta') <= T_b(p; theta), and a minimum over paths of
nonincreasing functions is nonincreasing. theta_fast stands in this relation to every point of the
box, and every point to theta_slow; both corners are points of the box. No continuity is needed.

Elementary monotonicity. It fails when an input raises one term and lowers another, as a drift rate
that fell with scale would; `tools/formal/c2_monotone.py` records interior points outside the
two-corner interval in that case.

**Corollary 2.3 (the cap leak).** With physical compute fixed at a cap C_cap, drift at a constant
log10 gamma a year and headroom h = log10 C\* - log10 C_cap,
T_b = max(0, (h - J - S_v) / log10 gamma).

*Proof.* L(t) = log10 C_cap + J + S_v + t * log10 gamma reaches log10 C\* at
t = (h - J - S_v) / log10 gamma, or at once if J + S_v >= h.

The proof is arithmetic on a constant-rate model. E18 finds that the headroom closes in jumps, so a
leak time from Corollary 2.3 is an average over jumps, not a bound on when the next one lands.

## Detection as the evader sees it (C3)

Let q_c(p) be channel c's chance of missing a breakout on path p over the path's window,
T_b(p) - T_resp(p), with q_c(p) = 1 when c does not watch p, and C(p) the channels that watch p. A
strategy sigma is a path with every evasion choice on it, breaking a trust anchor included, and
q_c(sigma) is c's miss chance under it. (A3.1) Given the strategy, channels detect independently.

**Theorem 3.1 (the evader's maximum).** Under (A3.1): (a) the chance that the evader's best strategy
is missed is P_miss = max over sigma of prod_c q_c(sigma), and no randomised strategy does better.
(b) If each channel c misses with the same chance q_c on every path it watches, the product of all
the q_c is at most each path's miss chance, miss(p), the product over C(p), and so at most P_miss;
(c) with every q_c > 0, it equals P_miss iff every channel with q_c < 1 watches every path.

*Proof.* (a) Under sigma, independence makes the miss chance prod_c q_c(sigma); a randomised
strategy's miss chance is an average of its pure strategies', at most the largest. (b) The product
over all channels is miss(p) times a factor q_c <= 1 for each channel outside C(p). (c) Every
miss(p) is at least the full product, so their maximum equals it iff every miss(p) does, which, with
every q_c > 0, means that every channel outside any C(p) has q_c = 1.

This is the non-detection game of inspection games [@avenhaus2002inspection], and with disjoint
channel sets Baker et al.'s weakest link [@baker2025verifying].

**Theorem 3.2 (common cause).** Let a latent Z (the state of a shared trust anchor, or the tips from
one intelligence source) make the channels independent given Z, where Z is real-valued or a vector
of independent components, and let each q_c(Z) be nondecreasing in Z (in each component). Then the
joint miss chance E[prod_c q_c(Z)] is at least prod_c E[q_c(Z)]. For any Z,
max over z of prod_c q_c(z) >= E[prod_c q_c(Z)].

*Proof.* For real Z and nondecreasing f and g, (f(z) - f(z')) * (g(z) - g(z')) >= 0 for all z and
z'; taking expectations over two independent copies of Z gives 2 * (E[fg] - E[f] * E[g]) >= 0
(Chebyshev's inequality). For Z = (Z_1, ..., Z_k) with independent components, induct on k. Given
Z_1, the other components keep their law and f and g are nondecreasing in them, so the case k - 1
gives E[fg | Z_1] >= F(Z_1) * G(Z_1), with F(z_1) = E[f | Z_1 = z_1] and G likewise. F and G are
nondecreasing in z_1, since f and g are and the other components' law does not depend on z_1, so
the case k = 1 gives E[F * G] >= E[F] * E[G] = E[f] * E[g] (Harris's inequality). A product of
nonnegative nondecreasing functions is nonnegative and nondecreasing, so applying the inequality to
q_1 and the product of the rest, and again inside that product, extends it to any number of factors.
A maximum is at least an average.

The condition on Z is needed. With Z_1 equal to 0 or 1 with equal chances and Z_2 = 1 - Z_1, let
q_1 = Z_1 and q_2 = Z_2: each is nondecreasing in each component, yet E[q_1 * q_2] = 0 is below
E[q_1] * E[q_2] = 1/4 (the level 4 red team's instance, which `tools/formal/c3_evader.py` records).
A shared anchor or one tip source is a scalar cause; an evader randomising over several dimensions
is not, and Theorem 3.1's maximum covers it instead.

**Theorem 3.3 (merging).** Let the channels on a path have detection times D_1, ..., D_n with any
joint law, and D = min_i D_i, the merged channel's. Then Pr[D > t] <= min_i Pr[D_i > t]. If the D_i
are positively upper-orthant dependent, Pr[every D_i > t] >= prod_i Pr[D_i > t], then also
Pr[D > t] >= prod_i Pr[D_i > t]. So with constant marginal rates mu_i, the merged
rate, -ln Pr[D > t] / t, is at least max_i mu_i under any dependence, and at most the sum of the
mu_i under positive dependence.

*Proof.* {D > t} is the event that every D_i exceeds t, which lies inside each {D_i > t}: Fréchet's
bound on a union [@frechet1935bounds]. Under positive dependence the second inequality is the
definition, since {D > t} is that same event. Taking -ln and dividing by t, with
Pr[D_i > t] = exp(-mu_i * t), gives the rates.

Textbook in substance, with the common-cause practice of risk assessment [@mosleh1998nureg5485].
Merging the channels on one anchor or one tip source at the larger rate is therefore conservative
under any dependence, given rates under the strategy the evader plays; an anchor the evader can break
is a path with rate zero, which Theorem 3.1's maximum takes. *Checked* by
`tools/formal/c3_evader.py` on random channel structures, scalar and vector latents, joint laws on
grids and common-shock models.

## The loop-gain estimator (C4)

**Model (A4.1).** Rounds have a fixed length tau and budget. Within round k a loop's log stock u
follows du/dt = theta * exp(-b * u) * E_k^lambda, with the input fixed for the round at
E_k = c * exp(chi * u_k), u_k being u at the round's start and c a constant (chi = 0 for a fixed
researcher, as in a staged run with a fixed agent). K = chi * lambda / b, Delta_k = u_(k+1) - u_k is
round k's gain, and x_k = b * Delta_k.

**Lemma 4.1 (the round identity).** Under (A4.1), exactly,
ln[(exp(x_(k+1)) - 1) / (exp(x_k) - 1)] = b * (K - 1) * Delta_k. Its first-order form is
ln(Delta_(k+1) / Delta_k) = b * (K - 1) * Delta_k - [f(x_(k+1)) - f(x_k)], with
f(x) = ln((exp(x) - 1) / x) and |f(x_(k+1)) - f(x_k)| between b * |Delta_(k+1) - Delta_k| / 2 and
b * |Delta_(k+1) - Delta_k|.

*Proof.* With y = exp(b * u), the round's law becomes dy/dt = b * theta * E_k^lambda, constant within
the round, and E_k^lambda = c^lambda * y_k^K. So y_(k+1) = y_k + Q * y_k^K, with
Q = b * theta * tau * c^lambda, and exp(x_k) - 1 = y_(k+1) / y_k - 1 = Q * y_k^(K - 1). The ratio of
consecutive rounds is (y_(k+1) / y_k)^(K - 1) = exp(b * (K - 1) * Delta_k). For the first-order
form, ln(exp(x) - 1) = ln x + f(x), and ln(x_(k+1) / x_k) = ln(Delta_(k+1) / Delta_k). The derivative
f'(x) = 1 / (1 - exp(-x)) - 1 / x tends to 1/2 as x falls to 0 and to 1 as x grows, and rises in
between: f''(x) > 0 reduces to (1 - exp(-x))^2 > x^2 * exp(-x), that is, to 2 * sinh(x / 2) > x,
true for x > 0. The mean value theorem then bounds the difference of f.

With a fixed researcher the leading term is -b * Delta_k. Since b is fitted anyway, the exact form
costs nothing.

**Lemma 4.2 (lambda from budgets).** From a fixed start y_0, a round run with agent budget E gains
Delta_0(E) with ln(exp(b * Delta_0(E)) - 1) = lambda * ln E plus a constant. *Proof:* as above,
exp(b * Delta_0(E)) - 1 = b * theta * tau * E^lambda / y_0. So runs at one, two and four times a
budget give lambda, and r = lambda / b.

**Proposition 4.3 (the per-round ratio is not a stationary parameter).** Under (A4.1), with
g_k = Delta_(k+1) / Delta_k: (a) Delta_(k+1) > Delta_k iff K > 1, so g_k > 1 iff K > 1; (b) if
K < 1, then g_k < 1 in every round, Delta_k tends to 0, g_k tends to 1, and the level is unbounded,
u_k >= ln(y_0 + k * Q * y_0^K) / b; (c) so a trigger that fires when g_k, or a bound on it, exceeds a
fixed g\* < 1 fires on every subcritical loop that runs long enough, however precisely g_k is
measured.

*Proof.* (a) By Lemma 4.1, x_(k+1) > x_k iff K > 1, since exp(x) - 1 rises with x and Delta_k > 0.
(b) Since y rises, y_(k+1) - y_k = Q * y_k^K >= Q * y_0^K, so y_k >= y_0 + k * Q * y_0^K, which grows
without bound, and so does u_k = ln(y_k) / b. Then exp(x_k) - 1 = Q * y_k^(K - 1) tends to 0, so
Delta_k does, and g_k = x_(k+1) / x_k = exp(b * (K - 1) * Delta_k) * exp(f(x_k) - f(x_(k+1))) tends
to 1, since f is continuous at 0. (c) From some round on, g_k, and any bound at or above it, exceeds
g\*.

So the stationary quantity is K, equivalently the slope b * (K - 1) in the identity, and a trigger
belongs on K. The geometric total Delta_0 / (1 - g) is not a bound in this model, since the level is
unbounded.

**Proposition 4.4 (which bound binds).** Let U_zeta satisfy Pr_K[U_zeta >= K] >= 1 - zeta for every
K. The rule "restrict while U_zeta > K\*" leaves a loop with K > K\* unrestricted with probability at
most zeta; the rule on a lower bound controls false alarms at K <= K\* and leaves misses
uncontrolled.

*Proof.* If K > K\*, the loop is left unrestricted only if U_zeta <= K\* < K, which has probability
at most zeta. For a lower bound L_zeta with Pr_K[L_zeta <= K] >= 1 - zeta, a false alarm at K <= K\*
needs L_zeta > K\* >= K, with probability at most zeta, while nothing bounds the chance that
L_zeta <= K\* when K > K\*.

Textbook: tests and confidence intervals are dual. Its price is false alarms below K\*, which fall
only as rounds narrow the interval, and the interval's coverage is not proved.

**Proposition 4.5 (combining factors).** If K = prod_i f_i with nonnegative factors and
Pr[U_i >= f_i] >= 1 - zeta_i for each i, then Pr[prod_i U_i >= K] >= 1 - sum_i zeta_i. *Proof:* by the
union bound every U_i >= f_i with probability at least 1 - sum_i zeta_i, and then the product of the
U_i is at least that of the f_i, since a product of nonnegative factors rises in each.

**Corollary 4.5a (which false-alarm rate).** The rule on K's product bound fires when
U_chi * U_r > K\*, each factor bounded at its own error, zeta_chi + zeta_r <= zeta. If U_chi <= 1, it
fires only where the rule on r alone at the error zeta_r fires, and that rule fires wherever the rule
on r at zeta does; with U_chi = 1, a loop that may be fully closed, the K rule fires wherever the
rule on r at zeta does. *Proof:* U_chi * U_r(zeta_r) <= U_r(zeta_r), and U_r(zeta_r) >= U_r(zeta),
because a smaller error widens a bound.

So a false-alarm rate measured for r alone is not the K rule's: at a closure bound of 1 the K rule
fires at least as often. *Checked* by `tools/formal/c4_identity.py`, which integrates each round's
law numerically rather than using the closed form, and runs subcritical loops on the exact recursion
over long horizons.

## Elicitation's miss and false-alarm rates (C5)

(A5.1) The n organisms, models built to hide a capability, are an independent sample from a stated
population (builders, methods, locks), built after the elicitation protocol is fixed, by builders
blind to it. X, the number the protocol misses, is binomial with n trials and the population's miss
rate p.

**Theorem 5.1 (exact one-sided bound).** Let p_hi(x, n) be the p with Pr[Bin(n, p) <= x] = zeta,
and p_hi(n, n) = 1. Then Pr_p[p_hi(X, n) >= p] >= 1 - zeta for every p. With no misses
p_hi = 1 - zeta^(1/n), which is at most a target p_T iff n >= ln(zeta) / ln(1 - p_T):
[22 organisms](../research/numbers.md#claim-d5-organisms) for a
[10%](../research/numbers.md#claim-d5-miss-target) target at
[90%](../research/numbers.md#claim-confidence) confidence.

*Proof.* For x < n, F_p(x) = Pr_p[X <= x] is continuous and strictly decreasing in p, so
p_hi(x, n) < p iff F_p(x) < zeta. F_p(x) rises with x, so the x with F_p(x) < zeta are those up to
some x_p, and Pr_p[p_hi(X, n) < p] = F_p(x_p) < zeta (0 if there is no such x). For x = n,
p_hi = 1 >= p. With no misses F_p(0) = (1 - p)^n, which equals zeta at p = 1 - zeta^(1/n); that is at
most p_T iff ln(zeta) / n >= ln(1 - p_T), and dividing by the negative ln(1 - p_T) gives the count.

Textbook: the exact bound of Clopper and Pearson [@clopper1934binomial]. The false-alarm rate on
models that hide nothing has the same bound, and on independent samples the two hold together with
probability at least (1 - zeta)^2.

**Proposition 5.2 (a sequential test for absence).** Fix 0 <= p_1 < p_T, let Y_i be 1 if organism i
is missed and 0 if not, and let M_n be the product over i <= n of
(p_1 / p_T)^(Y_i) * ((1 - p_1) / (1 - p_T))^(1 - Y_i). Declaring "miss rate below p_T" once
M_n >= 1 / zeta errs with probability at most zeta under every p >= p_T, for any stopping rule. With
p_1 = 0 and no misses it stops at Theorem 5.1's count.

*Proof.* Under p each factor has mean p * p_1 / p_T + (1 - p) * (1 - p_1) / (1 - p_T), which is
linear in p, equal to 1 at p = p_T and decreasing, since p_1 / p_T < 1 < (1 - p_1) / (1 - p_T). So
for p >= p_T the factors are independent, nonnegative and of mean at most 1, and M_n is a
nonnegative supermartingale starting at 1. Ville's inequality gives
Pr[M_n >= 1 / zeta for some n] <= zeta, and a wrong declaration needs that event, whatever the
stopping rule. With p_1 = 0 and no misses, M_n = (1 - p_T)^(-n), which reaches 1 / zeta at
Theorem 5.1's count.

Textbook: Ville's inequality [@shafer2011testmartingales] and Wald's sequential test.

**Proposition 5.3 (what the guarantee covers).** If a share epsilon of the organisms the regime will
face is of a kind not in the sample, the miss rate it faces differs from the tested rate by at most
epsilon. *Proof:* that rate is (1 - epsilon) * p_tested + epsilon * p_other, which differs from
p_tested by epsilon * |p_other - p_tested| <= epsilon.

That is the formal content of "the guarantee holds only for the population tested". *Checked*
exactly, without simulation, by `tools/formal/c5_binomial.py`, over a grid of p, n and zeta, with
Ville's test by dynamic programming.

## The coupled-gain certificate (C6)

For a real square matrix A, |A| is A with each entry replaced by its absolute value, and ||A|| is
its largest absolute row sum.

**Lemma 6.1.** For real square matrices: (a) 0 <= A <= B implies rho(A) <= rho(B); (b)
rho(A) <= rho(|A|); (c) for B >= 0 and any vector w > 0,
min_i (B * w)_i / w_i <= rho(B) <= max_i (B * w)_i / w_i, so with w all ones the smallest and largest
row sums bracket rho(B); (d) for B >= 0, rho(B) is at least max_i B_ii and at least the geometric
mean of the weights on any cycle.

*Proof.* By Gelfand's formula rho(A) is the limit of ||A^k||^(1/k), and ||A|| rises with the
entries' absolute values. (a) and (b): |A^k| <= |A|^k entrywise, and |A|^k <= B^k when |A| <= B.
(c) rho(B) = rho(W^-1 * B * W) with W = diag(w), whose row sums are the (B * w)_i / w_i, and a
spectral radius is at most this norm. For the lower bound, B * w >= c_0 * w, with c_0 the smallest
ratio, gives B^k * w >= c_0^k * w, so ||B^k|| >= c_0^k * min_i w_i / max_i w_i, whose k-th root tends
to c_0. (d) B is at least the matrix that keeps only one diagonal entry, or only a cycle's edges; for
a cycle of length l that matrix's l-th power is diagonal on the cycle, with the product of the
cycle's weights, so its spectral radius is their geometric mean, and (a) applies.

Textbook: Perron and Frobenius, Collatz and Wielandt [@horn2012matrix].

**Theorem 6.2 (the certificate).** If the bounds |K_ij| <= U_ij hold jointly with probability at
least 1 - zeta, for instance each with error zeta_ij, the zeta_ij summing to at most zeta, then with
that probability rho(K+) <= rho(U) and rho(K) <= rho(U), with rho(U) <= max_i (U * w)_i / w_i for
every w > 0 and rho(U) at most U's largest row sum.

*Proof.* The union bound gives the joint event. On it 0 <= K+ <= |K| <= U, so Lemma 6.1(a) gives
rho(K+) <= rho(U), (b) and (a) give rho(K) <= rho(|K|) <= rho(U), and (c) gives the rest.

For signed couplings the bound that matters is the one on K+: rho(K+) < 1 rules runaway out whatever
the signs (Theorem 6.4(ii)), while rho(K) > 1 shows nothing. *Checked* by
`tools/formal/c6_certificate.py` on random and edge-case matrices, with spectral radii from Gelfand's
formula.

## Runaway in coupled loops (C6)

**Model.** Each loop i follows du_i/dt = theta_i * exp(-b_i * u_i + lambda_i * sum_j chi_ij * u_j),
u(0) = 0, with theta_i, b_i, lambda_i > 0. Here u_i is the log of stock i over its starting value,
b_i its diminishing-returns exponent, lambda_i its return to input and chi_ij the closure of loop i's
input on stock j. Let K_ij = lambda_i * chi_ij / b_i, a_i = b_i * theta_i, D = diag(b) and
M = D * K * D^-1, so that M_ij = lambda_i * chi_ij / b_j and M is similar to K. Since D is a positive
diagonal matrix, M+ = D * K+ * D^-1, which has the spectral radius of K+.

**Theorem 6.4 (the runaway condition for coupled loops).**
(i) If every chi_ij >= 0 and rho(K) > 1, let w >= 0, summing to 1, be a left Perron vector of M. Then
sum_i w_i * b_i * u_i(t) >= -ln(1 - a_min * (rho - 1) * t) / (rho - 1), with a_min = min_i a_i, so
some u_i diverges no later than 1 / (a_min * (rho - 1)).
(ii) For couplings of any sign, if rho(K+) < 1, let v > 0 be a right Perron vector of a positive
matrix M_tilde >= M+ with rho(M_tilde) = rho_tilde < 1 (M+ itself if positive). Then
N(t) = max_i b_i * u_i(t) / v_i <= ln(1 + a * c * t) / a, with a = (1 - rho_tilde) * min_i v_i and
c = max_i a_i / v_i: every u_i grows at most logarithmically, every stock at most polynomially, in t.

*Proof.* Let z_i = b_i * u_i and y = (M - I) * z. Since M_ij = lambda_i * chi_ij / b_j, the exponent in
loop i's law is y_i, so dz_i/dt = b_i * du_i/dt = a_i * exp(y_i).

For (i): if every chi_ij >= 0, M is nonnegative and, being similar to K, has spectral radius
rho = rho(K) > 1. By the Perron-Frobenius theorem rho is an eigenvalue of M with a nonnegative left
eigenvector, which scaled to sum to 1 is w. Let V = sum_i w_i * z_i. Then
dV/dt = sum_i w_i * a_i * exp(y_i) >= a_min * sum_i w_i * exp(y_i) >= a_min * exp(sum_i w_i * y_i),
by Jensen's inequality for the convex function exp with the weights w, and
sum_i w_i * y_i = w' * (M - I) * z = (rho - 1) * V. So dV/dt >= a_min * exp((rho - 1) * V), that is,
the derivative of -exp(-(rho - 1) * V) / (rho - 1) is at least a_min. Integrating from V(0) = 0 gives
(1 - exp(-(rho - 1) * V(t))) / (rho - 1) >= a_min * t, which rearranges to the stated bound. Its right
side tends to infinity as t approaches 1 / (a_min * (rho - 1)), so V, a weighted average of the z_i,
and with it some u_i, diverges no later.

For (ii): every du_i/dt is positive, so z is nonnegative, and therefore
M * z <= M+ * z <= M_tilde * z. Since 0 <= z <= N * v and M_tilde is nonnegative,
M * z <= N * M_tilde * v = N * rho_tilde * v. At an index i where z_i = N * v_i, y_i, the i-th
entry of M * z less z_i, is at most N * rho_tilde * v_i - N * v_i = -(1 - rho_tilde) * N * v_i,
which is at most -a * N, so d(z_i / v_i)/dt = (a_i / v_i) * exp(y_i) <= c * exp(-a * N). The upper
Dini derivative of a maximum of differentiable functions is at most the largest derivative among
the indices attaining it, so the upper Dini derivative of N is at most c * exp(-a * N), and that of
exp(a * N) at most a * c. A continuous function whose upper Dini derivative is at most a * c rises by
at most a * c * t in a time t, so exp(a * N(t)) <= 1 + a * c * t from N(0) = 0, which is the stated
bound. Then u_i = z_i / b_i <= v_i * ln(1 + a * c * t) / (a * b_i), and stock i, exp(u_i) times
its starting value, is at most that value times (1 + a * c * t) raised to the power v_i / (a * b_i).

A step the research record leaves implicit: part (ii) needs a positive matrix M_tilde >= M+ with
spectral radius below 1, and the research record's proof assumes one without saying why one exists.
If M+ is positive, M+ itself serves. Otherwise M+ + epsilon * J, with J the matrix of ones and
epsilon > 0, is positive and at least M+, and its spectral radius tends to rho(M+) = rho(K+) < 1 as
epsilon falls to 0, because a matrix's eigenvalues are continuous in its entries; a small enough
epsilon gives rho_tilde < 1. By the Perron-Frobenius theorem for positive matrices, its right Perron
vector v is positive.

For nonnegative couplings, (i) is Davidson et al.'s condition for explosive growth, a spectral radius
above 1 [@davidson2026feedback], in Part I's normalisation, with an explicit bound on the time to
blow-up. For signed couplings (i) does not extend. K = [[0, -2], [-2, 0]], two stocks that each hold
the other back, has rho(K) = 2 but K+ = 0, so (ii) applies and no u_i diverges. A signed K with
rho(K+) >= 1 is left undecided by these results; at rho(K) = 1 neither part applies; and the model
has no ceiling, so physical headroom stops a supercritical loop first. *Checked* by
`tools/formal/c6_runaway.py`, which integrates supercritical, subcritical and signed systems
numerically and records the signed two-stock example, far below part (i)'s level long after
part (i)'s blow-up time.

**Corollary 6.5 (time to a distance).** Under Theorem 6.4(ii), for couplings of any sign, u_i first
reaches a level ell no earlier than (exp(a * b_i * ell / v_i) - 1) / (a * c). *Proof:* at that time
b_i * ell / v_i = z_i / v_i <= N(t) <= ln(1 + a * c * t) / a; solve for t.

So with rho(K+) < 1 a stock's time to grow by a distance is exponential in the distance. This gives
the pathways' terms a formal sense, in the model and at the agreed C\*. A pathway is necessary within
a horizon if cutting its loops leaves rho(K+) < 1 and this time, for the distance to C\*, exceeds the
horizon. A set of loops with nonnegative couplings and rho(K) > 1 is sufficient within
1 / (a_min * (rho - 1)), by part (i), where physical headroom allows. A supply route acts through the
line rather than through loops, and is sufficient if on its own path T_b(p) < m * T_r(p), since going
straight to it is a strategy. The corollary is checked by `tools/formal/c6_runaway.py`.

## The coalition share (C7)

**Assumptions.** (A7.1) A coalition pools chips with share s of the accounted fleet. The fleet F(t),
the efficiency multiplier A(t) and utilisation u are given and positive, r is the peak rate per chip,
breakout needs a budget B, overhead included, and I(t), the integral from 0 to t of F * r * u * A,
is what the whole fleet would compute in a run of length t.

**Proposition 7.1.** T_b(s) = inf{t : s * I(t) >= B} is nonincreasing in s, and T_b(s) >= m * T_r iff
s * I(m * T_r) <= B. So s\* = min(1, B / I(m * T_r)). At a fixed fleet and algorithms,
T_b(s) = h_w / s with h_w = B / (F * r * u), and s\* = min(1, h_w / (m * T_r)). At a fixed fleet with
drift absorbed as the run goes, A(t) = exp(a * t), I(t) = F * r * u * G(t) with G as in
Corollary 1.6a, so T_b(s) = G^-1(h_w / s) and s\* = min(1, h_w / G(m * T_r)).

*Proof.* A larger s raises s * I(t) at every t, so the set of times at which it reaches B grows and
its infimum does not rise: T_b(s) is nonincreasing in s. I is continuous and increasing, since its
integrand is positive, so s * I(t) < B for every t < m * T_r iff s * I(m * T_r) <= B, which is the
condition T_b(s) >= m * T_r; the largest such s in (0, 1] is min(1, B / I(m * T_r)). At a fixed fleet
and algorithms, I(t) = F * r * u * t, so s * I(t) >= B iff t >= h_w / s, and
B / I(m * T_r) = h_w / (m * T_r). With drift, I(t) = F * r * u times the integral of exp(a * x) from 0
to t, which is F * r * u * G(t) with G(t) = (exp(a * t) - 1) / a, so s * I(t) >= B iff
G(t) >= h_w / s, and B / I(m * T_r) = h_w / G(m * T_r).

So h_w / s is the launch-speed time of Corollary 1.6a, and a line on it alone overstates s\* when runs
absorb drift. A growing fleet, like drift, raises I and so only lowers s\*.

**The game.** Members i of a coalition with share s may comply or join a joint breakout. Before
success any member may report; a report halts the breakout, pays the reporter R_i and spares it the
penalty. An unreported breakout succeeds with probability pi(s), the S of the coalition's path,
paying V_i, or is caught, costing P_i. Complying pays 0. A deviation is self-enforcing if no member
prefers to report. Compliance is coalition-proof against a class of coalitions, in the sense of
[@bernheim1987coalition] as restated in [@ali2019coalitions], if no coalition in the class has a
deviation that is profitable for every member and self-enforcing.

**Theorem 7.2.** Under (A1.1), (A1.2) and (A7.1), parts (i) and (ii) hold for every share with
T_b(s) >= T_r, which at fixed algorithms is every s <= h_w / T_r (that is, m * s\* when s\* < 1), and
at a constant in-run drift rate every s <= h_w / G(T_r).
(i) If R_i > beta * V_i for every member of a coalition of two or more, every member strictly prefers
reporting, so no such deviation is self-enforcing.
(ii) If beta * V_i <= (1 - beta) * P_i for a party, no breakout profits it, alone or in company.
(iii) For every share with T_b(s) < T_r, pi(s) > beta, and payoffs with
V_i > (R_i + (1 - pi) * P_i) / pi make the deviation profitable and self-enforcing.

*Proof.* The ranges of shares follow from Proposition 7.1: T_b(s) = h_w / s >= T_r iff
s <= h_w / T_r, which is m * s\* when s\* = h_w / (m * T_r) < 1, and T_b(s) = G^-1(h_w / s) >= T_r iff
s <= h_w / G(T_r). T_b(s) >= T_r gives pi(s) <= beta, by Lemma 1.1 applied to the coalition's path.
The proof uses the signs of the payoffs, which the model takes for granted: V_i, P_i and R_i are
nonnegative. (i) Not reporting pays pi * V_i - (1 - pi) * P_i <= beta * V_i < R_i, so every member
strictly prefers to report, and the deviation is not self-enforcing. (ii) That payoff rises with pi,
at rate V_i + P_i >= 0, so at pi <= beta it is at most beta * V_i - (1 - beta) * P_i <= 0, the payoff
of complying, whoever else joins. (iii) If T_b(s) < T_r, Lemma 1.1 gives pi(s) > beta > 0. Then the
stated V_i make not reporting worth pi * V_i - (1 - pi) * P_i > R_i >= 0, more than reporting and
more than complying, for every member: the deviation is profitable and self-enforcing.

So between s\* and m * s\*, where T_b(s) is still at least T_r, no coalition has a profitable
self-enforcing deviation when (i)'s condition holds for a coalition of two or more and (ii)'s for a
single party; the margin makes s\* conservative by design. The conditions cannot be dropped: a
single party under rewards has no partner to report it, and below the line a large enough prize
against a small penalty and reward makes not reporting pay more than reporting.
`tools/formal/c7_coalition.py` records instances of both, checks the drift closed form of
Proposition 7.1 against bisection on random fleets with and without growth and drift, and checks the
theorem on random games.

## The footprint floor (C8)

**Theorem 8.1 (the floor).** Let a run of C useful operations finish within T on chips with peak
rates r_j, at the precision the run uses, and achieved utilisations u_j(t). If every
u_j(t) <= u_bar, the chip count in units of a reference peak r_bar, sum_j r_j / r_bar, is at least
N_min = C / (r_bar * u_bar * T). If every chip spends at least e_min per useful operation, the run's
energy is at least C * e_min.

*Proof.* Chip j does C_j, the integral of r_j * u_j(t) over the run, at most r_j * u_bar * T;
summing, C <= u_bar * T * sum_j r_j, which rearranges to the count. The energy is
sum_j e_j * C_j >= e_min * sum_j C_j = e_min * C.

Elementary; the framing is [@rahman2026; @koopmanschap2026gpu; @scher2025]. N_min is a bound only
when u_bar bounds every utilisation an adversary can reach, r_bar is each chip's peak at the lowest
precision at which it can train, e_min is the best energy per operation of any chip it can use, and
T is the longest run it will accept, an assumption about the adversary. Conversely, a pool of at
least N_min chip-equivalents running at u_bar can finish C within T, since
N_min * r_bar * u_bar * T = C (Lemma 8.2). *Checked* by `tools/formal/c8_floor.py`, which also counts
runs that undercut a floor computed at a typical utilisation or at a reference precision's peak, the
reasons the floor is taken at full utilisation and the lowest precision.

## The licence clock and log (C9)

**Model.** A licence names the hash of block k and an expiry height H_e = k + L, is signed by its
licensors, and carries a proof that it is a leaf of a log root anchored in a block at least d deep.
The chip keeps a header chain, a height, and a counter t of its own powered time. (A9.1) The hash is
collision resistant and acts as a random oracle for proof of work, and the chip accepts a header only
if its hash meets a largest target the chip enforces. (A9.2) Observers who wait for d confirmations
agree on the chain to that depth, the common-prefix property of a chain whose honest miners hold most
of the hash power; a state commanding or coercing enough miners could break it, and this work does
not defend the premise. (A9.3) The chip's secure element is intact: keys, counter and rule as
specified, the counter's rate within a known factor of real powered time. (A9.4) Every leaf behind
every anchored root is published.

**Proposition 9.1 (the counter's budget).** Under (A9.3) alone, with the rule "stop once the height
is at least H_e, or once it is below k + xi_min * (t - t_l) - s", with t_l the counter at acceptance,
xi_min a floor on the block rate per unit of counter time and s a slack in blocks, the chip runs
under the licence for at most (L + s) / xi_min of counter time, whatever headers it is fed and
whatever chain its height follows, even one whose height falls.

*Proof.* While the chip runs, neither stop condition holds, so
k + xi_min * (t - t_l) - s <= height < k + L, and hence t - t_l < (L + s) / xi_min. The argument uses
only the height in force at each moment.

The bound is the powered-time counter's [@petrie2025flexheg2], which needs no chain: a licence for
(L + s) / xi_min powered hours would give it. The height adds only a calendar expiry for chips that
keep receiving honest headers. *Checked* by `tools/formal/c9_clock.py`, which runs a chip against
minimal, random, burst, withholding and honest header delivery, and against heights that fall.

**Proposition 9.4 (one log for every auditor).** Under (A9.1) and (A9.2), with log roots anchored in
the chain and consecutive roots linked by consistency proofs, every auditor sees the same logged
licences and declarations in the same order: no split view survives d confirmations. Under (A9.4)
as well, the licences a chip can accept are exactly the logged ones, so an audit that finds no
licence for a chip and period proves that none was issued.

*Proof, by reduction.* A root binds its leaves, since two leaf sets with one root would give a
collision of the hash, against (A9.1). A consistency proof binds each anchored root to the next as
an extension of the same log [@laurie2013ct]. Under (A9.2) every auditor that waits d confirmations
sees the same anchored roots, hence the same leaves in the same order. A chip accepts only a licence
with an inclusion proof against an anchored root, so every licence it can accept is a leaf of an
anchored root, and under (A9.4) every such leaf is published, so an audit of the published leaves
sees all of them.

The statement reduces to (A9.1) and (A9.2), which no check can test; anchoring in a chain follows
[@tomescu2017catena]. (A9.4) makes whoever publishes the log a party trusted for availability:
without it a log can anchor a root over a leaf it never publishes, which a chip will accept and no
auditor can see.

## The crossover budget (C10)

**Proposition 10.1.** Let kappa(t) be the system's score over the organisation's at matched budget
t. If ln kappa is continuous and strictly decreasing in ln t and crosses 0 within the tested range,
the t\* with kappa(t\*) = 1 is unique, and interpolating ln kappa linearly in ln t between the
bracketing budgets gives a value inside the bracket, exact when ln kappa is linear in ln t. Without
monotonicity, t\* is defined as the largest tested crossing, sup{t : kappa(t) >= 1} over the tested
budgets, the conservative choice for a prevention line. If kappa >= 1 at the largest budget tested,
t\* is censored above and reported as a lower bound, never extrapolated.

*Proof.* A continuous function that changes sign on an interval has a zero in it (the intermediate
value theorem), and a strictly monotone one has only one. Between bracketing budgets t_1 < t_2, with
ln kappa(t_1) >= 0 > ln kappa(t_2), the straight line in ln t through the two values crosses 0
between ln t_1 and ln t_2, and where ln kappa is linear in ln t that line is ln kappa itself. The
rest are definitions.

A capped score breaks the premise: where both sides are capped, ln kappa flattens near 0 as the
organisation nears the cap, and the crossing is decided by the cap and by noise, which is why t\*
needs a battery the systems do not saturate (E21). *Checked* by `tools/formal/c10_crossover.py` on
random ratio curves.

## Closure by input (C11)

**Theorem 11.2 (the loop gain).** Let the inputs be supplied by the stock X, E_i = c_i * X^(chi_i),
and aggregated by CES, E = (sum_i a_i * E_i^q)^(1/q), with positive weights a_i summing to 1
(Cobb-Douglas as q tends to 0). Then the loop's local gain is
K = (lambda / b) * d ln E / d ln X = (lambda / b) * sum_i s_i(X) * chi_i, with
s_i(X) = a_i * E_i^q / sum_k a_k * E_k^q, each input's share of the aggregate. It lies between
(lambda / b) * min_i chi_i and (lambda / b) * max_i chi_i at every X. Under Cobb-Douglas the shares
stay at a_i and K = (lambda / b) * sum_i a_i * chi_i. As X grows, K tends to
(lambda / b) * max_i chi_i for substitutes (q > 0) and to (lambda / b) * min_i chi_i for complements
(q < 0).

*Proof.* In the common form a loop's gain is lambda / b times the elasticity of its input to the
stock, which with one input is chi; with several, the aggregate's elasticity takes its place.
Differentiating ln E = (1/q) * ln(sum_k a_k * c_k^q * X^(q * chi_k)) in ln X gives
sum_k s_k(X) * chi_k, since E_k^q = c_k^q * X^(q * chi_k). The shares are positive and sum to 1, so
this is a weighted mean of the closures. Under Cobb-Douglas,
ln E = sum_i a_i * (ln c_i + chi_i * ln X), whose derivative is sum_i a_i * chi_i. As X grows, the
shares concentrate on the inputs with the largest q * chi_k: the largest closure when q > 0, the
smallest when q < 0.

Under Cobb-Douglas, gating input i lowers K by (lambda / b) * a_i * chi_i: closures add, as in the
task-based model of automation [@aghion2017ai], and do not multiply. Under complements, as some of
the evidence suggests [@gundlach2025origin; @whitfill2025bottlenecks] (Whitfill and Wu's baseline
model instead finds substitutes), the least-closed input comes to set the gain; under substitutes
the most-closed does, the case for holding every input together [@scher2026research]. The theorem
reads closure as an elasticity, while D6 defines it as a share of ungated increments; reading one as
the other is for E4(d) to check. *Checked* by `tools/formal/c11_closure.py` against local gains
computed by finite differences.

## What evidence alone can order (C12)

**Proposition 12.1.** Score pathways on several criteria. If A scores above B on one criterion and
below it on another, then among linear rankings with positive weights some put A first and some put
B first.

*Proof.* Let A lead by d_1 > 0 on criterion 1 and trail by d_2 > 0 on criterion 2. With weight 1 on
criterion 1 and epsilon > 0 on every other, A's score less B's is d_1 plus epsilon times a fixed sum,
positive for a small enough epsilon; with weight 1 on criterion 2 and epsilon on every other, the
difference is -d_2 plus epsilon times a fixed sum, negative for a small enough epsilon.

Elementary. Without agreed weights, only pairs ordered on every criterion are fixed by the evidence;
every other order is a judgement.

## Compliance as an equilibrium

Each period a member complies, worth w > 0, or attempts a breakout, which ends the game: it succeeds
with probability pi, worth V, or is caught, costing P. dev = pi * V - (1 - pi) * P is the worth of
an attempt, and delta weights each next period, time preference times the chance the regime
continues. Payoffs are relative to the race that follows a regime's end.

**Theorem E.1 (no known last period).** If the regime continues with probability delta each period
and has no known last period, complying in every period is a subgame-perfect best response, against
a regime that continues while the party complies, iff w / (1 - delta) >= dev.

*Proof.* The problem is the same in every period. Complying forever is worth w / (1 - delta), and an
attempt ends the game, so the only one-shot deviation is to attempt now, worth dev. By the one-shot
deviation principle [@mailath2006repeated], which holds with discounting and bounded payoffs,
complying forever is optimal iff that deviation does not pay.

**Theorem E.2 (a known last period).** With a known last period T: if w < (1 - delta) * dev the
party attempts at once; otherwise, if dev > w, it complies until T and attempts in period T;
otherwise it complies throughout.

*Proof.* Attempting in period t is worth w * (1 - delta^(t-1)) / (1 - delta) + delta^(t-1) * dev,
and moving the attempt one period later changes this by delta^(t-1) * (w - (1 - delta) * dev), whose
sign does not depend on t. So the best attempt is in period 1 if w < (1 - delta) * dev and in period
T otherwise. Attempting in period T is worth delta^(T-1) * (dev - w) more than never attempting. If
w < (1 - delta) * dev, then dev > 0 and dev > w, so attempting at once is best; otherwise the attempt
in period T beats complying throughout iff dev > w.

A known end invites an attempt at the end whenever dev > w: the end effect of recursive inspection
games, in which the inspectee violates once inspections run out [@vonstengel2016recursive], and the
argument for licences that renew with no known last period.

**Proposition E.3 (the inspectee's best response).** In the general inspection game of Avenhaus, von
Stengel and Zamir [@avenhaus2002inspection], with the violator's gain normalised to 1, penalty P in
units of that gain, false-alarm cost h and false-alarm probability zeta, acting legally is a best
response iff the non-detection probability is at most (P - h * zeta) / (1 + P).

*Proof.* From their payoffs, legal behaviour earns -h * zeta, and violation earns 1 if undetected
and -P if detected, that is, -P + (1 + P) times the non-detection probability. Legal behaviour is a
best response iff the first is at least the second.

**Proposition E.4 (prevention against deterrence).** Prevention, non-detection at most beta, implies
Proposition E.3's condition whenever P >= (beta + h * zeta) / (1 - beta), and not in general.

*Proof.* E.3's threshold rises with P, and it is at least beta iff P - h * zeta >= beta * (1 + P),
that is, iff P >= (beta + h * zeta) / (1 - beta); then a non-detection probability of at most beta
is within it. For smaller P the threshold is below beta, and a non-detection probability between the
two meets prevention but not deterrence.

All four are textbook in form; nothing in this section is claimed. *Checked* by
`tools/formal/eq_inspection.py`, by enumerating the period of the attempt for E.1 and E.2, and on
random games for E.3 and E.4.

## Textbook results

The proofs rely on these textbook results, whose own proofs are not repeated: the union bound, the
subadditivity of probability (Propositions 1.9, 1.11 and 4.5 and Theorem 6.2), and Jensen's
inequality (Theorem 6.4) [@durrett2019probability]; Gelfand's formula, the Perron-Frobenius theory
of nonnegative matrices and the continuity of a matrix's eigenvalues in its entries (Lemma 6.1 and
Theorems 6.2 and 6.4) [@horn2012matrix]; Ville's inequality, that a nonnegative supermartingale
starting at 1 ever reaches c >= 1 with probability at most 1/c (Proposition 5.2)
[@shafer2011testmartingales]; and the one-shot deviation principle (Theorem E.1)
[@mailath2006repeated]. Theorem 5.1 is the exact one-sided bound of Clopper and Pearson
[@clopper1934binomial], proved above only for completeness.
