# Appendix: proofs

This appendix gives complete proofs of the formal results that the formal results section states
without one: Propositions 1.8, 1.10 and 1.11, Corollaries 1.6a, 1.10a and 1.10b, Theorem 6.4,
Proposition 7.1 and Theorem 7.2. Lemma 1.1 and Propositions 1.6 and 1.7, which those proofs use,
are proved too. The numbering is the formal results section's. Each statement is given with its
assumptions as the research record states it. Where the research record's proof leaves a step
implicit, the step is supplied here and marked as such; where a remark rests on a seeded check and
not on a proof, it says so. The seeded checks, named with each result and run together by
`tools/formal/run_all.py`, search random and edge-case instances for counterexamples to the
statements; they test the statements, not these proofs. A proof under assumptions is only as good as
its assumptions, and none of the assumptions here has been tested against a real adversary.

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
time, whether the evader runs or waits, as E5 measures covert programmes from their start, then with
a continuous cumulative hazard Phi from launch a single-path run succeeds with probability
exp(-Phi(F - T_resp)) at finish time F, and the best plan is to run at once at full speed.
Corollary 1.6a with m = 1 is then exact: success is at most beta iff T_b0 >= G(T_d + T_resp).

*Proof.* The run succeeds iff the first finding D has D + T_resp >= F, which has probability
exp(-Phi(F - T_resp)) (1 if F <= T_resp), and this falls as F grows. By any time tau after launch the
run has done at most G(tau) of its launch-speed work T_b0, with equality at full speed from launch, so
F >= G^-1(T_b0), and waiting or slower speeds only delay F. The best plan is therefore to run at once
at full speed, finishing at G^-1(T_b0), and Lemma 1.1 applies with T_b = G^-1(T_b0): success is at
most beta iff G^-1(T_b0) >= T_d + T_resp, that is, iff T_b0 >= G(T_d + T_resp).

A step the research record leaves implicit: the proof needs g to bound the speed available tau after
launch however the party has used the time, running or waiting, so that by time tau the run has done
at most G(tau) of the work. Corollary 1.6a states g only for a run's own running time, from its
launch. At a constant drift rate the speed available at time t is exp(a * t) times the speed at time
0 whether or not a run is under way, and the two readings agree; that is the case the paper
evaluates, and `tools/formal/c1_drift_attempts.py` uses the first reading throughout. For another g,
the first reading is an assumption the corollary needs and does not state. So for a covert path that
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

## Textbook results

The proofs above and the results the formal results section calls textbook use these results, whose
proofs are not repeated. Theorem 5.1 is the exact one-sided Clopper-Pearson bound for a binomial
proportion [@clopper1934binomial]. Proposition 5.2 rests on Ville's inequality: a nonnegative
supermartingale that starts at 1 ever reaches c >= 1 with probability at most 1/c
[@shafer2011testmartingales]. Lemma 6.1 and Theorems 6.2 and 6.4 use the Perron-Frobenius theory of
nonnegative matrices and the continuity of a matrix's eigenvalues in its entries [@horn2012matrix].
Theorem E.1 is an application of the one-shot deviation principle [@mailath2006repeated].
Propositions 1.9, 1.11 and 4.5 and Theorem 6.2 use the union bound, the subadditivity of probability,
and Theorem 6.4 uses Jensen's inequality [@durrett2019probability].
