# Independent check of two failed reproductions

Two of the program's experiments failed to reproduce a published result: E6 on Proposition 2 of
Emery-Xu, Park and Trager [@emeryxu2024uncertainty], and E9 on Ho and Whitfill's growth of OpenAI's
compute [@ho2025experiments]. Our own code made both calls, so this check was done by a helper that
wrote neither experiment, on 2026-11-28. For the first item, the paper's model and Proposition 2 were
read and a solver was written from the paper alone, before `tools/exp/e06_games.py` was opened. For
the second, the authors' files were fetched and the figure recomputed before E9's function was read.
The scripts are `tools/checks/check_emeryxu_prop2.py` and `tools/checks/check_ho_whitfill_openai.py`.
Both are deterministic and run with `.venv/bin/python`. Each was run twice, and the two outputs were
byte-identical. Numbers they produce are marked "our check" and are not ledger numbers. Numbers from E6 and E9 are ledger links, with the value they had when
this was written.

## Verdicts

| Item | Verdict | Who must act |
|---|---|---|
| Emery-Xu et al., Proposition 2 | **The proposition is wrong as stated.** Its strategy is not a best response at any finite decisiveness m at which it prescribes less than full safety. It holds only in the limit m -> infinity, and trivially where every type plays full safety. E6's reimplementation is right, and its numbers reproduce. | E6's owner: no correction to E6; may cite this check. |
| Ho and Whitfill, OpenAI compute growth | **Both reproduce; the authors revised their data.** The published g_K of 1.3 comes from the first version of their compute file. E9 pinned a commit, made five hours later the same day, that revised the file and gives 1.43. E9's arithmetic is exact. | E9's owner: count it as reproduced on the first-day file, and report the revision. |

## 1. Emery-Xu, Park and Trager: Proposition 2

### What the paper states

The model (pp. 2024 to 2025). Two states draw capabilities x_i, x_j independently and uniformly on
[0, mu]. Each chooses safety s in [0, 1], and its performance is k = x - s. State i wins with the
logistic contest probability exp(m k_i) / (exp(m k_i) + exp(m k_j)), and its expected utility is
s_i Pr(i wins) + (1 - eta) s_j Pr(j wins). Under private information each state knows its own x and
not its rival's. Proposition 2 (p. 2027) says there is a unique symmetric Bayesian Nash equilibrium
in pure strategies, s*(x) = min{ int_{-inf}^x F(c)^eta dc / F(x)^eta, 1 }. Here F is the CDF of
C = X + V_i - V_j, with V ~ Gumbel(1, 1/m) (p. 2026). The difference of the two Gumbels is
logistic with scale 1/m, which is the scale the logistic contest needs. So
F(c) = [softplus(m c) - softplus(m (c - mu))] / (m mu).
Corollary 2.1 gives the risk as 1 - (2 / mu) int_0^mu s*(x) F(x) dx. Figure 2 (p. 2029) plots the
risk at mu = 1.44 and eta = 0.9 for m from 0 to 20, with the private and public curves crossing near
m = 6 (p. 2030).

### Our solver

`tools/checks/check_emeryxu_prop2.py` evaluates F in closed form, and checks it against a direct
numerical convolution (largest difference 2.2e-16). It computes s* by adaptive quadrature from minus
infinity. For each type x it integrates the rival's type over [0, mu] by composite Gauss-Legendre
quadrature (768 nodes; 3,072 for m above 20). It then finds type x's best reply to a rival playing s*
by a 2,001-point search over [0, 1], refined by a bounded scalar search. The deviation gain is
max_s U(s; x) - U(s*(x); x), on 145 types including both end points (49 for m above 20). The
script also evaluates dU/ds at s* wherever s* is interior; it must be 0 there if s* is optimal.

The script also solves for a symmetric equilibrium of the same model. It runs best-response
iteration on 97 types, with the rival's strategy interpolated between them, and certifies the result
by its own deviation gain at the 97 types and at the 96 midpoints between them.

Controls (our check):

- **The m -> infinity limit.** As m grows, s* tends to x / (1 + eta). That is Armstrong et al.'s
  private-information equilibrium with two teams [@armstrong2016racing], s(x) = x / (e n - e + 1)
  at n = 2. The largest difference is 0.049 at m = 20, 0.0039 at m = 100 and 0.00083 at m = 400.
- **Quadrature.** At the top type, the gain is the same to 2e-16 with 48 and with 96 panels at
  m = 6, and to 7e-16 with 192 and with 384 panels at m = 200.
