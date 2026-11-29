# Level 1, second pass: the searches no one had run

This is a level 1 check of the searches that [the verification record](../07-verification.md) lists as
not yet run, and of the one its level 6 table adds (finding m9): mixing rival blocs into the inspection
beacon. It was run on 2026-11-28 by a helper that proposed none of the ideas. For each idea it starts
from the statement in [the claims file](../04-claims.md) (C3, C9, C11, C12) or in
[Part II](../06-protocol.md) (the five pieces of the protocol), reads the idea and not the case made
for it, and searches as a skeptical reviewer would.

**How the search was run.** "Web" is the agent's web search tool, standard mode unless marked
"extended". "arXiv API" is export.arxiv.org. Identifiers were checked against Crossref and doi.org.
Where a publisher's server refused automated requests (a proof-of-work bot check on the Polish
mathematical library, an OpenReview challenge page, HTTP 403 from the NRC, the BIS, EUR-Lex and
medRxiv), a capture of the same file in the Internet Archive's Wayback Machine was opened instead,
and that is said where it happened. Every work relied on below was opened, and the passage relied on
is quoted with its page or section. A work found but not opened is named as such and not relied on.
Figures quoted here are the sources' own, copied from the place named beside them; no model number
appears in this file.

Sources already in `research/sources.toml` are cited in the usual way. Sources not yet there are
named by a proposed key in backticks, with their identifier; the last section gives each as a TOML
entry for the owners to add, after which those keys can be cited the usual way too.

"Not found" below is a statement about these searches, not about the world.

## C3: Fréchet's 1935 bounds on a union

**The statement, as the claims file gives it.** "Channels resting on one trust anchor, or fed by one
source of tips, merge into one at the larger rate, the rate under the strategy the evader plays ...
merging at the larger rate is safe under any dependence, the sum only under independence." The
claims file names Fréchet's 1935 paper as the usual source of the bound, but does not cite it,
because neither level 6 nor the authors could open it.

**What was opened.** The full paper, all nine pages (379 to 387), in the publisher's own scan:
Maurice Fréchet, "Généralisations du théorème des probabilités totales", Fundamenta Mathematicae 25
(1935), 379 to 387, DOI 10.4064/fm-25-1-379-387 (`frechet1935bounds`). The DOI resolves to the
publisher's page (IMPAN), whose download link points to the Polish digital mathematics library
(matwbn.icm.edu.pl, file fm25132.pdf); that server answered every automated request with a
proof-of-work bot check (HTTP 403), which was not solved. EuDML's record (eudml.org/doc/212798)
links to the same file. The Wayback Machine's index lists captures of it from 2011 to 2023; the 2023
capture was opened, and its SHA-1 digest matches the digest the index records for each of the five
captures listed, so it is the same file the publisher serves. The scan has no text layer; the pages were
read as images. Gallica and NUMDAM were not tried, since the publisher's scan was open. Note that
the printed title is plural ("Généralisations"), while Crossref and EuDML give it in the singular.

**What the paper says.** Section II, "Les inégalités les plus précises limitant P" (page 380), takes
events H_1, ..., H_n with known probabilities p_1, ..., p_n and P the probability that at least one
occurs, with nothing known about their dependence. Page 381, inequality (4):

> "ω(p_1, p_2, ..., p_n) ≤ P ≤ Π(p_1, p_2, ..., p_n) en appelant ω(p_1, p_2, .., p_n) le plus grand
> des nombres p_1, p_2, ..., p_n et Π(p_1, p_2, ..., p_n) le plus petit des nombres 1 et
> p_1 + p_2 + ... + p_n."

[ω is the largest of the p_i and Π the smaller of 1 and their sum.] It then proves both bounds sharp:

> "Non seulement ce système d'inégalités peut rendre des services quand, ayant besoin d'estimer P,
> on ne connait que les p_i, mais encore *il est impossible d'obtenir mieux dans ces conditions*."

[Not only can this system of inequalities serve when only the p_i are known, but it is impossible to
do better under these conditions.] The lower bound is attained by nesting every event inside the most
probable one ("des événements fortuits H_j ... n'ayant lieu que si G a lieu", page 381); the upper by
disjoint events (page 382). Pages 382 and 383 give the dual bounds (7) and (8) on the probability that
all occur, and call the lower one Boole's inequality; section III (pages 383 to 387) extends both to
countably many events. The summary (page 387): "L'auteur détermine *les plus précises* de ces
inégalités" [the author determines the sharpest of these inequalities].

**How it bears on C3.** Read with p_c = 1 - exp(-mu_c * t), "merge at the larger rate" is exactly
Fréchet's lower bound ω: whatever the dependence, the chance that some channel in the group detects
by t is at least the largest single channel's, and no rule that knows only the separate rates can
promise more, because nested channels attain it. The sum of rates is exact only under independence,
where the miss is exp(-sum of mu_c * t); Fréchet's upper bound, min(1, sum of p_c), holds under any
dependence but is never the safe side for a detector. Level 6 called the rule textbook; this is the
paper the textbook bound comes from.

**Searches tried.**

