#!/usr/bin/env python3
"""Check whether Proposition 2 of Emery-Xu, Park and Trager (2024) is a best response in their model.

Source: Emery-Xu, Park and Trager, "Uncertainty, Information, and Risk in International Technology
Races", Journal of Conflict Resolution 68(10), 2019-2047, doi:10.1177/00220027231214996 (key
emeryxu2024uncertainty in research/sources.toml). Written from the paper's text alone: the model
primitives (pp. 2024-2025), Proposition 1's definition of F (p. 2026), Proposition 2 and Corollary
2.1 (p. 2027) and Figure 2 (p. 2029). It does not import or copy tools/exp/e06_games.py.

The model, private information, as the paper states it:
  x_i, x_j independent, uniform on [0, mu]; each state knows its own x and not its rival's.
  Each chooses safety s in [0, 1]; its performance is k = x - s.
  Pr(i wins | k_i, k_j) = exp(m k_i) / (exp(m k_i) + exp(m k_j)) = expit(m (k_i - k_j)).
  E[u_i] = s_i Pr(i wins) + (1 - eta) s_j Pr(j wins).
Proposition 2: s*(x) = min{ int_{-inf}^x F(c)^eta dc / F(x)^eta, 1 }, with F the CDF of
C = X + V_i - V_j, V ~ Gumbel(1, 1/m). V_i - V_j is then logistic with scale 1/m (the scale the
logistic contest function needs), so F(c) = [softplus(m c) - softplus(m (c - mu))] / (m mu).
Corollary 2.1: D_private = 1 - (2 / mu) int_0^mu s*(x) F(x) dx.

What it computes, for each (mu, eta, m):
  1. Deviation gain. The rival plays s*; for each type x on a grid, the gain
     max_s U(s; x) - U(s*(x); x), found by a 2001-point search over [0, 1] refined by a bounded
     scalar search. Zero, to quadrature error, if and only if s* is a best response.
  2. The first-order condition dU/ds at s*(x) where s* is interior (it must be 0 there).
  3. For Figure 2's parameters, a symmetric equilibrium of the same model, found by best-response
     iteration on a 97-type grid starting from s* (undamped, then damped by half where that
     cycles), certified by its own deviation gain at the grid and at the midpoints between grid
     points, and the disaster risk under it.
  4. Disaster risk three ways: Corollary 2.1 as printed; s* played with the model's own win
     probabilities; the certified equilibrium.
Controls: F against a direct numerical convolution; s* against x / (1 + eta), Armstrong et al.'s
all-pay equilibrium, which the paper says is the m -> infinity limit, so the gain must shrink as m
grows; and the certified equilibrium's gain, which shows the floor of the method.

Deterministic: quadrature and grids only, no random numbers. numpy and scipy from .venv.
Run: .venv/bin/python tools/checks/check_emeryxu_prop2.py [--quick] [--part=controls|prop2|other|eq ...]
Progress goes to stderr, the JSON report to stdout.
"""

from __future__ import annotations

import json
import os
import sys
import time

for _var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_var, "1")  # one core: the box is shared

import numpy as np  # noqa: E402
from scipy import integrate, optimize, special  # noqa: E402

FIG2 = {"mu": 1.44, "eta": 0.9}  # Figure 2 caption, p. 2029
FIG3 = {"mu": 1.0, "eta": 1.0}  # Figure 3 caption, p. 2032 (the text says eta = 0.9)
S_GRID = np.linspace(0.0, 1.0, 2001)


def quad_nodes(a: float, b: float, panels: int = 96, order: int = 16) -> tuple[np.ndarray, np.ndarray]:
    """Composite Gauss-Legendre nodes and weights on [a, b]."""
    t, w = np.polynomial.legendre.leggauss(order)
    edges = np.linspace(a, b, panels + 1)
    half = 0.5 * np.diff(edges)
    mid = 0.5 * (edges[1:] + edges[:-1])
    nodes = (mid[:, None] + half[:, None] * t[None, :]).ravel()
    weights = (half[:, None] * w[None, :]).ravel()
    return nodes, weights


