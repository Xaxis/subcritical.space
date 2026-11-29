#!/usr/bin/env python3
"""Check Propositions 1.10 and 1.11 and Corollary 1.10a of section C1 in research/05-formal.md: the
adaptive evader whose speed varies (rises with drift), and repeated attempts.

Prop 1.10   (A1.5), (A1.6) and one path at a time, with the speed on path p varying in time between 0
            (idle: no progress, no finding) and a cap cap_p(t) <= 1 / T_hat(p). Findings arrive at
            mu_p per unit of time worked on p. Where progress carries over, every plan succeeds with at
            most exp(-c_hat max(0, x_hat)), c_hat = min_p mu_p T_hat(p), x_hat = 1 - max tresp / min
            T_hat, attained at constant caps with a common tresp. Where progress restarts and
            tresp(p) < T_hat(q) for all p, q, at most max_p exp(-mu_p (T_hat(p) - tresp(p))). Caps
            nondecreasing in time (drift), arbitrary, and the sawtooth of Cor 1.10a.
Cor 1.10a   re-checks every Delta that hold each launch-speed time at L(p) or more, with speed rising
            at most by Gamma = e^(a Delta) between them, cap the speed at Gamma / L(p): T_hat = L / Gamma.
Recorded    with no cap (no re-check) and findings only while working, an evader that idles until
            drift makes its run shorter than the response succeeds with certainty, though its launch
            speed meets Corollary 1.6a's line; the same evader under re-checks is held to Prop 1.10.
Holding     with findings at a rate per unit of holding time (from launch, idle or not), waiting and
            partial speed only delay the finish, so running at once is best and Corollary 1.6a's line
            with m = 1 is exact: success <= beta iff T_b0 >= G(T_d + tresp).
Prop 1.11   (a) progress kept across halts: success is certain within ceil(T_b / tresp_min)
            attempts, and as soon as the sum of tresp_min / T_b(H_i) reaches 1; (b) halts that remove
            progress and holdings: success over all attempts <= beta H_tot / H_line when sigma(H) / H is
            nondecreasing on (0, H_line], which a constant rate gives when mu T_b(H_line) >= 1 (so at
            beta <= 1/e); (c) halts that remove progress only: at least floor(Y / T_b) attempts fit
            in a life Y.

Success is computed in the evader-favourable reading of c1_margin.py: only the first finding sets a
deadline, and after it the evader does whatever finishes soonest. Standard library only; seeded;
exits 1 on a counterexample, printing it.
"""

from __future__ import annotations

import bisect
import math

from _lib import Check
from c1_margin import Envelope, Hazard, random_envelope, random_hazard, step_finish, t_d

SEED = 20261128
N = 3000
TOL = 1e-12


class Caps:
    """Piecewise-constant speed caps: breakpoints 0 = b_0 < b_1 < ... and, per path, a value on each
    [b_k, b_(k+1)), the last running on. Speeds are shares of the whole job per unit of time."""

    def __init__(self, bps: list, vals: list):
        self.b, self.v = bps, vals
        self.n = len(vals)
        self.vmax = [max(vals[p][k] for p in range(self.n)) for k in range(len(bps))]
        self.cum = {p: self._prefix(vals[p]) for p in range(self.n)}
        self.cum["max"] = self._prefix(self.vmax)

    def _prefix(self, vals: list) -> list:
        out, s = [0.0], 0.0
        for k in range(len(self.b) - 1):
            s += vals[k] * (self.b[k + 1] - self.b[k])
            out.append(s)
        return out

    def seg(self, t: float) -> int:
        return bisect.bisect_right(self.b, t) - 1

    def V(self, key, t: float) -> float:
        """Integral from 0 to t of path key's cap (key 'max' for the largest cap)."""
        vals = self.vmax if key == "max" else self.v[key]
        k = self.seg(t)
        return self.cum[key][k] + vals[k] * (t - self.b[k])

    def t_hat(self, p: int) -> float:
        return 1.0 / max(self.v[p])