1. Crossref: `10.4064/fm-25-1-379-387` (title, author, volume, pages confirmed).
2. doi.org, followed to the publisher's page and its download link (bot check, HTTP 403).
3. Web: `Fréchet "Généralisation du théorème des probabilités totales" Fundamenta Mathematicae 25 1935 pdf`
   (EuDML record, the publisher's page, secondary sources; no open PDF in the results).
4. EuDML record 212798 (full-text and PDF links, both to the blocked server).
5. Wayback Machine availability and index queries for the PDF's address (five captures; one opened).

**Verdict: prior work.** The merging rule is Fréchet's sharp lower bound on the probability of a
union [`frechet1935bounds`], 1935, section II, inequality (4) and its proof of sharpness. It can now
be cited, not only named.

## C12: Bostrom 2014, chapter 2, "Paths to superintelligence"

**The statement, as the claims file gives it.** Seven pathways "ranked by how much each changes the
line (it shortens T_b or lengthens T_r) and how hard it is to see", in an order the claims file calls
a judgement. Among its refuters: "A prior ranking of loops and supply routes together, for instance in
the unopened chapter."

**What could and could not be opened.** The book itself (Oxford University Press, 2014,
ISBN 978-0-19-967811-2) was not opened. Both Internet Archive copies of it are print-disabled loans,
and the archive's search-inside service returned "Item not available"; the Google Books API refused
with a daily quota error (HTTP 429); a retailer's link that looked like a sample PDF was an HTML page;
Goodreads highlight pages returned empty bodies. No open copy was found. Three things were opened
instead:

- **The author's own summary of the chapter's paths**, an article by Bostrom in The Conversation,
  25 September 2014 (`bostrom2014fiveways`), whose byline says he "is the author of Superintelligence:
  Paths, Dangers, Strategies".
- **A section-by-section summary of chapter 2**, with page numbers, in Katja Grace's reading group on
  the book: "Superintelligence Reading Group 3: AI and Uploads" (30 September 2014, `grace2014srg3`;
  reading "'Artificial intelligence' and 'Whole brain emulation' from Chapter 2 (p22-36)") and "SRG 4:
  Biological Cognition, BCIs, Organizations" (7 October 2014, `grace2014srg4`; "'Biological
  Cognition' and the rest of Chapter 2 (p36-51)"). The registry already holds the same series' fifth
  post [@grace2014forms].
- **The same group's summary of chapter 14's "Pathways and enablers"** (17 March 2015,
  `grace2015srg27`), opened because it is where the book compares paths by their effect on risk.

These are a secondary summary and the author's later article, not the chapter; a reader with the book
should check the quotations attributed to it below.

**What chapter 2 says about the paths and their order.** The paths are "artificial intelligence,
whole brain emulation, biological cognition, brain-computer interfaces, and networks and
organizations" (SRG 3, summary). On their order, per SRG 4's summary with the book's pages:
"Brain-computer interfaces seem unlikely to produce superintelligence (p51)"; "Whole brain emulation
and biological enhancement are both likely to succeed after enough incremental progress in existing
technologies. Networks and organizations are already improving gradually"; "The path to AI is less
clear, and may be discontinuous. Which route we take might matter a lot, even if we end up with
similar capabilities anyway. (p50)"; and, in its recap of the book so far, "Most of these probably
lead to machine superintelligence ultimately." Recursive self-improvement appears inside the AI path,
as "seed AI" and an "intelligence explosion" (SRG 3). In his own article Bostrom gives no order of
arrival: "There are several paths of development that should get there eventually, but we don't know
which of them will get there first." He orders them instead by desirability: the mathematical
"top-down" approach "would be a more desirable development path than neuromorphic AI"; brute force
"is undesirable for the same reason"; and "Perhaps the most attractive path to machine
superintelligence would be an indirect one, on which we would first enhance humanity's own biological
cognition."

**What chapter 14 adds.** Per SRG 27's summary, the book judges enablers by their effect on risk:
"Hardware progress means machine intelligence will arrive sooner, which is probably bad"; more
hardware means "less understanding is likely to be needed to build machine intelligence, and
brute-force techniques are more likely to be used. These probably increase danger"; "On balance, more
hardware seems bad, on the impersonal perspective"; and "Brain emulation is coupled with 'neuromorphic'
AI: if we try to build the former, we may get the latter. This is probably bad."

**Searches tried.**

1. Web: `Bostrom Superintelligence "Paths to superintelligence" chapter abstract Oxford Academic`
   (no chapter abstract found).
2. Open Library ISBN record; Internet Archive advanced search (two copies, both print-disabled);
   the archive's search-inside service (refused); Google Books API (quota error).
3. Web: `"Superintelligence reading group" "Paths to superintelligence" Katja Grace 2014 summary chapter 2`
   (SRG 3, SRG 4, SRG 27 opened).
4. Web: `Bostrom "paths that lead to superintelligence" "increase our confidence that we will eventually get there"`
   (the author's Conversation article opened; Goodreads highlights not readable).
5. Web: `"does not entail that there are multiple destinations" Bostrom superintelligence`
   (only reader highlights; not relied on).

**Verdict: C12 stands as an application and a judgement; the refuter does not fire on what could be
opened.** Chapter 2 compares technological routes (AI, emulation, biology, interfaces,
organisations) by feasibility and continuity, and the author declines to say which arrives first; it
is not a ranking of loops and supply routes by their effect on a breakout line. Chapter 14 is closer
than the claims file allows: it judges which routes and enablers to speed or slow by their effect on
risk, and judges compute growth bad on balance, which bears on C12's place for scaling of declared
compute. That is an older judgement-based comparison of pathways by effect on risk, at the level of
technologies, and the pathways chapter should credit it once someone opens the book; until then it
can be credited through `grace2015srg27`. Confidence: moderate, since the chapter's own text was not
read.

## C11: the two 2026 works that could decompose closure by input

**The statement, as the claims file gives it.** "For each input to the next model (compute, weights,
data, research labour, money, cross-party transfer of research results), closure e_i is the share of
increments obtained without a logged human-held gate the regime can verify." Its refuter: "The two
unopened works decompose closure by input."

**Finding them.** The earlier report gave descriptions, not titles: "the criticality author's 2026
conference paper on research-agent ecosystems" and "a 2026 essay on compute bottlenecks in a CES model
of AI research". The identifications below are this search's.

**The first: Burtsev's workshop paper.** "Recursive Criticality in AI Research-Agent Ecosystems",
Mikhail Burtsev, a poster at the NeurIPS 2026 workshop "Agents in the Wild: Safety, Security, and
Beyond" (OpenReview id U9YPZSYcCx, `burtsev2026ecosystems`). A second workshop version, "Critical
Dynamics of AI Self-Improvement" (Foundations of Agentic Systems Theory workshop, OpenReview id
JcCVI2UQGA, `burtsev2026fast`), has the same model. Only their abstracts could be opened, on the
NeurIPS pages: OpenReview served a challenge page to every request, its API refused with HTTP 403,
and the Wayback Machine holds no capture. The abstract: "We develop a dynamical criterion for
distinguishing these regimes in AI-enabled R&D systems that include models, tools, human oversight,
evaluations, training infrastructure, and deployment. A delayed capability model yields a recursive
reproduction number ... given by realized recursive gain divided by research-frontier hardening ...
Extending the analysis to interacting research actors replaces the scalar criterion with the spectral
radius of a transfer matrix." The long version of the same model, already in the registry
[@burtsev2026criticality], was opened in full. Its closure is one scalar: "Let 0 ≤ χ(x, t) ≤ 1
denote the fraction transmitted through the research pipeline. The realized recursive gain is
g(x, t) = χ(x, t)a(x, t)" (section 2.1, equation 2). It names what lowers closure without splitting it:
"Human review, experimental capacity, secure execution, and other bottlenecks can bind as throughput
rises, so χ may depend on operating scale as well as capability." Compute enters only as a possible
influence on the scalar: "Compute can also alter recursive dynamics when it increases operational
closure, strengthens research gain or shortens development cycles" (section 4.2). Its multi-actor
matrix is indexed by organisations, not by inputs.

