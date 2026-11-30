# Appendix: labels and symbols

The paper names its parts with short codes, listed in @tab:labels with a one-line meaning taken from
the text that defines each. D codes are the six definitions; P, A, Y, F and O codes are the sections
of Part I's five perspectives (physical, computational, dynamical, cognitive, organisational); C codes
are the claims and E codes the experiments. Two systems share the letter L. The protocol's six limits
are L1 to L6 in Part II, where each comes with its name ("L2 Undeclared compute"). The six levels of
the verification record are also L1 to L6; they appear in the verification record and in a claim's
standing ("L3 against"). The table marks each as a limit or a level.

Four kinds of derived label lean on these letters without being codes of their own. A claim's parts
are lettered, so C1(c) is part (c) of C1's statement, and E4(b) is part (b) of E4. A red-team finding
is numbered within its claim, so C3.8 is the red team's (L4's) eighth finding on C3. Theorems,
propositions, lemmas, corollaries and assumptions in the formal results are numbered by claim:
Theorem 3.1 belongs to C3, and assumption (A1.8) to C1, not to section A1. Theorems E.1 and E.2 and
Propositions E.3 and E.4 are results on compliance as an equilibrium, not experiments.

Table: The paper's labels, each with its meaning and where it is defined {#tab:labels}

| Label | Meaning | Defined in |
|---|---|---|
| D1 | Superintelligence, the endpoint: a system that beats a named organisation in at least a fraction alpha of the decisive clusters, at matched time and money, on a battery the regime holds | What superintelligence is |
| D2 | Loop gain: K, which exceeds 1 exactly when a research loop compounds with its human-held inputs fixed | What superintelligence is |
| D3 | Breakout time: the shortest time on a path from a party's holdings to C\* | What superintelligence is |
| D4 | Weapons-grade, the line: a holding is inside it if T_b < m * T_r on some path | What superintelligence is |
| D5 | Elicited capability: the score after a named elicitation protocol, with its miss and false-alarm rates | What superintelligence is |
| D6 | Closure: the share of an input's increments obtained without passing a logged, verifiable human-held gate | What superintelligence is |
| P1 | The compute budget: useful operations at a stated precision, on every chip that shapes a model's weights | The physical perspective |
| P2 | Energy per useful operation, and its headroom to the CMOS ceiling and Landauer's bound | The physical perspective |
| P3 | Memory and bandwidth: bandwidth per copy caps serial speed, and interconnect bounds how far training spreads | The physical perspective |
| P4 | The footprint and its floor: the smallest footprint that could produce a run, per site and in aggregate | The physical perspective |
| A1 | Capability as a function of effective compute, training compute times efficiency against a reference algorithm | The computational perspective |
| A2 | The exchange rate: the inference compute that replaces training compute at fixed capability, and the span where that holds | The computational perspective |
| A3 | Algorithmic progress: the yearly fall in compute for a fixed capability, at a stated scale | The computational perspective |
| A4 | Data: the data wall, and generated data where checking is cheaper than generating | The computational perspective |
| A5 | Search and planning: narrow superintelligence where an exact, cheap verifier allows search and self-play | The computational perspective |
| Y1a | The software loop: efficiency grows from research labour, human and AI, and research compute | The dynamical perspective |
| Y1b | The hardware loop: AI designs better chips | The dynamical perspective |
| Y1c | The economic loop: revenue buys compute | The dynamical perspective |
| Y1d | The experiential loop: deployed copies learn from use, against forgetting | The dynamical perspective |
| Y1e | The acquisitive loop: uncontrolled copies multiply | The dynamical perspective |
| Y2 | Runaway versus saturation: a loop above gain 1 amplifies, one below it saturates | The dynamical perspective |
| Y3 | Coupling: loops each below 1 can run away together, which the certificate bounds | The dynamical perspective |
| F1 | Kinds of advantage: speed, copies and quality against a named individual, team or organisation | The cognitive perspective |
| F2 | The decisive functions: AI research, cyber operations, weapons-relevant science, persuasion and strategy, and economic production | The cognitive perspective |
| F3 | Narrow versus general: generality, the decisive clusters in which a system meets the institutional bar | The cognitive perspective |
| F4 | Measuring capability so a protocol can trigger on it: refreshed batteries and the crossover budget | The cognitive perspective |
| O1 | The supply of inputs: each input's narrowest stage, with its concentration, growth, lead time and visibility | The organisational perspective |
| O2 | Race dynamics: the safety a developer gives up because others race | The organisational perspective |
| O3 | Chokepoints: stages a few firms hold, counted per unit at visible plants, whose erosion takes longer than detection and response | The organisational perspective |
| O4 | Covert supply: how long covert programmes went undetected, and how they were found | The organisational perspective |
| L1, limit | Compute held: chip-time counted at a reference precision, with declaration and evaluation above a filter | One limit per mechanism |
| L2, limit | Undeclared compute: no AI chip runs outside the registry or without a valid, logged licence | One limit per mechanism |
| L3, limit | Closed research loops: AI-run changes to a frontier-scale system's training inputs need a logged human approval | One limit per mechanism |
| L4, limit | Distillation, keyed to the teacher: bulk training data from a model above a teacher threshold is a licensed, logged use | One limit per mechanism |
| L5, limit | Self-replication, with release control: no deployment above a replication threshold, and no open release above a lower one | One limit per mechanism |
| L6, limit | Continual-learning updates: update compute counts toward the lineage, with re-evaluation | One limit per mechanism |
| C1 | The line: a holding is inside it if T_b < m * (T_d + T_resp) on some path, and the margin covers estimation error per attempt | The verification record |
| C2 | Breakout time from verified holdings, an accounting frame, with the cap leak as its fixed-compute case | The verification record |
| C3 | Detection as the evader sees it: the miss is a maximum over the evader's paths, dependent channels merged at the larger rate | The verification record |
| C4 | The loop-gain estimator: a design for measuring K at fixed inputs, from a round identity and a budget ladder | The verification record |
| C5 | Elicited capability: miss and false-alarm rates per named budget over a sampled population of organisms | The verification record |
| C6 | The coupled-gain certificate: a bound on rho(K) as a treaty test, issued only when every edge has a measured bound | The verification record |
| C7 | The coalition share: C1 applied to coalitions, the largest admissible share s\*, with the condition for reporting | The verification record |
| C8 | The footprint floor: the aggregate floor as a bound, each channel's margin and crossing year, and the pool's multiple of the floor | The verification record |
| C9 | The licence clock: chip licences fresh by a block hash, ending at a height, valid only once logged | The verification record |
| C10 | The endpoint: superintelligence against a named institution at matched time and money, with a censored crossover budget t\* | The verification record |
| C11 | Closure by input: closure judged input by input against verifiable gates | The verification record |
| C12 | The pathway ranking: the pathways ranked by their effect on the line and how hard they are to see, a judgement | The verification record |
| E1 | Capability against compute, and whether algorithmic progress depends on scale | Experiments |
| E2 | Time horizons: how fast agents' task horizons grow | Experiments |
| E3 | Hidden capability: miss and false-alarm rates on locked organisms, so far a CPU pilot | Experiments |
| E4 | Loop gain: the speedrun's history (a), staged rounds (b), the estimator's simulation (c), gates on and off (d) and a narrow optimiser (e) | Experiments |
| E5 | Detection per path, and the discovery rate of covert programmes | Experiments |
| E6 | Games: published race and agreement models with a regime added, and C7's coalition game | Experiments |
| E7 | Continual learning's update compute | Experiments |
| E8 | The footprint floor against each channel's detection limit | Experiments |
| E9 | Returns to research, with compute's share of research input free | Experiments |
| E10 | The exchange rate, with distillation and the generation-verification gap | Experiments |
| E11 | Coupled loops: C6's certificate on Part I's loop graph | Experiments |
| E12 | Serving speed and copies | Experiments |
| E13 | Energy per useful operation, and the power-trace tamper test | Experiments |
| E14 | The distribution tax of training across sites | Experiments |
| E15 | Scale-dependence ablations | Experiments |
| E16 | Verifier substitution in self-training | Experiments |
| E17 | Transfer from narrow training | Experiments |
| E18 | The cap leak, backtested on the open-closed record | Experiments |
| E19 | The replication reproduction number, in a sandbox | Experiments |
| E20 | The F1 decomposition: speed, copies and quality at matched budget | Experiments |
| E21 | The matched-budget team battery, public part | Experiments |
| E22 | The supply envelope backtest | Experiments |
| E23 | The durability backtest of chokepoints | Experiments |
| E24 | Response latencies in the arms-control record | Experiments |
| E25 | The licence clock and log, on Bitcoin's chain | Experiments |
| E26 | Discovery hazard against footprint | Experiments |
| E27 | Closing the untraced pool | Experiments |
| E28 | Attrition of the untraced pool | Experiments |
| L1, level | An independent prior-art search by a helper that did not propose the claim | The verification record |
| L2, level | A proof, or the reason the claim is empirical | The verification record |
| L3, level | Experiments on real data or models | The verification record |
| L4, level | A red team whose only job is to break the claim | The verification record |
| L5, level | Paperwright's integrity, reviewer and editor desks | The verification record |
| L6, level | A fresh referee who had not seen the work | The verification record |