def F(c, m: float, mu: float):
    """CDF of C = X + L, X uniform on [0, mu], L logistic with scale 1/m."""
    c = np.asarray(c, dtype=float)
    return (np.logaddexp(0.0, m * c) - np.logaddexp(0.0, m * (c - mu))) / (m * mu)


def F_by_convolution(c: float, m: float, mu: float) -> float:
    """The same CDF by direct numerical integration, as a control on the closed form."""
    val, _ = integrate.quad(lambda x: special.expit(m * (c - x)), 0.0, mu, epsabs=1e-14, epsrel=1e-13)
    return val / mu


def prop2(x, m: float, mu: float, eta: float) -> np.ndarray:
    """Proposition 2's strategy at each x (any order), integrating F^eta from -infinity."""
    x = np.atleast_1d(np.asarray(x, dtype=float))
    order = np.argsort(x)
    out = np.empty_like(x)
    f_eta = lambda c: F(c, m, mu) ** eta  # noqa: E731
    lo = min(-60.0 / (eta * m), -1.0)
    total, _ = integrate.quad(f_eta, -np.inf, lo, epsabs=1e-16, epsrel=1e-13)
    prev = lo
    for idx in order:
        xi = x[idx]
        piece, _ = integrate.quad(f_eta, prev, xi, epsabs=1e-15, epsrel=1e-13, limit=200)
        total += piece
        prev = xi
        out[idx] = min(total / F(xi, m, mu) ** eta, 1.0)
    return out


class Game:
    """The private-information race at (mu, eta, m), with the rival's strategy on quadrature nodes."""

    def __init__(self, mu: float, eta: float, m: float, panels: int | None = None):
        panels = panels or panels_for(m)
        self.mu, self.eta, self.m = mu, eta, m
        self.xn, self.wn = quad_nodes(0.0, mu, panels=panels)

    def set_rival(self, s_nodes: np.ndarray) -> None:
        self.sn = np.asarray(s_nodes, dtype=float)
        self.kn = self.xn - self.sn

    def payoff(self, s, x: float) -> np.ndarray:
        """Interim expected utility of type x choosing each s, the rival's type integrated out."""
        s = np.atleast_1d(np.asarray(s, dtype=float))
        p = special.expit(self.m * (x - s[:, None] - self.kn[None, :]))
        vals = s[:, None] * p + (1.0 - self.eta) * self.sn[None, :] * (1.0 - p)
        return vals @ self.wn / self.mu

    def d_payoff(self, s: float, x: float) -> float:
        """dU/ds at s for type x."""
        p = special.expit(self.m * (x - s - self.kn))
        dens = self.m * p * (1.0 - p)
        e = lambda v: float(v @ self.wn / self.mu)  # noqa: E731
        return e(p) - s * e(dens) + (1.0 - self.eta) * e(self.sn * dens)

    def best_response(self, x: float, grid: np.ndarray = S_GRID) -> tuple[float, float]:
        u = self.payoff(grid, x)
        k = int(np.argmax(u))
        lo, hi = grid[max(k - 1, 0)], grid[min(k + 1, len(grid) - 1)]
        res = optimize.minimize_scalar(lambda s: -self.payoff(s, x)[0], bounds=(lo, hi), method="bounded",
                                       options={"xatol": 1e-12})
        if -res.fun > u[k]:
            return float(res.x), float(-res.fun)
        return float(grid[k]), float(u[k])

    def gains(self, types: np.ndarray, own: np.ndarray) -> dict:
        """Deviation gain of each type from its prescribed safety `own`."""
        rows = []
        for x, s0 in zip(types, own):
            s_br, u_br = self.best_response(x)
            u0 = float(self.payoff(s0, x)[0])
            foc = self.d_payoff(s0, x) if 1e-9 < s0 < 1 - 1e-9 else None
            rows.append((float(x), float(s0), s_br, max(u_br - u0, 0.0), foc))
        g = np.array([r[3] for r in rows])
        i = int(np.argmax(g))
        focs = [abs(r[4]) for r in rows if r[4] is not None]
        return {
            "max_gain": float(g[i]),
            "at_x": rows[i][0],
            "prescribed_s": rows[i][1],
            "best_response_s": rows[i][2],
            "share_of_types_gaining_over_1e-6": float(np.mean(g > 1e-6)),
            "max_abs_foc_at_interior": float(max(focs)) if focs else None,
        }

    def risk(self, s_nodes: np.ndarray) -> float:
        """1 - E[winner's safety] with the model's own win probabilities."""
        k = self.xn - s_nodes
        p = special.expit(self.m * (k[:, None] - k[None, :]))
        win_safety = (self.wn * s_nodes) @ p @ self.wn
        return float(1.0 - 2.0 * win_safety / self.mu**2)