def lin_intervals(fun, lo: float, hi: float, cuts: list) -> list:
    """Where the piecewise-linear fun is >= 0 on [lo, hi], given every kink in cuts; counted with a
    small tolerance in the evader's favour."""
    pts = sorted({lo, hi, *[c for c in cuts if lo < c < hi]})
    out = []
    for a, b in zip(pts, pts[1:]):
        fa, fb = fun(a), fun(b)
        if fa >= -TOL and fb >= -TOL:
            out.append((a, b))
        elif fa >= -TOL:
            out.append((a, a + (b - a) * fa / (fa - fb)))
        elif fb >= -TOL:
            out.append((a + (b - a) * fa / (fa - fb), b))
    return out


def mass(intervals: list, t0: float, mu: float) -> float:
    """Chance, from t0 with no finding yet, that the first finding at rate mu falls in the intervals."""
    return sum(math.exp(-mu * (a - t0)) - math.exp(-mu * (b - t0)) for a, b in intervals)


def union(a: list, b: list) -> list:
    iv = sorted(a + b)
    out = []
    for lo, hi in iv:
        if out and lo <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out


def run_plan(caps: Caps, paths: list, plan: list, portable: bool, rate=None) -> float:
    """Success of a plan [(path or None, duration, u)], the last of infinite duration on a path at
    u = 1. paths are (mu, tresp). portable: progress carries over and, after a finding, the evader
    finishes at the largest cap; otherwise each working segment is a fresh stretch, and after a
    finding the evader finishes that stretch on its own path or starts a fresh one on any path.
    rate(p, s), if given, is the finding rate on p while working at speed s (footprint grows with
    speed); otherwise it is paths[p][0]."""
    t, x, H, total = 0.0, 0.0, 0.0, 0.0
    for p, dur, u in plan:
        end = t + dur
        if not portable:
            x = 0.0
        while t < end:
            k = caps.seg(t)
            nb = caps.b[k + 1] if k + 1 < len(caps.b) else math.inf
            t1 = min(end, nb)
            if p is None:
                t = t1
                continue
            mu, tr = paths[p]
            s = u * caps.v[p][k]
            if rate is not None:
                mu = rate(p, s)
            tc = t + (1 - x) / s
            ts = min(t1, tc)
            cuts = list(caps.b) + [b - tr for b in caps.b]
            x0, t0 = x, t
            if portable:
                f = lambda z: caps.V("max", z + tr) - caps.V("max", z) - (1 - (x0 + s * (z - t0)))  # noqa: E731
                iv = lin_intervals(f, t0, ts, cuts)
            else:
                own = lambda z: caps.V(p, z + tr) - caps.V(p, z) - (1 - (x0 + s * (z - t0)))  # noqa: E731
                iv = lin_intervals(own, t0, ts, cuts)
                for q in range(caps.n):
                    fresh = lambda z, q=q: caps.V(q, z + tr) - caps.V(q, z) - 1.0  # noqa: E731
                    iv = union(iv, lin_intervals(fresh, t0, ts, cuts))
            total += math.exp(-H) * mass(iv, t0, mu)
            H += mu * (ts - t0)
            x = x0 + s * (ts - t0)
            t = ts
            if ts == tc or x >= 1 - 1e-12:
                return total + math.exp(-H)
    raise AssertionError("unreachable: the last segment runs until the job is done")


def bound_portable(caps: Caps, paths: list) -> float:
    th = [caps.t_hat(p) for p in range(caps.n)]
    c_hat = min(paths[p][0] * th[p] for p in range(caps.n))
    x_hat = 1 - max(tr for _, tr in paths) / min(th)
    return math.exp(-c_hat * max(0.0, x_hat))


def bound_fresh(caps: Caps, paths: list) -> float:
    return max(math.exp(-paths[p][0] * max(0.0, caps.t_hat(p) - paths[p][1])) for p in range(caps.n))