- **The method's floor.** The equilibria it finds, at m = 2, 3, 4, 5, 6, 8, 10, 15 and 20, have a
  largest deviation gain of at most 1.8e-14 at the grid types and at most 1.3e-5 at the midpoints. So
  a gain of order 1e-2 is not a numerical artifact. Undamped iteration settles in 14 to 78 steps at
  every m except 20, where it cycles. There, iteration damped by half settles in 109 more steps.

### Results at the paper's parameters

E6 uses the paper's own Figure 2 parameters, mu = 1.44 and eta = 0.9 (`emery_xu` reads them from
its table, p. 2029). The paper's parameters and E6's are therefore the same, and one table covers
both. Our check:

| m | largest gain from deviating | at type x | s*(x) | best reply | types that gain (over 1e-6) | risk, Corollary 2.1 | risk, s* with the model's win probability | risk, certified equilibrium |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | | 1 | 1 | none | 0.000 | 0.000 | |
| 2 | 0.0134 | 0.78 | 0.865 | 1.000 | 77% | 0.111 | 0.120 | 0.016 |
| 3 | 0.0168 | 1.24 | 0.869 | 1.000 | all | 0.278 | 0.295 | 0.129 |
| 4 | 0.0144 | 1.41 | 0.890 | 1.000 | all | 0.361 | 0.378 | 0.232 |
| 5 | 0.0123 | 1.44 | 0.869 | 0.966 | all | 0.404 | 0.421 | 0.301 |
| 6 | 0.0109 | 1.44 | 0.845 | 0.929 | all | 0.429 | 0.445 | 0.347 |
| 8 | 0.0098 | 1.44 | 0.817 | 0.889 | all | 0.456 | 0.468 | 0.401 |
| 10 | 0.0095 | 1.44 | 0.803 | 0.868 | all | 0.469 | 0.479 | 0.430 |
| 15 | 0.0092 | 1.44 | 0.785 | 0.842 | all | 0.483 | 0.488 | 0.462 |
| 20 | 0.0086 | 1.44 | 0.778 | 0.828 | all | 0.488 | 0.491 | 0.475 |
| 50 | 0.0056 | 1.44 | 0.765 | 0.797 | 35% | 0.493 | 0.494 | |
| 200 | 0.0020 | 1.44 | 0.760 | 0.772 | 4% | 0.495 | 0.495 | |

Payoffs are on the paper's scale, where winning safely is worth 1. At m = 2 three quarters of the
types gain by deviating from s*, and at every m from 3 to 20 every type does. Where s* is interior,
the largest |dU/ds| at s* is 0.20 to 0.35 for m from 2 to 20; at an optimum it would be 0. The
gain shrinks towards 0 only as m grows without bound. The type that gains most always does so by
choosing more safety than s*. The equilibrium we solve has more safety than s* at every type we
list, at every m: at m = 6 it is 0.27 at x = 0, against s*'s 0.22, and 1.00 at x = mu, against
0.84. Its risk is correspondingly lower.
Figure 2's private curve follows Corollary 2.1's column: read from the figure, it is about 0.11,
0.28, 0.36 and 0.40 at m = 2, 3, 4 and 5. It is not the risk of an equilibrium.

At other parameters (our check, 49 types, m = 2, 6 and 20), the result is the same. Figure 3's
mu = 1, eta = 1 gives gains of 0.0187, 0.0107 and 0.0070. mu = 1, eta = 0.5 gives 0 at m = 2 (where
s* is 1 for every type), then 0.0071 and 0.0026. mu = 3, eta = 0.9 gives 0.0064, 0.0033 and 0.0017,
with 43% to 61% of the types gaining. mu = 1.44, eta = 0.3 gives 0 at m = 2 (again s* is 1 for every
type), then 0.0070 and 0.0027. No parameters we tried make s* a best response at finite m, except
where it prescribes full safety for every type.

### Where the derivation goes wrong