**The second: an essay on compute bottlenecks.** Satya Benson, "Modeling a Constant-Compute
Automated AI R&D Process", LessWrong, 12 March 2026 (`benson2026constantcompute`). It models research
with two inputs, compute and researcher hours, in a Jones-style idea production function, and argues
that "CES is static: it describes how contemporaneous inputs combine into contemporaneous output
within a given period", so that "You could put a CES inside a Jones-style model as the within-period
aggregator". No gates, no closure, no input beyond compute and labour. A third 2026 candidate was
opened because the search returned it: Benjamin Jones, "Artificial Intelligence in Research and
Development", IPR working paper WP-26-09, version of 13 March 2026 (`jones2026aird`). Its cover asks
that the draft not be quoted, so it is described, not quoted: a task-based model of AI in research
across fields, in which the share of research tasks AI performs, AI's productivity at them and a
bottleneck parameter set AI's effect. It is the lineage of [@aghion2017ai], which C11 already credits,
and has no gates and no closure by input.

**Searches tried.**

1. Web: `Mikhail Burtsev 2026 research agents ecosystem self-improvement criticality conference paper`
   (both NeurIPS pages found and opened).
2. OpenReview PDF and API for both papers (challenge, HTTP 403); Wayback availability (none).
3. arXiv API: `au:Burtsev_M` sorted by date, and `au:Burtsev AND (ti:criticality OR ti:recursive OR abs:closure)`
   (no other 2026 version).
4. Web: `2026 essay compute bottlenecks CES production function AI research automation elasticity of substitution software intelligence explosion`
   (Benson's essay and Jones's paper opened; the 2025 works it also returned are already credited,
   such as [@whitfill2025bottlenecks]).

**Verdict: neither decomposes closure by input; C11's level 1 verdict stands, extends prior work,
narrowly.** Burtsev's closure is one fraction of the whole pipeline, with its bottlenecks named but
not separated; Benson's and Jones's models split research by compute and labour, or by task, without
gates. The refuter "the two unopened works decompose closure by input" does not fire. One gap remains:
the full text of the workshop paper was not read, only its abstract and the long version of its
model.

## C9: offline header checks on constrained hardware, and trusted time

**The statement, as the claims file gives it.** The chip "keeps h, the height of the tip of the chain
with the most work it has seen, and a counter t of its own powered time"; "Only the most-work chain
counts, re-evaluated as headers arrive". Its refuter: "A hardware-wallet or trusted-time design that
already checks headers offline on a constrained secure element, which L1 did not search, would make
E25 a replication." Its plan: "the check on a constrained secure element itself".

**Closest works found, each opened.**

- **An offline Bitcoin signer on a microcontroller that verifies the header chain.** The Validating
  Lightning Signer (`vls2026signer`), open source, has a port for STM32F412 and STM32F413 discovery
  boards (its `vls-signer-stm32` README). Its chain tracker starts "from a checkpoint if exists or from
  genesis otherwise" and accepts a new tip only if it links to the last ("Check hash is correctly
  chained"), is mined ("Ensure correctly mined (hash is under target)") and keeps the difficulty rule
  (`validate_retarget` at each retarget boundary, and unchanged `bits` between them), with a maximum
  reorganisation depth (`MAX_REORG_SIZE`) (vls-core 0.14.0, `chain/tracker.rs`). It uses the
  resulting height for deadlines: "The security of the user's funds is dependent on timely on-chain
  response to certain events, such as nearing HTLC expiry or remedying a breach" (docs, "Heartbeat").
  Its design note faces C9's fed-chain problem directly: "We assume that the signer has no network
  connectivity. The signer has to depend on an external data source for identifying the longest
  chain. Without this information, a minority of the hash-power, together with a sibyl attack can
  fool us into following a minority chain", and answers it with a block-rate alarm: "we assume that
  the nominal hash power produces a block every 10 minutes. If we see a significant enough slowdown in
  the block rate, we suspect that an attack is in progress and alert the operator" (docs, "Oracle",
  section "SPV Security"). How it differs: a microcontroller, not a certified secure element; an
  alarm to an operator, not a stop; no licence and no powered-time budget.
- **A block-rate floor's false alarms, measured on Bitcoin's real record.** The same project's
  `blockgap` (`vls2021blockgap`) reads real headers from a Bitcoin node: it "Starts evaluating at
  block 391000 (start of 2016)", "Counts blocks in the last 4 hours (expecting 24 blocks)" and
  "Reports recent block counts of 6 or less (25% hash power)", concluding "This demonstrates that
  less than one such hash power fluctuation occurs per year" (README). The design note calls it a
  simulation, but the script queries a node for real headers. How it differs: one window and one
  floor, read off block timestamps, with no trusted local clock; E25 sweeps floors and slack against
  powered time, sets a budget on the record and tests it out of sample.
- **Time from block headers for offline constrained devices.** BlockQuick (`letz2019blockquick`,
  IACR ePrint 2019/579, opened through a Wayback capture because ePrint returned a bot challenge) is
  a super-light client "for Blockchain Validation on Constrained Devices", motivated by devices that
  "can be offline, e.g. in storage or on the shelf, for many years" and must establish "The current
  time" before checking certificates (section 1). How it differs: a reputation table over Ethereum
  miners' signatures, not proof of work, and no expiry.
- **Already credited:** Tesseract's rate floor on headers per unit of trusted time
  [@bentov2019tesseract] and the height clock with a monotone checkpoint inside a TEE
  [@mouallem2026alerting].