def random_caps(rng, n: int, mode: str) -> Caps:
    t_hat = [10 ** rng.uniform(-0.5, 1.0) for _ in range(n)]
    if mode == "recheck":
        # Corollary 1.10a: speed e^(a (t - t_k)) / L(p) after the re-check at t_k, a step function
        # taken at each piece's right end (an upper bound), re-checked every delta.
        delta, sub, cycles = rng.uniform(0.2, 2.0), rng.randint(2, 6), rng.randint(1, 4)
        a = rng.uniform(0.05, 3.0) / delta
        gamma = math.exp(a * delta)
        lvals = [th * gamma for th in t_hat]  # L(p) = T_hat(p) * Gamma
        bps = [c * delta + j * delta / sub for c in range(cycles) for j in range(sub)]
        vals = [[math.exp(a * (j + 1) * delta / sub) / lv for _ in range(cycles) for j in range(sub)]
                for lv in lvals]
        return Caps(bps, vals)
    k = rng.randint(1, 6)
    bps = sorted([0.0] + [rng.uniform(0, 3 * max(t_hat)) for _ in range(k - 1)])
    vals = []
    for p in range(n):
        raw = [rng.uniform(0.05, 1.0) for _ in range(k)]
        if mode == "drift":
            raw.sort()
            raw[-1] = 1.0
        else:
            raw[rng.randrange(k)] = 1.0
        vals.append([r / t_hat[p] for r in raw])
    return Caps(bps, vals)


def random_plan(rng, n: int, t_ref: float) -> list:
    plan = []
    for _ in range(rng.randint(0, 6)):
        p = None if rng.random() < 0.2 else rng.randrange(n)
        u = 1.0 if rng.random() < 0.5 else rng.uniform(0.05, 1.0)
        plan.append((p, t_ref * rng.uniform(0.01, 1.5), u))
    plan.append((rng.randrange(n), math.inf, 1.0))
    return plan