The published paper puts its proofs in an Online Appendix A, and we could not open it (the publisher's
supplement page refused the request). A 2022 draft of the same paper, posted by GovAI at
`https://cdn.governance.ai/Information_Hazards_in_AI_Races__current_ver_.pdf`, has its proofs in an
appendix. Its authors mark it "do not cite", so we used it only to find the step that fails, and our
verdict does not depend on it. Its Proposition 2, with n = 2, is the published formula. Its proof
(from p. 40 in the draft's numbering) writes type x_i's expected utility as

```
u_i(k) = s_i F(k^-1(k)) + (1 - eta) int_{k^-1(k)}^inf s(c) f(c) dc,
```

which is the payoff of an all-pay contest: i wins for certain whenever the rival's C = X_j + V_j - V_i
lies below the type that would choose i's performance, and the rival's safety is evaluated at that C.
In the stated model the probability of winning is Pr(k(X_j) + (V_j - V_i) < k_i), not
Pr(X_j + (V_j - V_i) < k^-1(k_i)). The two agree for every k_i only if k(x + n) = k(x) + n, that is,
only if safety does not vary with the type. In the paper's own words (p. 2027), Proposition 2's
safety rises with capability, so the step fails exactly where Proposition 2 differs from
Proposition 1. The rival's safety is also evaluated at s(C) for C outside [0, mu], where no type lies.
Corollary 2.1 makes the same substitution when it takes type x's chance of winning to be F(x).

This also explains why the other cases check out. In the no-information case every type plays the
same safety, the substitution is exact, and Proposition 1 holds. E6 reproduces it to grid error
([3.0e-04](../numbers.md#e6-ex-none-max-diff)). As m grows without bound the noise vanishes, F tends
to the uniform CDF, and Proposition 2 tends to x / (1 + eta), Armstrong et al.'s all-pay equilibrium
[@armstrong2016racing], which is correct. Our gains shrink towards 0 as m grows, as they should.

### E6's code

Only after the above did we read E6 (`tools/exp/e06_games.py`, lines 256 to 420). Its model is the
same as ours, term for term. `ex_F` is our F. `ex_prop2` computes s* by a trapezoid rule on 4,001
points from -40 / m. `ex_br_gain` takes the deviator's payoff as w s + (1 - w)(1 - eta) s_opp,
averaged over a 120-point midpoint grid of rival types, and searches 1,001 safety levels. We found no
error. Its gains reproduce ours: at m = 2 and 3, 0.01342 and 0.01676 against our 0.01342 and 0.01677,
and its maximum is [0.017](../numbers.md#e6-ex-prop2-br-gain-max). At m = 6, 10 and 20 its gains
are 0.01091, 0.00942 and 0.00842 against our 0.01095, 0.00953 and 0.00865. They are slightly lower because
its midpoint grid stops short of x = mu, the type that gains most. Its private-equilibrium risk at
m = 6, [0.35](../numbers.md#e6-ex-private-risk-eq-m6), agrees with ours to 1e-4. So do its other
private-equilibrium risks at m = 2, 3, 4, 5, 8, 10, 15 and 20 (its `details.emery_xu.by_m`); the
largest difference is 8.3e-5. So does
its Corollary 2.1 risk at m = 6, [0.43](../numbers.md#e6-ex-private-risk-paper-m6). Both
implementations confirm E6's statement that Proposition 2's strategy is not an equilibrium.

### What a reader may and may not rest on

- **May**: Proposition 1 (no information), which E6 reproduces and which the derivation above
  shows is exact. Proposition 2's m -> infinity limit, x / (1 + eta). The finding that Proposition 2's
  strategy is not a best response at finite m, at the paper's parameters and at every other set we
  tried. E6's private-equilibrium risks, which two independent solvers now agree on to 1e-4 at m from
  2 to 20. In that equilibrium, private risk rises with m over the range tested, as Proposition 4
  says, and lies above E6's no-information risk at every m tested, as the first half of
  Proposition 5 says. Neither is proved here.
- **May not**: Proposition 2's formula as the equilibrium at any finite m, Corollary 2.1's numbers,
  or Figure 2's private curve. Nor the crossing near m = 6, the second half of Proposition 5 as the
  figure shows it, which rests on that curve. With the certified private equilibrium, the private
  risk at every m tested lies below E6's public risk. For example, at m = 6 the private risk is
  0.3475 (our check) and E6's public risk is [0.44](../numbers.md#e6-ex-public-risk-m6). We did not
  check E6's public solver independently; E6 says it reproduces the paper's own public curve.
- **Not settled here**: uniqueness (we found one symmetric equilibrium, from one starting point), and
  what the published Online Appendix A says. We could not open it.

## 2. Ho and Whitfill: the growth of OpenAI's compute

**Verdict: E9's arithmetic is right, and the published figure also reproduces. The difference is a
data revision by the authors, not an error by either side.** The essay's g_K of about 1.3 a year
comes from the first version of the authors' compute file. E9 pinned a later commit, made the same
day, in which the authors revised that file. E9 should count this estimate as reproduced on the
first-day file and say that the authors' current file gives a higher value.

### What the essay states

Appendix C of [@ho2025experiments] (dated 2025-11-14; read on 2026-11-28) gives, in natural-log growth
rates a year: g_K about 1.3 "from data on OpenAI's annual compute spend", g_L about 0.85 from OpenAI's
staff counts, a compute elasticity eps_K of about 0.67 (a guessed range of 0.59 to 0.75), and g_A
about 1.1. It defines lambda / beta = g_A / (eps_K g_K + (1 - eps_K) g_L). Appendix D adds that with
Cobb-Douglas inputs the explosion parameter is (1 - eps_K) lambda / beta. The essay gives no number
for lambda / beta in Appendix C.

### What we recomputed

We fetched the repository (github.com/parkerwhitfill/epoch_RRD) ourselves and read its history. It
has six commits, all dated 2025-11-14, the essay's date. Only two touch the compute file,
`data/openai_rd_spend_flops.csv`:

- `6272466` ("First commit", 11:43 UTC) adds it.
- `86f8cc0` ("Update numbers", 16:41 UTC) changes it. This is E9's `HW_COMMIT`. Apart from the
  compute file it changes only the figure `figures/openai_returns_violin.png` and a `.DS_Store`.

`code/steady_state.py` fits g_K as the least-squares slope of ln(`estimated_total_flops`) on the
year, using the rows from 2022 to 2025. The file has rows for 2022, 2024 and 2025 only. It fits g_L as
the slope of ln(staff) on the decimal year, for OpenAI's reports from 2022 on, and takes g_A = ln 3
from its constant `NUMERATOR_MULTIPLIER_POINT = 3.0`. `tools/checks/check_ho_whitfill_openai.py`
recomputes all of this from both versions, using the standard library only (our check, not ledger
numbers):

| | first commit `6272466` | pinned commit `86f8cc0` |
|---|---|---|
| g_K, their method (slope of ln FLOPs) | 1.309 | 1.430 |
| the same as a ratio to the published 1.3 | 1.007 | 1.100 |
| g_K from the end points, 2022 to 2025 | 1.300 | 1.435 |
| growth of the spend columns (slope; nominal and 2025 dollars) | 1.040 and 1.009 | 1.040 and 1.009 |
| g_L, their method (5 reports, 2023.06 to 2025.53) | 0.841 | 0.841 |
| lambda / beta at g_A = ln 3, eps_K = 0.67 | 0.952 | 0.889 |
| Appendix D's (1 - eps_K) lambda / beta | 0.314 | 0.293 |
| compute share at which that parameter equals 1 | 0.164 | 0.153 |

The revision leaves every dollar column unchanged and multiplies the FLOPs estimates by 3.59 (2022),
3.81 (2024) and 5.39 (2025). The authors therefore changed how they convert spending into FLOPs, not
the spending itself. Because the factor grows over time, the fitted growth rises from 1.31 to 1.43.

### Why E9 differs

E9 (`tools/exp/e09_returns.py`, `frontier_firm`, lines 455 to 517) uses the same file, the same rows,
the same regression and the same staff filter. Its value, [1.43 per year](../numbers.md#e9-openai-gk),
equals our pinned-commit value to 4e-16, and its g_L, [0.84 per year](../numbers.md#e9-openai-gl),
equals ours exactly. E9's code has no error. It gives "not reproduced" because it pinned the
repository's latest commit, which postdates the number the essay printed. The essay's 1.3 matches only
the first-day file, to within 0.7%. A definition difference is ruled out: the spend columns grow at
about 1.0 a year in both versions, so "compute spend" in the essay means FLOPs bought, not dollars.

### What a reader may and may not rest on

- **May**: the essay's g_K of 1.3 is what the authors' own code gives on their file as first
  published. E9's 1.43 is what the same code gives on the authors' revised file. Both are the
  authors' numbers, made five hours apart. At their central inputs, lambda / beta is below 1 on either
  file (0.95 or 0.89), and Appendix D's parameter is far below 1 (0.31 or 0.29). Nothing in E9 that
  depends only on whether these sit below 1 changes. E9's [r at OpenAI](../numbers.md#e9-openai-r) of
  0.89 uses the revised file and would be 0.95 on the first one.
- **May not**: cite 1.3 and E9's 1.43 as a disagreement between the essay and the data, or count this
  as a failed reproduction. Nor should a reader take either value as a measurement of OpenAI's compute.
  Both are the authors' estimates from spending, through a conversion that the authors themselves
  changed by a factor of 3.6 to 5.4 within one day. The size of that revision is the uncertainty a
  reader should carry.
- **Not checked here**: why the authors revised the conversion (the commit message says only
  "Update numbers"), and whether the essay will be updated.

## Sources opened

- [@emeryxu2024uncertainty]: the published article (the Oxford repository copy cached by E6, and the
  same text from two other hosts), pp. 2019 to 2047. Its Online Appendix A could not be opened.
- [@armstrong2016racing]: the FHI technical report cached by E6, section 2.2.
- [@ho2025experiments]: the essay, read in full on 2026-11-28. Its repository was read at commits
  `6272466` and `86f8cc0`, through GitHub's raw files and its commit history.
- A 2022 draft of the Emery-Xu paper (GovAI, marked "do not cite"), used only to locate the step
  above. It is not cited, and it is not in `research/sources.toml`.