Found, not opened, not relied on: T3E and Triad, trusted time for TEEs from a TPM or a cluster of
enclaves, which per the search summary do not use block headers; an SGX light client (BITE, USENIX
Security 2019); a TrustZone SPV wallet design (arXiv 2506.17988). No mainstream hardware wallet was
found that verifies headers in its secure element.

**Searches tried.**

1. Web: `Validating Lightning Signer chain tracker block headers proof of work embedded STM32 signer validates chain`.
2. Web: `hardware wallet secure element verify Bitcoin block headers SPV on device smart card JavaCard header chain verification`.
3. Web: `trusted time secure enclave TPM blockchain block headers as time source offline device paper T3E Triad trusted timestamps`.
4. Web, extended: `"block headers" "secure element" OR "smart card" OR "microcontroller" trusted time OR expiry offline verification proof-of-work light client constrained device paper`
   (BlockQuick; nothing on a secure element).
5. Direct reads: the VLS repository tree, README, STM32 README, `docs/security/heartbeat.md` and
   `docs/security/oracle.md` (GitLab API); `ChainTracker` documentation and source (docs.rs); the
   `blockgap` repository.

**Verdict: prior work for the offline header check on constrained hardware and for measuring a rate
floor on the real record; E25 is not a replication, but part of it repeats a known measurement.** An
open-source offline signer already verifies chaining, proof of work and retargets from a checkpoint on
an STM32 microcontroller and uses the height for deadlines [`vls2026signer`], and its project measured
a block-rate alarm's false positives on Bitcoin's record since 2016 [`vls2021blockgap`]. Not found: the
check on a certified secure element, a licence expiring at a height, the powered-time budget, a
budget set on the record and tested out of sample, the minimum-work refusals, or forged forks priced
under the greatest-height and most-work rules; those parts of E25 stand. The refuter fires in part:
C9's planned prototype would port a known check to a smaller and harder device, not do it first, and
E25's finding on the rate floor should cite `blockgap` as the earlier measurement of the same kind.

## Part II: the two-stage loop-gain rule

**The statement, as Part II gives it.** In the table of what is ours: "The two-stage rule (upper bound
on K gates, lower bound escalates) | Withdrawn with the trigger". The trigger section adds that "a
lower bound above 1 counts as evidence, not as a stage of a rule". So: gate while the upper confidence
bound on the loop gain exceeds K*, escalate once the lower bound exceeds 1.

**Closest works found, each opened.**

- **Three zones set by the two error rates.** The Basle Committee's backtesting framework of January
  1996 (`bcbs1996backtesting`, opened through a Wayback capture because bis.org returned a bot page)
  sorts results into green, yellow and red because one threshold cannot control both errors: "there
  is no threshold number of exceptions that yields both a low probability of erroneously rejecting an
  accurate model and a low probability of erroneously accepting all of the relevant inaccurate models.
  It is for this reason that the Committee has rejected an approach that contains only a single
  threshold." Green is where "the possibility of erroneously accepting an inaccurate model is low",
  red where "the probability of erroneously rejecting an accurate model on this basis is remote", and
  in between "the supervisor should encourage a bank to present additional information about its
  model before taking action (yellow zone)" (section on the definition of the zones). This is the
  two-stage rule's shape: one bound controls misses and gates, the other controls false alarms and
  escalates.
- **Subcriticality accepted only below an upper limit with a margin.** NUREG/CR-6698, January 2001
  (`nureg2001cr6698`, opened through a Wayback capture because nrc.gov returned HTTP 403): "This
  difference, called the bias, and the uncertainty associated with the bias are used in combination
  with additional subcritical margin to establish an upper safety limit (USL). Subcriticality is
  assured if calculated results are below the USL", with the bias bounded by a one-sided tolerance
  limit "with a 95% confidence that 95% of the data lies above" it (abstract; section 2.4 on the
  statistical treatment). This is the
  gating half: a system counts as subcritical only if its estimate, after an allowance for its
  uncertainty, sits below a limit set with a margin below 1.
- **Two thresholds on AI capability.** Google DeepMind's Frontier Safety Framework sets "alert
  thresholds", "which we set marginally earlier than our CCLs. Crossing these thresholds indicates a
  CCL may be reached in the foreseeable future" and triggers a response plan [@gdm-fsf-v3-1-2026]
  (definitions). How it differs: thresholds on capability levels, not on confidence bounds of one
  estimate.
- The duality of tests and confidence intervals behind each half is textbook, as the formal file's
  Proposition 4.4 already says.

Found, not opened: a 2020 medRxiv preprint (DOI 10.1101/2020.02.08.20021311) that, per the search
summary, tests whether the upper confidence limit of R stays below 1; medRxiv returned HTTP 403.

**Searches tried.**

1. Web: `NUREG/CR-6698 guide for validation of nuclear criticality safety calculational methodology upper subcritical limit k_eff plus 2 sigma pdf`.
2. Web: `decision rule upper confidence bound below threshold allow lower confidence bound above threshold escalate reproduction number R policy "upper bound" "lower bound" above 1 intervention`.
3. Direct reads: the Basle Committee's backtesting framework (bcbs22); NUREG/CR-6698; the Frontier
   Safety Framework 3.1.

**Verdict: prior work.** A three-zone rule that gates on one error and escalates on the other is the
Basle traffic light of 1996, and a subcriticality limit on an upper bound with a margin is criticality
safety's upper safety limit. The rule is withdrawn already; if E4(b) revives it, Part II's table
should credit both rather than "none".

## Part II: the renewal evidence list, with periods set per holding

**The statement, as Part II gives it.** "A licence lapses unless renewed on evidence. Renewal needs,
in the log, the holder's current declarations, each chip's attested powered time and location, the
inspections granted and no unreconciled discrepancy, and k signatures from licensors outside the
holder's bloc, each signing by a published rule that checks that evidence"; and "periods set per
holding from the line, short near it and long far from it, so a withheld signature bites late where
the line has room".

**Closest works found, each opened.**

- **Renewal conditioned on inspections and reports, with shorter periods for higher concern.** RAND's
  hardware-enabled governance paper [@kulp2024hem] has a licensing authority that inspects and renews:
  "Facilities are even inspected by the licensing authority and the license is renewed multiple times",
  and an evader who forges renewals "without meeting reporting requirements for renewing the license"
  (section "Illustrative Scenarios"). It ties the period to concern: "If concerns are high, this
  latency could be reduced by providing licenses for smaller quantities that must be renewed more
  frequently" (its description of Offline Licensing).