def panels_for(m: float) -> int:
    """Quadrature panels on [0, mu]: the contest's logistic has width 1/m, so steeper m needs more."""
    return 48 if m <= 20 else 192


def corollary_21(m: float, mu: float, eta: float) -> float:
    """Corollary 2.1 as printed: 1 - (2 / mu) int_0^mu s*(x) F(x) dx."""
    xn, wn = quad_nodes(0.0, mu, panels=panels_for(m))
    return float(1.0 - 2.0 / mu * np.sum(wn * prop2(xn, m, mu, eta) * F(xn, m, mu)))


def solve_equilibrium(game: Game, start: np.ndarray, types: np.ndarray, tol: float = 1e-7,
                      schedule: tuple = ((1.0, 300), (0.5, 900))) -> tuple[np.ndarray, int, float, float]:
    """Best-response iteration on `types`, the rival's strategy being the linear interpolant. It runs
    undamped first and, if that has not settled (it cycles at high m), damped by half from where it
    stopped. Returns the strategy, the iterations, the last step and the damping it ended with. The
    step cannot fall far below 1e-8, the precision of each best response; the deviation gain, checked
    afterwards, is what certifies the result."""
    sv = start.copy()
    coarse = np.linspace(0.0, 1.0, 201)
    it, step, damping = 0, np.inf, schedule[0][0]
    for damping, n_iter in schedule:
        for _ in range(n_iter):
            it += 1
            game.set_rival(np.interp(game.xn, types, sv))
            br = np.array([game.best_response(x, coarse)[0] for x in types])
            step = float(np.max(np.abs(br - sv)))
            sv = sv + damping * (br - sv)
            if step < tol:
                return sv, it, step, damping
    return sv, it, step, damping


def check_prop2(mu: float, eta: float, m: float, n_types: int) -> dict:
    if m > 20:
        n_types = min(n_types, 49)
    game = Game(mu, eta, m)
    game.set_rival(prop2(game.xn, m, mu, eta))
    types = np.linspace(0.0, mu, n_types)
    out = game.gains(types, prop2(types, m, mu, eta))
    out.update({"mu": mu, "eta": eta, "m": m,
                "risk_corollary_21": corollary_21(m, mu, eta),
                "risk_prop2_true_win_prob": game.risk(game.sn)})
    return out


