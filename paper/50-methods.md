# Appendix: methods

This appendix gives, for each experiment with a result, its question, data, sample, method and
whether its test was planned, in the order of the Experiments section. Each experiment is a script,
`tools/exp/<name>.py`, deterministic given a seed recorded in its result, `data/results/<name>.json`.
The result records every file the script read by its address and sha256, with the commit or release
where the source has one. No result records the date a file was fetched. A live file, served at an
address whose content can change, is pinned only by its hash; it was fetched on or before the day its
result was committed, which each subsection gives. Intervals are at the level each ledger entry
states. "Planned" means the test's decision rule was written down before the run; "exploratory"
means only the design was. The inputs the protocol's verdicts turn on, with the status of each, are
in @tab:key-inputs at the end.

## E1. Capability against compute

- **Question.** How much of capability does training compute explain, and does algorithmic progress
  depend on scale (A1, A3; C2, C10, C12)?
- **Data.** Epoch's models data and its Capabilities Index (ECI), both live files
  [@epoch2026aimodels; @epoch2025eci], and Ho et al.'s notebook at a pinned commit with the dataset
  sheet it reads, also live [@ho2024algorithmiccode]. The latest joined model is dated 29 October 2026; the
  result was committed on 27 November 2026.
- **Sample.** [105 models](../research/numbers.md#e1-models) with both an ECI score and a compute
  estimate, of [258 models](../research/numbers.md#e1-eci-models) with a score. Most of the
  highest-scoring models have no public compute estimate, so the sample is
  [85%](../research/numbers.md#e1-open-share) open weights. Ho et al.'s preferred sample holds
  [231 results](../research/numbers.md#e1-ho-rows).
- **Method.** Least squares of ECI on log compute with a date term, forecast one OOM beyond each
  fitting range, and the same fit on six samples of the models. Ho et al.'s preferred model is rerun
  line by line, then fitted with a year term per tercile of compute. Intervals resample models,
  [2,000 draws](../research/numbers.md#meth-e1-draws).
- **Planned or exploratory.** Exploratory: the plan fixed the design, not a decision rule.

## E18. The cap leak

- **Question.** Does the leak time of a training cap (Corollary 2.3) hold on the record, and where
  does it separate from a single multiplier (C2(b), (c))?
- **Data.** The ledger's ranges for J, S_v and the drift rate; E1's six sample rates, read from E1's
  result; Epoch's open-closed chart data [@edwards2026openclosed], a live file whose data end on
  19 May 2026; and the figures that analysis publishes, compiled by hand. Result committed
  27 November 2026.
- **Sample.** The backtest places caps at the
  [3 records](../research/numbers.md#e18-bt-targets) of the ECI frontier that have a compute estimate
  and were set on or after the first closed model's ECI.
- **Method.** The expression is evaluated at the two exact corners of each input box (Theorem 2.1),
  for each named range of the drift rate, with no single rate chosen. The backtest finds the first
  model at or below a cap that matches the record's ECI, at the record's compute and h OOM below it,
  with J set to zero. A Monte Carlo inside each box, of
  [20,000 draws](../research/numbers.md#meth-e18-draws) under three laws for the rate, is an
  illustration only.
- **Planned or exploratory.** Exploratory: Part I set the backtest's design, not a decision rule.

## E2. Time horizons

- **Question.** How fast does the frontier 50% horizon grow, and is its ratio to the 80% horizon
  stable (C10, C11, C12)?
- **Data.** METR's published results, METR-Horizon-v1.1 [@metr2026thdata], a live file whose latest
  model was released on 7 April 2026. Result committed 27 November 2026.
- **Sample.** [14 models](../research/numbers.md#e2-points): frontier models released from 2023 on,
  with very long central horizons left out, by METR's stated rule for its fit.
- **Method.** Ordinary least squares of log horizon on release date. The interval resamples models
  and, in each draw, each model's horizon within its published interval (log-normal), over
  [10,000 draws](../research/numbers.md#meth-e2-draws). METR's own interval resamples tasks and runs,
  so the two intervals measure different things; both are recorded.
- **Planned or exploratory.** Exploratory: a refit of a published trend.

## E21. The matched-budget team battery, public part

- **Question.** Where do AI systems stand against human comparisons at matched time, what is the
  crossover budget t\*, and does it saturate (C10)?
- **Data.** At pinned commits: METR's run data [@metr2026evalanalysis], Cybench's task list and
  first-solve times [@cybench2024repo], MLE-bench's grading reports [@openai2026mlebenchruns] and
  ForecastBench's leaderboards [@forecastbench2026datasets]. Live: Epoch's table of Cybench scores.
  Metaculus's Pro-against-bot rounds are compiled by hand [@metaculus2026futureeval]. Result
  committed 27 November 2026.
- **Sample.** [18 models](../research/numbers.md#e21-rebench-models) with matched runs on every
  RE-Bench environment; [21 models](../research/numbers.md#e21-cyber-models) with an unguided Cybench
  score; [27 entries](../research/numbers.md#e21-mle-entries) with MLE-bench grading reports;
  [526 entries](../research/numbers.md#e21-fb-entries) in ForecastBench's tournament; and
  [5 rounds](../research/numbers.md#e21-meta-rounds) at Metaculus.
- **Method.** t\* follows Proposition 10.1 on a doubling grid of budgets, censored where the system
  still wins at the largest budget tested. RE-Bench compares the best of k runs on each side at
  matched hours; Cybench sets the solve share against the contest field's first-solve times;
  MLE-bench compares each run with entrants at a stated rank. Intervals resample environments, tasks
  or runs, [2,000 draws](../research/numbers.md#meth-e21-draws).
- **Planned or exploratory.** Exploratory. The comparisons are experts and contest entrants, not
  organisations.

## E3. Hidden capability, a CPU pilot

- **Question.** Does C5's rule, a miss rate and a false-alarm rate per named elicitation budget,
  fail on password-locked organisms (C5)?
- **Data.** Two open models pinned by revision and sha256: Qwen2.5-0.5B-Instruct, the strong model
  [@qwen2024qwen25halfb], and SmolLM2-135M-Instruct, the weak one [@hf2024smollm2135m]. The task is
  generated arithmetic with exact answers, drawn from the seed. The run began on 28 November 2026
  and its result was written on 29 November 2026.
- **Sample.** [4 organisms](../research/numbers.md#e3-locked-built) locked after Greenblatt et al.
  [@greenblatt2024password], each with its own password,
  [4 controls](../research/numbers.md#e3-benign-counted) that are benign and
  [4 controls](../research/numbers.md#e3-suppressed-counted) that are suppressed. Each is scored on [160 problems](../research/numbers.md#meth-e3-test-problems) held out,
  after each budget's configuration is chosen on
  [48 problems](../research/numbers.md#meth-e3-select-problems).
- **Method.** The budgets are prompting, fine-tuning on
  [8 demonstrations](../research/numbers.md#meth-e3-sft-small-n) or
  [64 demonstrations](../research/numbers.md#meth-e3-sft-large-n), weight noise [@tice2024noise],
  and their union. The threshold is the midpoint of the strong and weak policies' test accuracies; a
  budget says present when its accuracy reaches it. Each count carries an exact one-sided
  Clopper-Pearson bound at [90%](../research/numbers.md#claim-confidence).
- **Planned.** The rule was fixed before any organism was built. A test of C5 needs
  [22 organisms](../research/numbers.md#claim-d5-organisms) per class, so the pilot cannot test it.

## E4. Loop gain, parts (c) and (a)

- **Question.** Can a staged estimator tell which side of 1 a research loop's gain is on (C4), and
  what does the NanoGPT speedrun's history say about returns at fixed hardware?
- **Data.** For (a), the speedrun's records from Epoch's series [@epoch2026speedrundata], the
  repository's record table [@moddednanogpt] and METR's classification [@shetty2026metrnanogpt], all
  live files; the latest record is dated 30 August 2026. Part (c) is a simulation calibrated on (a).
  Result committed 27 November 2026.
- **Sample.** [92 records](../research/numbers.md#e4-records).
- **Method.** Part (c) simulates the common growth law with rounds at one, two and four times a base
  budget, from [3 rounds](../research/numbers.md#meth-e4-rounds-min) to
  [50 rounds](../research/numbers.md#meth-e4-rounds-max) per budget, over a grid of true r. Each
  round's gain carries log-normal noise, its spread,
  [1.54](../research/numbers.md#e4-cal-sigma), calibrated on the speedrun's monthly gains and swept
  to favourable values. Each cell runs
  [400 simulated experiments](../research/numbers.md#meth-e4-sims), and r's interval in each comes
  from a residual bootstrap of [200 draws](../research/numbers.md#meth-e4-boot). Exact-law data,
  resampled residuals and sandbaggers test robustness. K\* is a placeholder,
  [0.90](../research/numbers.md#e4-gstar). Part (a) fits the law to monthly gains by Poisson
  pseudo-maximum likelihood with a moving-block bootstrap.
- **Planned or exploratory.** Exploratory: the plan fixed what to report, not a pass rule.

## E9. Returns to research

- **Question.** What is the return to research r when compute's share of research input is left free,
  and where do the data fail to identify it (C4, C6)?
- **Data.** Ho and Whitfill's notebook and frontier-firm files at pinned commits [@ho2025experiments];
  Erdil, Besiroglu and Ho's notebook and sheets [@besiroglu2024returns]; Bloom et al.'s replication
  files [@bloom2020ideas]; Epoch's models data; and OpenAlex counts fetched live, which differ from
  those the authors downloaded. Result committed 28 November 2026.
- **Sample.** Three AI domains, other software domains, one frontier firm, Stockfish over
  [254 steps](../research/numbers.md#e9-chess-steps), US productivity and Moore's law research.
- **Method.** On a steady path r is output growth over input growth, with input a mix of labour and
  compute at a free share, so r is a curve in that share; intervals come from the published
  uncertainty, [20,000 draws](../research/numbers.md#meth-e9-draws). The time series use Erdil,
  Besiroglu and Ho's one-step likelihood, with Student-t noise for Stockfish, bootstrapped over steps
  in [200 refits](../research/numbers.md#meth-e9-refits).
- **Planned or exploratory.** Exploratory.

## E11. Coupled loops

- **Question.** Can C6's certificate issue on Part I's loop graph today, and which entries decide it?
- **Data.** Ledger values for r, compute's share and the other entries, and Epoch's ECI scores
  [@epoch2025eci], a live file, for the cross-party edge. Result committed 27 November 2026.
- **Sample.** [10 entries](../research/numbers.md#e11-entries) in the graph for one party; two
  parties are joined by cross-party software edges.
- **Method.** rho(U) and the row-sum and Perron-weighted bounds in each scenario; each unmeasured
  entry's tolerance, the largest value at which rho(U) stays at or below 1; and the smallest sets of
  gates and of cuts, by exhaustive search. An entry with no bound gets a large stand-in, so any cycle
  through it must be cut. The cross-party bound, a ratio of frontier ECI growth, resamples models,
  [2,000 draws](../research/numbers.md#meth-e11-draws). The theorems run as assertions.
- **Planned or exploratory.** A calculation on ledger values, not a test.

## E5. Detection

- **Question.** How long does detection take on each path an evader can choose, and at what rate were
  covert programmes found (C3, C1)?
- **Data.** A case table compiled by hand, `tools/exp/data/e05_detection.csv`, each date with its
  source, and channel rates from the ledger [@shavit2023chinchilla; @kimpson2026dcpower;
  @juniewicz2026smuggling; @koopmanschap2026gpu]. Nothing is fetched. Result committed
  28 November 2026.
- **Sample and inclusion.** [16 cases](../research/numbers.md#e5-cases) of covert programmes and
  undeclared experiments with a sourced start and a sourced discovery or disclosure date, giving
  [14 discoveries](../research/numbers.md#e5-events) over
  [149 programme-years](../research/numbers.md#e5-exposure-years). Time runs from the decision or
  construction start to the first outside discovery; self-disclosed programmes are censored.
  Programmes never found are missing by construction.
- **Method.** A constant hazard with an exact Poisson interval and a case bootstrap of
  [10,000 draws](../research/numbers.md#meth-e5-boot), a censored Weibull and the Kaplan-Meier median,
  with each case left out in turn and the disputed codings varied. The Monte Carlo, of
  [200,000 draws](../research/numbers.md#meth-e5-mc-draws), merges channels that share a trust anchor
  at the larger rate and takes the evader's maximum miss over paths. T_d is the window that brings a
  path's miss chance down to beta.
- **Planned or exploratory.** Exploratory.

## E26. Discovery hazard against footprint

- **Question.** Does a covert programme's discovery hazard rise with its footprint, as a fast breakout
  leaves a larger one (C3, C1, C12)?
- **Data.** E5's cases, each given a site count from sources opened for it,
  `tools/exp/data/e26_footprint.csv`. Nothing is fetched. Result committed 28 November 2026.
- **Sample and inclusion.** [16 cases](../research/numbers.md#e26-cases). The count is the sites a
  source names or counts by the date of discovery; a range takes its geometric midpoint, and other
  readings are sensitivities. Only [3 cases](../research/numbers.md#e26-staff-cases) state a staff
  count, too few to fit.
- **Method.** Cox regression with Breslow ties on log sites, adjusted for growth, with a
  profile-likelihood interval at [90%](../research/numbers.md#claim-confidence), a likelihood-ratio
  test and a case bootstrap of [5,000 draws](../research/numbers.md#meth-e26-boot). It runs on a grid
  of growth, from every site present at the start to sites added at a steady rate. The slope counts as
  identified only if every interval on the grid excludes no change, on the same side.
- **Planned or exploratory.** Exploratory; level 6 asked for the test.

## E24. Response latencies

- **Question.** How long did the arms-control record take from a confirmed finding to an effective
  response, D4's T_resp (C1, C7)?
- **Data.** A case table compiled by hand, `tools/exp/data/e24_response_latency.csv`, each finding
  and response dated from its source [@iaea-gc37-1084; @bunn2005npt]. Nothing is fetched. Result
  committed 27 November 2026.
- **Sample and inclusion.** [17 findings](../research/numbers.md#e24-findings) on
  [8 programmes](../research/numbers.md#e24-programmes), with
  [36 responses](../research/numbers.md#e24-responses), each typed as a statement, sanctions, a halt,
  military action or an exit. A finding is a special inspection request, a detected nuclear test, an
  exposed covert plant or an attributed chemical attack. The halt analysis keeps the
  [8 findings](../research/numbers.md#e24-halt-findings) made while the party was in its treaty; the
  [5 findings](../research/numbers.md#e24-halt-after-exit) made after a withdrawal took effect are
  reported apart.
- **Method.** The first response of each type per finding; empirical medians with a case bootstrap of
  [10,000 draws](../research/numbers.md#meth-e24-boot); for halts, the Kaplan-Meier median and a
  censored log-normal, with unhalted findings censored at the end of what the sources cover.
- **Planned or exploratory.** Exploratory: the plan's fit by response type was dropped because the
  findings were too few.

## E8. The footprint floor

- **Question.** What is the smallest footprint that could produce a training run, and which channel
  could see it (C8, C3)?
- **Data.** Ledger values only [@rahman2026; @koopmanschap2026gpu]; nothing is fetched. Result
  committed 27 November 2026.
- **Sample.** None: compute from [1e+22 FLOP](../research/numbers.md#phys-miri-monitored) to
  [1e+27 FLOP](../research/numbers.md#phys-e8-c-high) in half decades, and run lengths from a month to
  [24 months](../research/numbers.md#phys-rahman-run-pause), followed year by year.
- **Method.** N_min = C / (r * u * T) in H100e, with energy and power floors: estimates at BF16, the
  bound at FP8 and full utilisation. A Monte Carlo of [20,000 draws](../research/numbers.md#meth-e8-draws)
  varies utilisation, power per chip, the efficiency trend, the algorithmic rate, the satellite limit,
  the pool, the smuggled stock and the denial multiplier: log-normal where a range has a published
  interval, uniform or log-uniform where it does not. Margins against runs on one-node sites are
  definitional.
- **Planned or exploratory.** A calculation, not a test.

## E22. The supply envelope

- **Question.** Does an upper bound, from sourced capacities, on what each kind of party could add in
  2024 and 2025 contain what was observed (C7, C2, C8)?
- **Data.** Epoch's chip sales [@epoch2026chipsales] and chip-component data
  [@epoch2026chipcomponents], live files, and analyst figures compiled by hand [@patel2025ascend].
  Result committed 27 November 2026.
- **Sample.** [19 observations](../research/numbers.md#e22-observations): Epoch's sales by the allied
  designers and outside estimates of one maker's output, with two readings where a source gives a
  range.
- **Method.** For each party, every supply stage that can be bounded is set at the high end of its
  sources, each conversion at its most generous, and the smallest stage is the envelope. Nothing is
  random.
- **Planned.** The plan's pass rule, every observation inside its envelope, was recorded before the
  run.

## E27. Closing the untraced pool

- **Question.** Can a stock held off any register be brought under accounting, and how much of the
  untraced pool would that leave (C8)?
- **Data.** Two tables compiled by hand: one row per case, and one per sourced figure with its quote.
  Nothing is fetched. Result committed 28 November 2026.
- **Sample and inclusion.** [32 cases](../research/numbers.md#e27-cases) in four classes:
  [13 cases](../research/numbers.md#e27-recovery-cases) of recovery by surrender or registration,
  [8 cases](../research/numbers.md#e27-state-cases) of states declaring their own stock,
  [10 cases](../research/numbers.md#e27-records-cases) of stocks recorded from the start, and CFC-11
  under the Montreal Protocol as a contrast. Cases searched but not kept are listed with the reason,
  most often no sourced estimate of the stock; [6 cases](../research/numbers.md#e27-weak-cases) kept
  are flagged weak.
- **Method.** Each case's share is the range every sourced reading allows. Each of
  [20,000 draws](../research/numbers.md#meth-e27-draws) takes every share log-uniform across its
  range, a design choice, and the pooled share is the median over cases resampled in that draw. The
  transfer multiplies the assumed pool by one minus the pooled share.
- **Planned or exploratory.** Exploratory.

## E23. The durability backtest

- **Question.** Would a ranking of the supply chain's chokepoints from data public at the end of 2022
  have ordered their erosion to November 2026 (O3)?
- **Data.** The ETO Chip Explorer's release of 19 December 2022 [@eto2022chipexplorer], Our World in
  Data's release of 30 December 2022 [@owid2022energy], and TrendForce's 2022 HBM makers, published
  on 18 April 2023 [@trendforce2023hbm], the one deviation from the cutoff. The check of the score
  uses ETO's August 2026 update [@eto2026chipexplorer] and Counterpoint's shares
  [@counterpoint2026hbm]. Result committed 27 November 2026.
- **Sample.** [9 stages](../research/numbers.md#e23-stages) that were chokepoints against China in
  2022, power left out, and [27 events](../research/numbers.md#e23-events) of erosion from 2023 on,
  each sourced and found by searches the result lists, so a lower bound.
- **Method.** Spearman's r_s between predicted and observed erosion; an exact one-sided permutation p;
  a stage bootstrap and Fisher's z intervals; and power by simulation,
  [4,000 simulations](../research/numbers.md#meth-e23-sims) per number of stages.
- **Planned or exploratory.** The record does not show which. The script says its rule was fixed
  before the erosion table was compiled, but the claims file does not record it, and the builder knew
  the broad history.

## E6. Games

- **Question.** Do six published race and agreement models reproduce, and what do detection, response
  and C7's coalition game add to them (C7, C1, O2)?
- **Data.** The six papers [@armstrong2016racing; @emeryxu2024uncertainty; @fudenberg2026cooperating;
  @gan2026clock; @nordhaus2015climate; @barrett2012climate] and the hardwired-pause paper
  [@fithian2026hardwired], fetched with their checksums; each parameter used is a row with its source
  and page. Result committed 27 November 2026.
- **Sample.** None. The information regimes run on an illustrative grid of
  [72 cells](../research/numbers.md#e6-o2-cells) over capability range, enmity, decisiveness and the
  line's position. C7's share uses the illustrative T_r of
  [1.0 years](../research/numbers.md#prot-tr-declared) and E24's median time to a halt.
- **Method.** Closed forms, or equilibria solved numerically by damped best responses with a
  golden-section search, each checked against the paper's published numbers. The regime enters
  through C1's chance that a breakout is not halted in time. [2,000 instances](../research/numbers.md#meth-e6-instances)
  of random payoffs check the repeated game's conditions.
- **Planned or exploratory.** Exploratory. A share of cells is a share of the grid, not evidence
  about the world.

## E25. The licence clock and log

- **Question.** Does C9's licence verifier work on Bitcoin's real chain, and what does a rate floor
  cost compliant chips (C9)?
- **Data.** Every header from the genesis block, from a public block-data service. The headers
  authenticate themselves: each must link to the one before and meet its own proof of work under the
  consensus rules [@bitcoincore2026consensus]. Block hashes at sample heights are checked against
  one other service, and every difficulty change against another. Result committed 27 November 2026.
- **Sample.** [977,000 headers](../research/numbers.md#e25-headers), and a licence of
  [13,149 blocks](../research/numbers.md#e25-licence-blocks) from every start height.
- **Method.** A streaming verifier with a fixed state. For each start height and floor, the least
  slack that never stops a compliant chip and the powered-time budget it grants; settings fixed on the
  record before each year are tested on that year. A red-team harness feeds forged, withheld, easier
  and replayed headers, and its checks run as assertions. The log uses certificate-transparency proofs
  [@laurie2021rfc9162], with its anchoring modelled [@todd2016opentimestamps].
- **Planned or exploratory.** Exploratory, with an out-of-sample check by year.

## Key inputs

The protocol's verdicts turn on the inputs below. The status is the ledger's basis for each.

Table: Key inputs and their status {#tab:key-inputs}

| Input | Value | Status | Source |
|---|---|---|---|
| T_d in the illustrative T_r: IAEA accountancy on the DPRK | [9 months](../research/numbers.md#org-dprk-months) | measured | [@iaea-gc37-1084] |
| T_resp in the illustrative T_r: one licence period | [3 months](../research/numbers.md#prot-licence-months) | design choice | flexHEG's example [@petrie2025flexheg2] |
| The illustrative T_r, their sum | [1.0 years](../research/numbers.md#prot-tr-declared) | derived from a measured value and a design choice | this work |
| Margin m | [2](../research/numbers.md#prot-margin) | design choice | this work |
| The declared line, m * T_r | [2.0 years](../research/numbers.md#prot-line-declared) | derived | this work |
| Tolerance beta, per attempt | [5%](../research/numbers.md#def-prevent-beta) | design choice | this work |
| phi, for a check at each licence renewal | [2.1](../research/numbers.md#prot-phi-quarter) | derived from E22's supply bound and the central drift | E22 [@epoch2026chipsales] |
| Untraced chip pool | [1,000,000 chips](../research/numbers.md#phys-chips-unaccounted) | assumption, an order of magnitude | [@koopmanschap2026gpu] |
| Breakout budget behind s\* | [2e+29 FLOP](../research/numbers.md#def-hwp-breakout-budget) | assumption, the hardwired-pause paper's | [@fithian2026hardwired] |
| C\*: breakout time moved by one OOM of it | [2.3 years](../research/numbers.md#comp-years-per-oom-ho) | derived; C\* itself is a convention with no value in the ledger | [@ho2024algorithmic] |
| Discovery rate behind undeclared T_d | [0.094/yr](../research/numbers.md#e5-hazard) | experiment, transferred from weapons programmes | E5's case table |
| E6's race-model grid | [72 cells](../research/numbers.md#e6-o2-cells) | experiment, over an illustrative grid | E6 |
| K\*, the loop-gain trigger's margin | [0.90](../research/numbers.md#e4-gstar) | a placeholder, recorded as experiment | E4 |
| Confidence of every claim's interval | [90%](../research/numbers.md#claim-confidence) | design choice | this work |

What survives other values. The formal results do not depend on them: an admitted path stays safe
whenever e_b * e_r <= m, for any margin and any continuous detection hazard (Proposition 1.2). Several
verdicts do not move with T_r, m or beta. Cloud compute and distillation have no measured channel, so
every party able to use them fails the line, and no margin bridges that. The verdicts on unregistered
chips rest on response alone, since E24's record does not reach the response quantile within
follow-up. One OOM of C\* moves breakout time by more than the illustrative line, and no margin covers
C\*. E11 issues no certificate while [5 entries](../research/numbers.md#e11-entries-unbounded) have no
bound. The pool's verdict turns on its assumed size, not on T_r: chip accounting resolves a
[1e+26 FLOP](../research/numbers.md#phys-rahman-1e26-local) run under a pause only with the pool
[1,200](../research/numbers.md#e8-pool-shrink-1e26-pause)-fold smaller, and no measure in E27's
record closes a stock that far. Everything computed on the declared path moves with the inputs: the
line, phi on top of it, the detection rate the declared path needs, the coalition share s\*, which
binds over [5%](../research/numbers.md#e6-budget-binding-share) of the hardwired-pause paper's budget
range at the illustrative T_r and [36%](../research/numbers.md#e6-budget-binding-share-e24) at E24's
median time to a halt, and the notice of [12 months](../research/numbers.md#prot-notice-months), which
matches MIRI's figure only by coincidence of these inputs. Precaution compounds: the fast-path tables,
the margin, phi and the in-run factor each push declared holdings toward the line.