- **Verification intervals set by distance to a weapon.** The IAEA's conversion time "is used to
  determine timely detection requirements under the Safeguards Criteria", running from "Order of days
  (7–10)" for plutonium or HEU metal to "Order of months (3–12)" for low enriched uranium
  [@iaea-glossary-2022] (entry 3.20 and Table 2). This is "short near the line, long far from it",
  with conversion time as the distance.
- **Licence length as a trade-off.** flexHEG weighs update latency against operator burden: "if
  devices need a new license every three months, they could ignore an update for that much time. This
  pushes in the direction of making the license renewal time shorter ... However, with very frequent
  license renewals, the burden on operators becomes more significant" [@petrie2025flexheg2]
  (section on enforcing updates). Location as a condition of operation: "refuse to operate if they
  are not sufficiently close to some particular trusted landmark(s)" [@aarne2025flexheg3].

**Searches tried.** Direct reads, for "renew", "inspect", "report" and "location": the RAND paper
(full text), flexHEG Parts II and III (full text), the offline-licensing report [@petrie2024offline]
(which ties a licence to clock cycles, not to evidence), and the IAEA glossary for "timeliness" and
"conversion time".

**Verdict: prior work, assembled.** Renewal on inspection and reports, and shorter periods where
concern is higher, are in [@kulp2024hem]; periods scaled to the distance from a weapon are the IAEA's
timeliness logic [@iaea-glossary-2022]; the period's trade-off is flexHEG's. Not found as a list: the
particular evidence (attested powered time and location, no unreconciled discrepancy) with a published
signing rule per licensor, and a period read off this program's own line. Both are applications of
the line (C1), not contributions; the table's "none until searched" can become "prior work".

## Part II: log replicas under rival operators

**The statement, as Part II gives it.** "The log runs as replicas under rival operators, each signing
that it holds an entry after publishing it, and a chip accepts a licence only with t such signatures.
Hiding an accepted licence then needs t replicas to collude, while more than n - t refusing stalls
issuance." Part II's table guessed "a data-availability committee".

**Closest works found, each opened.**