The symbols are in @tab:symbols. Several letters carry more than one meaning, and the table says
where. Closure is written chi throughout, and e only for energy per useful operation (P2). The symbol r is both the return to
research and, in P4's floor, a chip's peak rate. The symbol s is a coalition's share, the
licence's slack, speed in F1 and, as s_i, an input's share. G, L, N, E, R and zeta each have two
or more meanings too.

Table: The paper's symbols, each with its meaning and where it is defined {#tab:symbols}

| Symbol | Meaning | Defined in |
|---|---|---|
| p | A path to the endpoint: own fleet, cloud, purchase, smuggling or distillation | D3 |
| H | A party's holdings: chips, weights, data, and human and AI research labour | D3 |
| T_b(p) | Breakout time: the shortest time on path p from the holdings to C\* | D3 |
| C\* | The effective compute agreed to reach D1, a convention whose error has no bound | D3 |
| T_d(p) | Detection time: when the channels on p detect a breakout with probability at least 1 - beta; ln(1/beta) / mu at a constant rate | D4; the protocol's line |
| T_resp(p) | Response time: from a confirmed finding to an effective halt, or a high quantile of that time | D4 |
| T_r(p) | The regime's time, T_d(p) + T_resp(p) | D4 |
| m | The margin, at least 1, budgeting error in T_b and T_r | D4 |
| beta | The tolerated chance that a breakout succeeds, per attempt | D4 |
| e_b, e_r | The factors by which T_b and T_r err unsafely; the guarantee holds when e_b * e_r <= m | D4; Formal results |
| mu, mu_p | The detection rate, on a path | The protocol's line; Formal results |
| Phi_p | The cumulative hazard of the first confirmed finding on p | Formal results |
| phi | The most T_b can fall between checks | The protocol's line |
| G | In the formal results, the integral of a run's largest rise in speed, so a line at launch speed must meet phi * G(m * T_r); in F3, generality | Formal results; F3 |
| c_min, x\* | The terms of the line when progress can move between paths (Proposition 1.8) | Formal results |
| T_hat, Gamma | A cap on a path's speed, as a time, and the largest rise in speed between re-checks | Formal results |
| s, s\* | A coalition's share of the accounted fleet, and the largest share that keeps the line | Defection, coalitions and secret programmes |
| h_w | The whole accounted fleet's time to the breakout budget | Defection, coalitions and secret programmes |
| V_i, P_i, R_i | A member's value of success, its penalty if caught and its reward for reporting | Formal results |
| N | A withdrawal notice period; in P3, a model's parameters | Defection, coalitions and secret programmes; P3 |
| w, dev, delta | A member's payoff per period of complying, the worth of a breakout attempt, and the chance the regime continues | Formal results |
| zeta | The chance that the bounds U fail jointly; also a miss chance (Proposition 4.4) and a false-alarm chance in inspection games | Y3; Formal results |
| h | A capped party's headroom to C\*, in OOM | The combined leak of a training cap |
| J | The post-training jumps, in OOM | The combined leak of a training cap |
| S_v | The span inference adds, in OOM | The combined leak of a training cap |
| gamma | The yearly algorithmic gain, the drift | The combined leak of a training cap |
| t | The leak time, max(0, (h - J - S_v) / log10 gamma); in F1, the comparison's time | The combined leak of a training cap; F1 |
| S, R, B | The system, its resources and the battery it is tested on; R also names a member's reward (R_i) | D1 |
| alpha | The fraction of the decisive clusters a system must win | D1; F3 |
| N_d | The number of decisive clusters | D1 |
| O_k | The named organisation the system faces in cluster k | D1 |
| t_k | The wall-clock time both sides get in cluster k | D1 |
| psi_k | The money budget both sides get in cluster k; psi in F1 | D1; F1 |
| t\* | The crossover budget: the largest tested budget at which the system matches the comparison, censored and never extrapolated | D1; F4 |
| n | Copies: the instances held compute sustains at a given speed | F1 |
| K | The loop gain, above 1 when a loop compounds with its human-held inputs fixed | D2; the common form |
| K\* | The margin below 1 against which K's upper bound is compared | Formal results |
| r | The return to research, lambda / b; in P4, a chip's peak rate (r_bar in Theorem 8.1) | The common form; P4 |
| b | The returns exponent | The common form |
| lambda | The return to input | The common form |
| theta, X, E | The growth law's constant, a loop's stock and its input; E is also D5's elicitation protocol | The common form; D5 |
| chi | Closure: the share of its own input a loop's stock supplies; chi_i is input i's closure, s_i its share (Theorem 11.2) | The common form; Formal results |
| e | Energy per useful operation, metered at the facility | P2 |
| Delta_k | Round k's gain | Formal results |
| K_S, r_S, eps_K | The software loop's gain, its return to research, and compute's share of research input | Y1a |
| eps | The elasticity at which revenue buys compute | Y1b to Y1e |
| R_Q, nu, d | The replication reproduction number nu / d: the rate a copy starts new copies over the rate copies are removed | Y1b to Y1e |
| tau | A loop's cycle time | Y2 |
| rho(K) | The spectral radius of the matrix of coupled gains | The common form; Y3 |
| U, K_ij, U_ij | Entrywise upper bounds U_ij on the coupled gains K_ij; rho(U) bounds rho(K) | Y3; Formal results |
| omega | The threshold rho(U) must not exceed, leaving room for drift within T_r | Y3; The edges between loops |
| L | A licence's length in blocks (Proposition 9.1); L(p), a launch-speed time held at re-checks (Corollary 1.10a) | Formal results |
| xi_min | The licence's floor, in blocks per unit of powered time | Formal results |
| N_min, C, T, u | The aggregate chip floor C / (r * u * T) for C operations within T at utilisation u | P4 |
| B_copy, v, z | Memory bandwidth per copy, serial speed and bytes per parameter | P3 |
| r_s | Spearman's rank correlation | O3 |