def main() -> None:
    ck = Check("c1_drift_attempts", SEED)
    rng = ck.rng

    # Proposition 1.10, progress carried over. Alongside, count where Prop 1.8's bound computed at
    # each path's speed at launch (the first cap) is beaten: what Prop 1.10 corrects.
    for mode in ("drift", "any", "recheck"):
        launch_beaten = 0
        for _ in range(N):
            n = rng.randint(1, 4)
            caps = random_caps(rng, n, mode)
            th = [caps.t_hat(p) for p in range(n)]
            paths = [(10 ** rng.uniform(-1.5, 1.0) / th[p], rng.uniform(0, 1.2) * min(th)) for p in range(n)]
            plan = random_plan(rng, n, min(th))
            got, bnd = run_plan(caps, paths, plan, portable=True), bound_portable(caps, paths)
            ck.ok(f"Prop 1.10 (progress carried over, caps {mode}): success <= exp(-c_hat max(0, x_hat))",
                  got <= bnd * (1 + 1e-9) + 1e-12, (mode, caps.b, caps.v, paths, plan, got, bnd))
            at_launch = Caps([0.0], [[caps.v[p][0]] for p in range(n)])
            if got > bound_portable(at_launch, paths) * (1 + 1e-9) + 1e-12:
                launch_beaten += 1
        ck.note(f"caps {mode}: the bound at launch speed is beaten in {launch_beaten} of {N} random plans")

    # Proposition 1.10, progress restarts, tresp(p) < T_hat(q) for all p, q.
    for mode in ("drift", "any", "recheck"):
        for _ in range(N):
            n = rng.randint(1, 4)
            caps = random_caps(rng, n, mode)
            th = [caps.t_hat(p) for p in range(n)]
            paths = [(10 ** rng.uniform(-1.5, 1.0) / th[p], rng.uniform(0, 0.999) * min(th)) for p in range(n)]
            plan = random_plan(rng, n, min(th))
            got, bnd = run_plan(caps, paths, plan, portable=False), bound_fresh(caps, paths)
            ck.ok(f"Prop 1.10 (progress restarts, caps {mode}): success <= max_p exp(-mu_p (T_hat - tresp))",
                  got <= bnd * (1 + 1e-9) + 1e-12, (mode, caps.b, caps.v, paths, plan, got, bnd))

    # Attainment: constant caps and a common tresp; the cheapest path to x_hat, then the fastest.
    for _ in range(N):
        n = rng.randint(1, 4)
        th = [10 ** rng.uniform(-0.5, 1.0) for _ in range(n)]
        caps = Caps([0.0], [[1 / v] for v in th])
        tr = rng.uniform(0, 0.99) * min(th)
        paths = [(10 ** rng.uniform(-1.5, 1.0) / th[p], tr) for p in range(n)]
        cheap = min(range(n), key=lambda p: paths[p][0] * th[p])
        fast = min(range(n), key=lambda p: th[p])
        x_hat = 1 - tr / min(th)
        plan = [(cheap, x_hat * th[cheap], 1.0), (fast, math.inf, 1.0)]
        got, bnd = run_plan(caps, paths, plan, portable=True), bound_portable(caps, paths)
        ck.ok("Prop 1.10: at constant caps and a common tresp the bound is attained",
              abs(got - bnd) <= 1e-9 * max(bnd, 1e-300) + 1e-12, (th, paths, got, bnd))

    # Proposition 1.10 with a finding rate that rises with speed, mu_p(v) = mu_p (v T_hat(p))^k:
    # findings per unit of progress, mu_p(v) / v, are least at the cap when k <= 1, so the bound
    # with c_hat = min_p mu_p T_hat(p) stands.
    for _ in range(N):
        n = rng.randint(1, 4)
        caps = random_caps(rng, n, rng.choice(["drift", "any", "recheck"]))
        th = [caps.t_hat(p) for p in range(n)]
        paths = [(10 ** rng.uniform(-1.5, 1.0) / th[p], rng.uniform(0, 1.2) * min(th)) for p in range(n)]
        k = rng.choice([0.0, 1.0, rng.uniform(0, 1)])
        rate = lambda p, v, k=k, paths=paths, th=th: paths[p][0] * (v * th[p]) ** k  # noqa: E731
        plan = random_plan(rng, n, min(th))
        got, bnd = run_plan(caps, paths, plan, True, rate), bound_portable(caps, paths)
        ck.ok("Prop 1.10: a finding rate rising with speed no faster than in proportion keeps the bound",
              got <= bnd * (1 + 1e-9) + 1e-12, (k, caps.b, caps.v, paths, plan, got, bnd))
    # Recorded: a rate rising faster than speed (k = 2) lets a slow evader through.
    th0, mu0, tr0 = 1.0, 6.0, 0.25
    caps = Caps([0.0], [[1 / th0]])
    rate2 = lambda p, v: mu0 * (v * th0) ** 2  # noqa: E731
    slow = run_plan(caps, [(mu0, tr0)], [(0, math.inf, 0.02)], True, rate2)
    fast_bnd = bound_portable(caps, [(mu0, tr0)])
    ck.ok("Recorded: with a finding rate rising faster than speed, a slow run beats the bound at the cap",
          slow > 0.9 and fast_bnd < 0.05, (slow, fast_bnd))
    ck.note(f"finding rate rising as speed squared: a run at 2% of the cap succeeds with {slow:.3f}; the "
            f"bound at the cap is {fast_bnd:.4f}")

    # Recorded: no cap. Speed e^(a t) / T_b0 with no re-check, findings only while working. The
    # launch speed meets Corollary 1.6a's line (m = 2, T_d 0.75, tresp 0.25, drift a factor 3 a year).
    beta, td_rec, tresp, m = 0.05, 0.75, 0.25, 2.0
    mu = math.log(1 / beta) / td_rec
    a = math.log(3.0)
    env = Envelope("exp", (a,))
    tb0 = env.G(m * (td_rec + tresp))
    wait = max(0.0, math.log(a * tb0 / math.expm1(a * tresp)) / a)
    run = math.log1p(a * tb0 * math.exp(-a * wait)) / a
    ck.ok("Recorded: without a cap, idling until the run fits inside the response succeeds with certainty",
          run <= tresp * (1 + 1e-12), (wait, run))
    ck.note(f"no re-check, findings only while working: idling {wait:.2f} years, then a run of {run:.3f} "
            f"years (the response is {tresp}), succeeds with certainty; the launch speed met Cor 1.6a's "
            f"line, T_b0 = G(m T_r) = {tb0:.2f} years")
    delta = 0.25
    gamma = math.exp(a * delta)
    sub = 50
    cycles = int(math.ceil((wait + 2 * tb0) / delta))
    bps = [c * delta + j * delta / sub for c in range(cycles) for j in range(sub)]
    caps = Caps(bps, [[math.exp(a * (j + 1) * delta / sub) / tb0 for _ in range(cycles) for j in range(sub)]])
    paths = [(mu, tresp)]
    got = run_plan(caps, paths, [(None, wait, 1.0), (0, math.inf, 1.0)], portable=True)
    bnd = bound_portable(caps, paths)
    ck.ok("Recorded: under re-checks every licence period the same idling evader is held to Prop 1.10",
          got <= bnd * (1 + 1e-9) + 1e-12 and bnd < beta, (got, bnd))
    ck.note(f"the same evader with the line re-checked every {delta} years (Gamma {gamma:.3f}): success "
            f"{got:.2e}, Prop 1.10's bound {bnd:.2e}")

    # Holding hazard: findings at a rate per unit of holding time from launch, idle or not.
    for _ in range(N):
        hz = random_hazard(rng)
        beta = 10 ** rng.uniform(-4, math.log10(0.5))
        tresp = rng.choice([0.0, rng.uniform(0, 3)])
        tr = t_d(hz, beta) + tresp
        if not math.isfinite(tr) or tr <= 0:
            continue
        env = random_envelope(rng, tr)
        tight = rng.random() < 0.3
        tb0 = env.G(tr) * (1.0 if tight else rng.uniform(1, 1.5))
        wait = 0.0 if tight or rng.random() < 0.3 else rng.uniform(0, 2 * tr)
        if tight or rng.random() < 0.3:
            finish = env.G_inv(env.G(wait) + tb0)  # full speed from the end of the wait
        else:
            taus = sorted([wait] + [wait + rng.uniform(0, 2 * tr) for _ in range(rng.randint(0, 5))])
            steps = [(tau, 1.0 if rng.random() < 0.3 else rng.uniform(0.05, 1)) for tau in taus]
            finish = step_finish(env, steps, tb0)
        s = 1.0 if finish <= tresp else math.exp(-hz.phi(finish - tresp))
        at_once = math.exp(-hz.phi(max(0.0, env.G_inv(tb0) - tresp)))
        detail = (hz.kind, hz.params, beta, tresp, env.kind, env.params, tb0, wait, finish)
        ck.ok("Holding hazard: no wait or slower speed beats running at once at full speed",
              s <= at_once * (1 + 1e-9), detail)
        ck.ok("Holding hazard: T_b0 >= G(T_d + tresp) gives success <= beta", s <= beta * (1 + 1e-9), detail)
        if tight:
            ck.ok("Holding hazard: running at once on the line G(T_r) attains beta",
                  abs(s - beta) <= 1e-7 * beta, detail + (s,))

    # Proposition 1.11 (a): progress kept across halts.
    for _ in range(N):
        tb = 10 ** rng.uniform(-1, 1)
        tr_min = rng.uniform(0.01, 1.0) * tb
        same = rng.random() < 0.5
        x, attempts, cover, first_cover = 0.0, 0, 0.0, None
        while True:
            attempts += 1
            tb_i = tb if same else tb * 10 ** rng.uniform(-0.5, 0.5)
            cover += tr_min / tb_i
            if first_cover is None and cover >= 1 - 1e-12:
                first_cover = attempts
            d = rng.choice([0.0, rng.expovariate(10 ** rng.uniform(-1, 2) / tb)])  # finding time
            halt = d + tr_min * (1.0 if rng.random() < 0.5 else rng.uniform(1, 2))
            if (1 - x) * tb_i <= halt:
                break  # the job finishes before the halt
            x += halt / tb_i
            if attempts > 10000:
                break
        detail = (tb, tr_min, same, attempts, first_cover)
        if same:
            ck.ok("Prop 1.11(a): progress kept across halts, success by attempt ceil(T_b / tresp_min)",
                  attempts <= math.ceil(tb / tr_min - 1e-12), detail)
        ck.ok("Prop 1.11(a): and no later than the attempt where sum tresp_min / T_b(H_i) reaches 1",
              attempts <= 10000 and (first_cover is None or attempts <= first_cover), detail)

    # Proposition 1.11 (b): halts remove progress and holdings, lifetime holdings H_tot.
    for _ in range(N):
        mu = 10 ** rng.uniform(-1, 1)
        beta = 10 ** rng.uniform(-4, math.log10(1 / math.e))
        tresp = rng.choice([0.0, rng.uniform(0, 2)])
        m = rng.choice([1.0, rng.uniform(1, 3)])
        tb_line = m * (math.log(1 / beta) / mu + tresp)
        h = 10 ** rng.uniform(-1, 2)
        h_line = h / tb_line  # T_b(H) = h / H
        h_tot = h_line * rng.uniform(1, 20)

        def sigma(hh: float) -> float:
            return 1.0 if h / hh <= tresp else math.exp(-mu * (h / hh - tresp))

        ck.ok("Prop 1.11(b): at a constant rate the line gives mu T_b(H_line) >= 1 when beta <= 1/e",
              mu * tb_line >= 1 - 1e-12, (mu, beta, tresp, m))
        grid = [h_line * (i / 200) for i in range(1, 201)]
        ratios = [sigma(g) / g for g in grid]
        ck.ok("Prop 1.11(b): sigma(H) / H is nondecreasing on (0, H_line]",
              all(r2 >= r1 * (1 - 1e-12) for r1, r2 in zip(ratios, ratios[1:])), (mu, h, tresp, h_line))
        used, sig = 0.0, []
        while used < h_tot - 1e-12:
            hh = h_line if rng.random() < 0.4 else h_line * rng.uniform(0.01, 1.0)
            hh = min(hh, h_tot - used)
            sig.append(sigma(hh))
            used += hh
        p_any = -math.expm1(math.fsum(math.log1p(-s) for s in sig))  # 1 - prod(1 - s), without cancellation
        detail = (mu, beta, tresp, m, h, h_line, h_tot, len(sig))
        ck.ok("Prop 1.11(b): success over all attempts <= sum of sigma(H_i) <= beta H_tot / H_line",
              p_any <= sum(sig) * (1 + 1e-12) and sum(sig) <= beta * h_tot / h_line * (1 + 1e-9), detail)
    # Recorded: beta above 1/e, mu T_b(H_line) < 1, where the proof's step fails.
    beta, mu, h = 0.5, 1.0, 1.0
    tb_line = math.log(1 / beta) / mu
    h_line = h / tb_line
    small = mu * h  # where sigma(H) / H peaks
    n_small = 10
    sum_small = n_small * math.exp(-mu * h / small)
    ck.ok("Recorded: with mu T_b(H_line) < 1, small attempts beat beta H / H_line in the union sum",
          small < h_line and sum_small > beta * n_small * small / h_line, (small, h_line, sum_small))

    # Proposition 1.11 (c): halts remove progress, not holdings.
    for _ in range(N):
        tb = 10 ** rng.uniform(-1, 1)
        tresp = rng.uniform(0, 0.9) * tb
        life = tb * rng.uniform(1, 50)
        t, attempts = 0.0, 0
        while t < life:
            attempts += 1
            d = rng.uniform(0, tb - tresp)  # a finding early enough to halt the attempt
            t += d + tresp * (1.0 if rng.random() < 0.5 else rng.uniform(0, 1))
        ck.ok("Prop 1.11(c): at least floor(Y / T_b) failed attempts fit in a life Y",
              attempts >= math.floor(life / tb), (tb, tresp, life, attempts))
    ck.note(f"Prop 1.11(c): at beta = 0.05 per attempt, 50 attempts succeed together with "
            f"{1 - 0.95 ** 50:.2f}")
    ck.done()


if __name__ == "__main__":
    main()