def controls() -> dict:
    mu, eta = FIG2["mu"], FIG2["eta"]
    conv = max(abs(float(F(c, m, mu)) - F_by_convolution(c, m, mu))
               for m in (1.0, 6.0, 20.0) for c in (-1.0, 0.0, 0.3, 0.72, 1.44, 2.5))
    xs = np.linspace(0.05, mu, 12)
    limit = {str(m): float(np.max(np.abs(prop2(xs, m, mu, eta) - xs / (1 + eta)))) for m in (20.0, 100.0, 400.0)}
    quad = {}
    for m, panels in ((6.0, 48), (6.0, 96), (200.0, 192), (200.0, 384)):
        game = Game(mu, eta, m, panels=panels)
        game.set_rival(prop2(game.xn, m, mu, eta))
        s0 = float(prop2([mu], m, mu, eta)[0])
        quad[f"m={m:g} panels={panels}"] = game.best_response(mu)[1] - float(game.payoff(s0, mu)[0])
    return {"F_closed_form_vs_convolution_max_abs": conv, "prop2_minus_x_over_1_plus_eta_max_abs": limit,
            "gain_at_top_type_by_quadrature": quad}


def log(msg: str) -> None:
    print(f"[{time.process_time():7.1f}s cpu] {msg}", file=sys.stderr, flush=True)


def main() -> int:
    quick = "--quick" in sys.argv
    parts = {a.split("=", 1)[1] for a in sys.argv if a.startswith("--part=")} or {"controls", "prop2", "other", "eq"}
    n_types = 49 if quick else 145
    report: dict = {}
    if "controls" in parts:
        report["controls"] = controls()
        log("controls done")

    if "prop2" in parts:
        report["prop2_fig2"] = []
        for m in [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 15.0, 20.0, 50.0, 200.0]:
            report["prop2_fig2"].append(check_prop2(FIG2["mu"], FIG2["eta"], m, n_types))
            log(f"prop2 m={m:g}: gain {report['prop2_fig2'][-1]['max_gain']:.5f}")

    if "other" in parts:
        other = [FIG3, {"mu": 1.0, "eta": 0.5}, {"mu": 3.0, "eta": 0.9}, {"mu": 1.44, "eta": 0.3}]
        report["prop2_other_parameters"] = []
        for q in other:
            for m in (2.0, 6.0, 20.0):
                report["prop2_other_parameters"].append(check_prop2(q["mu"], q["eta"], m, 49))
                log(f"other mu={q['mu']} eta={q['eta']} m={m:g}: gain "
                    f"{report['prop2_other_parameters'][-1]['max_gain']:.5f}")

    if "eq" not in parts:
        print(json.dumps(report, indent=1, sort_keys=True))
        return 0
    eq_rows = []
    types = np.linspace(0.0, FIG2["mu"], 49 if quick else 97)
    mids = 0.5 * (types[1:] + types[:-1])
    eq_ms = [float(a.split("=", 1)[1]) for a in sys.argv if a.startswith("--eq-m=")]
    for m in eq_ms or ([2.0, 6.0, 20.0] if quick else [2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 15.0, 20.0]):
        game = Game(FIG2["mu"], FIG2["eta"], m)
        start = prop2(types, m, FIG2["mu"], FIG2["eta"])
        sv, iters, step, damping = solve_equilibrium(game, start, types)
        log(f"equilibrium m={m:g}: {iters} iterations, last step {step:.1e}, damping {damping}")
        game.set_rival(np.interp(game.xn, types, sv))
        cert_grid = game.gains(types, sv)
        cert_mid = game.gains(mids, np.interp(mids, types, sv))
        eq_rows.append({
            "m": m, "iterations": iters, "last_step": step, "final_damping": damping,
            "certificate_max_gain_grid": cert_grid["max_gain"],
            "certificate_max_gain_midpoints": cert_mid["max_gain"],
            "risk_equilibrium": game.risk(game.sn),
            "risk_corollary_21": corollary_21(m, FIG2["mu"], FIG2["eta"]),
            "max_abs_equilibrium_minus_prop2": float(np.max(np.abs(sv - start))),
            "equilibrium_s_at": {f"{x:.2f}": round(float(s), 4) for x, s in zip(types[::12], sv[::12])},
            "prop2_s_at": {f"{x:.2f}": round(float(s), 4) for x, s in zip(types[::12], start[::12])},
        })
    report["equilibrium_fig2"] = eq_rows

    print(json.dumps(report, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