- **A data availability committee.** StarkEx's validium mode (`starkex-dac`): balances "are sent to
  several well known and trusted parties who are members of the Data Availability Committee (DAC). A
  state update is valid and accepted onchain only if at least a quorum of the committee members sign
  a state update. Specifically, they sign that they know all the new vault balances", with the cost
  stated: "Using a DAC requires trust in the committee members" (documentation, "Data
  availability"). This is the rule, with a chain in place of the chip.
- **Witness cosigning.** CoSi (`syta2016cosi`): "a scalable witness cosigning protocol ensuring that
  every authoritative statement is validated and publicly logged by a diverse group of witnesses
  before any client will accept it", demonstrated "in the context of timestamping and logging
  authorities" (abstract).
- **Distinct log operators.** Chrome's Certificate Transparency policy (`chrome-ct-policy`): "at
  least two SCTs must be issued from distinct CT log operators as recognized by Chrome", where
  "log operator uniqueness is defined as having separate entries within the operators section of
  log_list.json".

**Searches tried.** Direct reads of Chrome's CT policy, the CoSi paper's abstract (arXiv API and
Crossref) and StarkEx's data availability page, chosen from the transparency-log and rollup
literature named in Part II's own guess; no open search was needed to find a match.

**Verdict: prior work.** A record valid only with t signatures from distinct holders who attest to
holding the data is a data availability committee [`starkex-dac`], witness cosigning
[`syta2016cosi`] and Chrome's distinct-operator rule [`chrome-ct-policy`]. Choosing the holders from
rival blocs is an application. The trade-off Part II states (t to hide, n - t to stall) is the
committee's usual one.

## Part II: distillation keyed to the teacher

**The statement, as Part II gives it.** "Bulk generation of training data from a model whose
elicited capability is above a teacher threshold set below the line: a licensed, logged use, counted
in the student's lineage, with the student evaluated as if it could reach the teacher or pass it ...
Keyed to the teacher, not to the student's compute."

**Closest works found, each opened.**

- **The student counted in the teacher's lineage, by contract.** Gemma's terms of use
  (`gemma-terms-2026`, last modified 1 April 2026) define "Model Derivatives" to include "any other
  machine learning model which is created by transfer of patterns of the weights, parameters,
  operations, or Output of Gemma, to that model in order to cause that model to perform similarly to
  Gemma, including distillation methods that use intermediate data representations or methods based
  on the generation of synthetic data Outputs by Gemma for training that model" (section 1.1(e)), so
  the teacher's use restrictions bind the student. Llama 3.1's licence (`llama31-license`): "If you
  use the Llama Materials or any outputs or results of the Llama Materials to create, train, fine
  tune, or otherwise improve an AI model, which is distributed or made available, you shall also
  include 'Llama' at the beginning of any such AI model name" (section 1.b.i).
- **The EU keys distillation to the student, as Part II says.** The Commission's guidelines on
  general-purpose AI models, in the version of 19 November 2025 (`ec2025gpaiguidelines`), list among
  compute that "need not be included in the estimation of the cumulative training compute": "compute
  used to train parent model(s) used in distillation (whether or not the parent model coincides with
  the concerned model)" (annex, paragraph 119). This confirms that the opposite key is not EU law.
- **Proposals keyed to the distiller.** An IAPS memo (`bearman2026distillation`, 18 March 2026)
  recommends "adding AI companies conducting unauthorized distillation attacks to the U.S. Bureau of
  Industry and Security (BIS) Entity List" and sanctions on proxy services. Keyed to who distils, not
  to the teacher's capability.

Found, not opened: a Foreign Affairs article ("China's AI Heist: How to Counter Beijing's
Unauthorized 'Distillation'") that, per the search summary, proposes licensing requirements for models
that incorporate capabilities extracted from American frontier systems; a reader should check it.

**Searches tried.**

1. Web, extended: `policy proposal regulate distillation of frontier models teacher model capability threshold student inherits obligations export control model outputs 2025 2026`.
2. Web: `European Commission guidelines general-purpose AI models July 2025 distillation downstream modifier "distillation" one third training compute`
   (law-firm summaries; the Commission's own document then opened and searched for "distil").
3. Direct reads: the Gemma terms, the Llama 3.1 licence, the Commission's FAQ
   [@ec-gpai-guidelines-faq-2025] (no mention of distillation) and guidelines, the IAPS memo.

**Verdict: extends prior work, narrowly.** Counting a distilled student in its teacher's lineage is in
model licences (Gemma's "Model Derivatives", Llama's naming rule), and provider logging and identity
checks are already practice and proposals. Not found: a regulatory threshold on the teacher's elicited
capability, set below the line, above which bulk output generation becomes a licensed and logged use
and the student is evaluated as able to reach the teacher. That is the increment, and it is a design
choice, not a result.

## Part II: the drift trigger for continual learning

**The statement, as Part II gives it.** "The deployed system is re-evaluated, with its memory and
scaffolding, when its cumulative effective compute reaches the next evaluation step or its score on
the regime's battery drifts by more than a stated amount."

**Closest works found, each opened.**

- **Re-evaluation at compute steps and after accumulated post-training.** Anthropic's first
  Responsible Scaling Policy: "Anthropic will conduct an evaluation of its models for next-ASL
  capabilities both (1) after every 4x jump in effective compute, including if this occurs
  mid-training, and (2) every 3 months to monitor fine-tuning/tooling/etc improvements"
  [@anthropic2023rsp] (the item "Timing"); its version 3.4 records the cadence as "4× Effective Compute
  or six months of accumulated post-training enhancements" [@anthropic2026rsp] (change log).
- **Re-evaluation on a measured capability change.** Google DeepMind's "Material Capability Change
  Assessments ... are typically conducted upon the completion of new post-training runs on various
  checkpoints, and they are primarily aimed at determining whether updated versions of a model have
  developed material capability increases relative to the last checkpoint subject to a critical
  capability assessment" [@gdm-fsf-v3-1-2026] (definitions).
- **Triggers on drift for systems that keep learning.** The FDA's guidance on predetermined change
  control plans (`fda2025pccp`, issued 4 December 2024, revised 18 August 2025) asks "What are the
  triggers for re-training (e.g., when new data reaches a certain size, when a drift is observed,
  periodically in time)?" and "What are the triggers for initiating performance evaluation of a
  re-trained AI model or modified AI-DSF" (Appendix A, questions 2.b.1 and 3.a.1). The AI Act covers
  systems "that continue to learn after being placed on the market or put into service", whose
  changes "pre-determined by the provider at the moment of the initial conformity assessment" are not
  a substantial modification [@eu-ai-act-2024] (Article 43(4), opened at its own page; the registry
  entry names only Articles 51 and 52 and Annex XIII and should add it).

**Searches tried.** Direct reads of the three frontier frameworks in the registry for "effective
compute", "months", "post-training" and "alert threshold"; of the FDA guidance for "trigger" and
"drift"; and of Article 43. No open search was needed: each framework already in the registry had
the trigger.

**Verdict: prior work.** Re-evaluation at each step of effective compute and after accumulated
post-training is in the labs' frameworks since 2023, re-evaluation on a measured capability change in
Google DeepMind's, and drift as a trigger for re-evaluation in the FDA's guidance. Applying them to
update compute on any hardware in a deployed lineage is an application; counting that compute was
already credited as prior work.

## Part II (L6, m9): mixing rival blocs into the inspection beacon

**The statement, as Part II gives it.** "Draws come from a public beacon no one knows in advance,
such as Bitcoin's block hashes, which an attacker must pay to bias [@bonneau2015bitcoinbeacon]; it
mixes contributions from rival blocs, since a miner can discard a block whose hash would select it."

**Closest works found, each opened.**

- **The same paper already does it.** Bonneau, Clark and Goldfeder, section 6.2, "Random inputs from
  trusted delegates": "For a beacon run by one or more semi-trusted delegates, such as election
  administrators the beacon output can be supplemented by requesting a random input from each of the
  delegates D_0, D_1, .... Each delegate must commit to their random nonce when the beacon's
  parameters are published", with "Beacon(t) = Ext_k(B_t || x_0 || x_1 || ...)", so that "If at
  least one delegate keeps their nonce private until well after block B_t has been committed to the
  block chain, it will then be too late for miners to attempt to manipulate the beacon result. In an
  election scenario, delegates might include the election authorities and representatives from each
  candidate." Its cost: "this requires that all delegates faithfully reveal their commitment", and
  "failure to do so will consist of a denial of service attack on the beacon" [@bonneau2015bitcoinbeacon]
  (opened through a Wayback capture of ePrint 2015/1015).
- **Beacons from several countries, combined.** NIST's draft reference for randomness beacons
  (`nist2019beacon`, May 2019) aims "to promote that several beacons co-exist as separate
  administrative identities, including across different countries", combined so that "The user can
  get a good random value even if a single beacon is honest and all other beacons are malicious"
  (executive summary); the format adds a commitment to the next pulse's local value for this purpose.

Found, not opened: arms-control work on random selection of items for inspection (a RAND memorandum
of 1962, RM-2972; a Los Alamos paper on random selection of measurement systems); per the search
summary, none uses jointly generated or committed randomness.

**Searches tried.**

1. Direct read of [@bonneau2015bitcoinbeacon] for "combin", "commit", "delegate" and "multi-party".
2. Direct read of NIST's draft for "combin", "interoperab" and "countr".
3. Web: `arms control verification random selection inspection jointly generated randomness both parties commit reveal coin toss treaty inspection selection`
   (no cryptographic joint selection found in arms control).

**Verdict: prior work, in the source Part II already cites.** Mixing committed contributions from
rival parties into a Bitcoin beacon, with "representatives from each candidate" as delegates, is
section 6.2 of [@bonneau2015bitcoinbeacon]; combining beacons across countries so that one honest
beacon suffices is NIST's [`nist2019beacon`]. Part II should also carry the cost the paper names: a
bloc that withholds its reveal stalls the draw, a denial of service the regime must answer, for
instance by treating a withheld reveal as a missed inspection.

## Summary

| Idea | Verdict | Closest work |
|---|---|---|
| C3, merging at the larger rate | Prior work: Fréchet's sharp lower bound on a union, now opened and citable | [`frechet1935bounds`] |
| C12, Bostrom's chapter on paths | C12 stands as an application and a judgement; chapter 2 orders routes by feasibility and declines an order of arrival; chapter 14's judgement of enablers by effect on risk should be credited | [`bostrom2014fiveways`]; [`grace2014srg3`]; [`grace2014srg4`]; [`grace2015srg27`] |
| C11, the two 2026 works | Neither decomposes closure by input; extends prior work, narrowly, stands | [@burtsev2026criticality]; [`burtsev2026ecosystems`]; [`benson2026constantcompute`]; [`jones2026aird`] |
| C9, offline header checks | Prior work for the check on a microcontroller and for a rate floor measured on the real record; E25 not a replication, its rate-floor result repeats a known kind of measurement | [`vls2026signer`]; [`vls2021blockgap`]; [`letz2019blockquick`]; [@bentov2019tesseract] |
| Two-stage loop-gain rule | Prior work | [`bcbs1996backtesting`]; [`nureg2001cr6698`]; [@gdm-fsf-v3-1-2026] |
| Renewal evidence, periods per holding | Prior work, assembled; the period read off the line is an application | [@kulp2024hem]; [@iaea-glossary-2022]; [@petrie2025flexheg2] |
| Log replicas with t signatures | Prior work | [`starkex-dac`]; [`syta2016cosi`]; [`chrome-ct-policy`] |
| Distillation keyed to the teacher | Extends prior work, narrowly: a capability threshold on the teacher was not found | [`gemma-terms-2026`]; [`llama31-license`]; [`ec2025gpaiguidelines`] |
| Drift trigger for continual learning | Prior work | [@anthropic2023rsp]; [@gdm-fsf-v3-1-2026]; [`fda2025pccp`] |
| Mixing rival blocs into the beacon | Prior work, section 6.2 of the paper already cited | [@bonneau2015bitcoinbeacon]; [`nist2019beacon`] |

## Sources to add

| Key | Type | Identifier |
|---|---|---|
| frechet1935bounds | peer-reviewed | DOI 10.4064/fm-25-1-379-387 |
| bostrom2014fiveways | essay | theconversation.com, 32124 |
| grace2014srg3 | essay | lesswrong.com, hopzyM5ckzMNHwcQR |
| grace2014srg4 | essay | lesswrong.com, SEtkbLgusgtQ9dAzX |
| grace2015srg27 | essay | lesswrong.com, sfGBkyDyu96eePZZ6 |
| burtsev2026ecosystems | preprint | OpenReview U9YPZSYcCx |
| burtsev2026fast | preprint | OpenReview JcCVI2UQGA |
| benson2026constantcompute | essay | lesswrong.com, 9Dn5wFGhwN3taHiTM |
| jones2026aird | report | IPR WP-26-09 |
| vls2026signer | code | gitlab.com/lightning-signer/validating-lightning-signer |
| vls2021blockgap | code | gitlab.com/lightning-signer/blockgap |
| letz2019blockquick | preprint | IACR ePrint 2019/579 |
| bcbs1996backtesting | report | bis.org/publ/bcbs22.pdf |
| nureg2001cr6698 | report | NRC ML050250061 |
| starkex-dac | vendor | docs.starkware.co |
| syta2016cosi | peer-reviewed | DOI 10.1109/SP.2016.38; arXiv 1503.08768 |
| chrome-ct-policy | vendor | googlechrome.github.io |
| gemma-terms-2026 | vendor | ai.google.dev/gemma/terms |
| llama31-license | vendor | github.com/meta-llama |
| ec2025gpaiguidelines | official-docs | C(2025) 7719 final |
| bearman2026distillation | report | iaps.ai |
| fda2025pccp | official-docs | fda.gov/media/166704 |
| nist2019beacon | report | DOI 10.6028/NIST.IR.8213-draft |

```toml
[source.frechet1935bounds]
type = "peer-reviewed"
title = "Généralisations du théorème des probabilités totales"
authors = "Maurice Fréchet"
year = 1935
doi = "10.4064/fm-25-1-379-387"
url = "http://web.archive.org/web/20230408171726/http://matwbn.icm.edu.pl/ksiazki/fm/fm25/fm25132.pdf"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# Fundamenta Mathematicae 25, 379-387. The printed title is plural; Crossref and EuDML give it in the
# singular. Opened as the Wayback capture of the publisher's scan (SHA-1 matches the archive's index);
# the publisher's server answers automated requests with a bot check.

[source.bostrom2014fiveways]
type = "essay"
title = "Five ways the superintelligence revolution might happen"
authors = "Nick Bostrom"
year = 2014
url = "https://theconversation.com/five-ways-the-superintelligence-revolution-might-happen-32124"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"

[source.grace2014srg3]
type = "essay"
title = "Superintelligence Reading Group 3: AI and Uploads"
authors = "Katja Grace"
year = 2014
url = "https://www.lesswrong.com/posts/hopzyM5ckzMNHwcQR/superintelligence-reading-group-3-ai-and-uploads"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# Opened through the GreaterWrong mirror of the same post. Summarises Bostrom 2014, chapter 2, pages 22 to 36.

[source.grace2014srg4]
type = "essay"
title = "SRG 4: Biological Cognition, BCIs, Organizations"
authors = "Katja Grace"
year = 2014
url = "https://www.lesswrong.com/posts/SEtkbLgusgtQ9dAzX/srg-4-biological-cognition-bcis-organizations"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# Opened through the GreaterWrong mirror. Summarises Bostrom 2014, chapter 2, pages 36 to 51.

[source.grace2015srg27]
type = "essay"
title = "Superintelligence 27: Pathways and enablers"
authors = "Katja Grace"
year = 2015
url = "https://www.lesswrong.com/posts/sfGBkyDyu96eePZZ6/superintelligence-27-pathways-and-enablers"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# Opened through the GreaterWrong mirror. Summarises Bostrom 2014, chapter 14, "Pathways and enablers".

[source.burtsev2026ecosystems]
type = "preprint"
title = "Recursive Criticality in AI Research-Agent Ecosystems"
authors = "Mikhail Burtsev"
year = 2026
url = "https://openreview.net/forum?id=U9YPZSYcCx"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# NeurIPS 2026 workshop poster (Agents in the Wild). Abstract only, read at
# https://neurips.cc/virtual/2026/168224; OpenReview served a challenge page, so the full text was not read.

[source.burtsev2026fast]
type = "preprint"
title = "Critical Dynamics of AI Self-Improvement"
authors = "Mikhail Burtsev"
year = 2026
url = "https://openreview.net/forum?id=JcCVI2UQGA"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# NeurIPS 2026 workshop poster (Foundations of Agentic Systems Theory). Abstract only, read at
# https://neurips.cc/virtual/2026/176307.

[source.benson2026constantcompute]
type = "essay"
title = "Modeling a Constant-Compute Automated AI R&D Process"
authors = "Satya Benson"
year = 2026
url = "https://www.lesswrong.com/posts/9Dn5wFGhwN3taHiTM/modeling-a-constant-compute-automated-ai-r-and-d-process"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"

[source.jones2026aird]
type = "report"
title = "Artificial Intelligence in Research and Development"
authors = "Benjamin Jones"
year = 2026
url = "https://www.ipr.northwestern.edu/documents/working-papers/2026/wp-26-09.pdf"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# IPR working paper WP-26-09, draft of 13 March 2026, marked "Please do not quote or distribute
# without permission": describe, do not quote.

[source.vls2026signer]
type = "code"
title = "Validating Lightning Signer: vls-core chain tracker, STM32 port and security design notes"
authors = "Validating Lightning Signer contributors"
year = 2026
url = "https://gitlab.com/lightning-signer/validating-lightning-signer"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# Read: README, vls-signer-stm32/README.md, docs/security/heartbeat.md, docs/security/oracle.md, and
# vls-core 0.14.0 src/lightning_signer/chain/tracker.rs on docs.rs.

[source.vls2021blockgap]
type = "code"
title = "blockgap: finds periods with scarce Bitcoin block production"
authors = "Validating Lightning Signer project"
year = 2021
url = "https://gitlab.com/lightning-signer/blockgap"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"

[source.letz2019blockquick]
type = "preprint"
title = "BlockQuick: Super-Light Client Protocol for Blockchain Validation on Constrained Devices"
authors = "Dominic Letz"
year = 2019
url = "https://eprint.iacr.org/2019/579"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# Version 0.2, 27 May 2019. Opened as a Wayback capture of the ePrint PDF; ePrint returned a bot challenge.

[source.bcbs1996backtesting]
type = "report"
title = "Supervisory framework for the use of \"backtesting\" in conjunction with the internal models approach to market risk capital requirements"
authors = "Basle Committee on Banking Supervision"
year = 1996
url = "https://www.bis.org/publ/bcbs22.pdf"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# Opened as a Wayback capture; bis.org returned a bot page to automated requests.

[source.nureg2001cr6698]
type = "report"
title = "Guide for Validation of Nuclear Criticality Safety Calculational Methodology (NUREG/CR-6698)"
authors = "J. C. Dean, R. W. Tayloe Jr. (Science Applications International Corporation, for the US NRC)"
year = 2001
url = "https://www.nrc.gov/docs/ML0502/ML050250061.pdf"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# Opened as a Wayback capture; nrc.gov returned HTTP 403 to automated requests.

[source.starkex-dac]
type = "vendor"
title = "StarkEx documentation: Data availability modes (Data Availability Committee)"
authors = "StarkWare"
undated = true
url = "https://docs.starkware.co/starkex/con_data_availability.html"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"

[source.syta2016cosi]
type = "peer-reviewed"
title = "Keeping Authorities \"Honest or Bust\" with Decentralized Witness Cosigning"
authors = "Ewa Syta, Iulia Tamas, Dylan Visher, David Isaac Wolinsky, Philipp Jovanovic, Linus Gasser, Nicolas Gailly, Ismail Khoffi, Bryan Ford"
year = 2016
doi = "10.1109/SP.2016.38"
arxiv = "1503.08768"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# Abstract only (arXiv API); the full text was not read.

[source.chrome-ct-policy]
type = "vendor"
title = "Chrome Certificate Transparency Policy"
authors = "Google Chrome"
undated = true
url = "https://googlechrome.github.io/CertificateTransparency/ct_policy.html"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"

[source.gemma-terms-2026]
type = "vendor"
title = "Gemma Terms of Use"
authors = "Google"
year = 2026
url = "https://ai.google.dev/gemma/terms"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# Last modified 1 April 2026; section 1.1(e) defines Model Derivatives.

[source.llama31-license]
type = "vendor"
title = "Llama 3.1 Community License Agreement"
authors = "Meta"
year = 2024
url = "https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"

[source.ec2025gpaiguidelines]
type = "official-docs"
title = "Commission Guidelines on the scope of the obligations for providers of general-purpose AI models established by Regulation (EU) 2024/1689 (AI Act), C(2025) 7719 final"
authors = "European Commission"
year = 2025
url = "https://ec.europa.eu/newsroom/dae/redirection/document/118340"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# Version of 19 November 2025; the July 2025 version is C(2025) 5045 final. Annex, paragraph 119.

[source.bearman2026distillation]
type = "report"
title = "AI Distillation Attacks: The Case for Targeted Government Intervention"
authors = "Theo Bearman (Institute for AI Policy and Strategy)"
year = 2026
url = "https://www.iaps.ai/research/ai-distillation-attacks-the-case-for-targeted-government-intervention"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"

[source.fda2025pccp]
type = "official-docs"
title = "Marketing Submission Recommendations for a Predetermined Change Control Plan for Artificial Intelligence-Enabled Device Software Functions"
authors = "US Food and Drug Administration"
year = 2025
url = "https://www.fda.gov/media/166704/download"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
# Issued 18 August 2025; originally issued 4 December 2024.

[source.nist2019beacon]
type = "report"
title = "A Reference for Randomness Beacons: Format and Protocol Version 2 (Draft NISTIR 8213)"
authors = "John Kelsey, Luís T. A. N. Brandão, René Peralta, Harold Booth"
year = 2019
doi = "10.6028/NIST.IR.8213-draft"
opened = "2026-11-28"
found_in = "research/verification/l1-searches-2.md"
```

One registry entry should change rather than be added: [@eu-ai-act-2024] names only Articles 51 and
52 and Annex XIII, and this file relies on Article 43(4), read at
https://artificialintelligenceact.eu/article/43/.
