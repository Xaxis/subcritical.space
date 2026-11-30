# Level 5: Paperwright's integrity, reviewer and editor desks

This is the level 5 check of [the claims file](../04-claims.md#summary): the paper run through
Paperwright's three review desks, every note they filed given a decision, and the paper and the
research files brought into line. It records what was run, what the desks found, what was done with
each note and what is left. Level 5 is resolved by us, as the rule says; it is not passed. The
revised paper has not been through the desks a second time, and the second fresh reviewer that
[level 6](../verification/l6-fresh-review.md#verdict) still owes has not read it.

## Verdict

**Resolved, not re-reviewed.** The reviewer recommended major revision. Its concerns were that the
paper does not answer its own question, that the time axis moves the threshold into C\* without
saying so, that useful AI is asserted rather than analysed, that the paper cannot be checked from
itself, that several verdicts follow from conventions, that the record's independence is
overstated, and that the threat model has gaps. The integrity desk found one cited claim
contradicted by its sources, four quotations or figures its sources do not hold as given, and a
common fault of degree: a hedged finding stated as settled, or a design choice credited to the work
it builds on. The editor's notes are line edits.

Every one of the 330 notes has a decision. 175 were accepted as the desk wrote them, 145 were fixed
in our own words, 7 were dismissed with the reason, 2 are the owner's to decide and 1 is open: the
grey literature, which no desk could check. No claim changes standing at this level. The desks asked
for narrower statements, conditions stated, sources credited for what they say and nothing more,
and the method set out; none of that moves a claim between application, downgraded and cut, since
L1, L4 and L6 had already put every claim below a candidate. Several statements are narrower now,
and the record's entry for each claim says which.

Nothing here is a test against an adversary. Each desk was worked by an AI helper, a Claude model
of the family that wrote the work, from the brief and materials Paperwright gives that desk; its
notes were filed through Paperwright, whose code sets aside a suggestion that cites a source outside
its library or types a statistic. So this level is a review by the same family of models, with
Paperwright's checks around it, not an independent one.

## What was run

- **The paper.** The three parts of `paper/` at commit f54863b, flattened by `make paper` into one
  Markdown file and imported into Paperwright with their sources, eighteen sections in all (the key
  is under [Every note](#every-note)). The sources went in by identifier: a work with a DOI, an arXiv
  ID or an ISBN was added at its authority and verified there; a work with none of them could not be
  added (see [Coverage](#coverage)).
- **The checks.** Paperwright's own checks, made without a model: citations against the library and
  its retractions, cross-references, quotations, tables placed and referred to, the statements and
  the maths. A run on Paperwright's copy on 30 November 2026 found no retracted source. Its other
  findings were of five kinds: citations of keys outside the library (the grey literature), no
  authors and no abstract, direct quotations without a page, tables referred to in words rather
  than by label, and no funding or competing-interests statement.
- **The integrity desk** checked every cited claim against its source's abstract and, where
  Paperwright held the open-access full text, the passages that speak to the claim, and every result
  against its analysis. It filed 87 notes (1 important, 63 suggesting a fix, 23 for information) and
  a report.
- **The reviewer desk** read the whole paper as a peer reviewer and filed 37 notes and a report
  recommending major revision.
- **The editor desk** suggested line edits and copyedits, section by section: 206 notes.
- **The resolution.** Helpers took the notes by part of the paper (framing; the five mechanisms; the
  functions and pathways; the protocol; the record, the experiments and the conclusion), each note
  decided in `paper/`, and wrote three appendices the reviewer asked for: methods, proofs, and labels
  and symbols. A further pass brought the research files, which the paper summarises, into line with
  the narrowed statements; the paper's closure symbol, e in the research files, became chi there too.
  Requests between parts went through a log, so no two helpers edited one file.

The decisions:

- **accepted**: the desk's wording applied as it stood, or merged with another note's;
- **fixed**: the text changed in our own words to meet the note;
- **dismissed**: the note checked and the text kept, with the reason (each one names the full text
  or file that decides it);
- **owner**: the decision is the owner's;
- **open**: not resolved in the repository.

## Counts

| Desk | Notes | Accepted | Fixed | Dismissed | Owner | Open |
|---|---|---|---|---|---|---|
| Reviewer | 37 | 2 | 33 | 0 | 2 | 0 |
| Integrity | 87 | 30 | 50 | 6 | 0 | 1 |
| Editor | 206 | 143 | 62 | 1 | 0 | 0 |
| All | 330 | 175 | 145 | 7 | 2 | 1 |

The reviewer's notes were nearly all fixed in our own words because most asked for a statement to
be narrowed or a condition named, not for a given wording. Of the seven dismissals, six were the
integrity desk's: in each, the claim rests on a passage of the source's full text that Paperwright
did not hold or did not show, and the note says where. The editor's one dismissal was a note its
own desk withdrew. Nine notes, eight of them the editor's, were import artefacts: the flattener
had split a list item where the source keeps it whole. They were fixed in the flattener, which now
writes each paragraph and list item on one line.

## The reviewer's major concerns

**Major revision.** The report's seven major concerns, each with its resolution.

1. **The paper does not answer its question; reframe it around the negative results, and consider
   splitting it.** The introduction now opens with what cannot yet be measured and says plainly that
   the paper's results are mostly negative. Whether to split it into three papers is the owner's.
2. **The time axis moves the threshold into C\*.** The introduction now says no operational trigger
   exists yet, because no procedure yields C\* with a bounded error, and what the axis buys is stated
   as conditional on an agreed C\*. D1's free parameters (alpha, O_k, t_k and psi_k) are named as left
   to agreement, with C\*'s sensitivity to them unmeasured. The per-OOM figure is marked as at fixed
   physical compute, with a second figure, [0.9 years](../numbers.md#frame-years-per-oom-growing),
   for a party whose compute grows at the frontier's rate. The reviewer found that the per-attempt
   guarantee does not compose over attempts; Proposition 1.11 now says so, with progress kept a party
   on the line wins within [8 attempts](../numbers.md#formal-attempts-progress-kept), and bounded
   attempts are the fifth footing in the limitations.
3. **Useful AI is asserted, not analysed; the costs are not estimated; lapse by default is not
   analysed.** The freedom of useful AI is narrowed to the interim rule, which gives no prevention
   guarantee, and its costs are estimated only where the ledger has a number, the rest named as
   unestimated. Lapse by default now states what is not modelled (incentives, acceptance, disputes,
   false lapses) and gives E25's false-stop rate on the real header chain,
   [6.3%](../numbers.md#e25-oos-2021).
4. **The paper cannot be checked from the paper.** The methods appendix gives each experiment's
   question, data, sample, method and status, and the key inputs with value and status; the proofs
   appendix holds the longer proofs, with textbook results marked and credited, replacing links to
   the website. Four figures the reviewer found inconsistent are reconciled: the pool's multiples (all
   count one untraced chip as one H100e; [1,200](../numbers.md#e8-pool-shrink-1e26-pause) is over the
   bound floor of [800 H100e](../numbers.md#e8-floor-1e26-pause-bound), and
   [340](../numbers.md#e8-pool-over-floor-1e26-pause-p50) over E8's median floor estimate of
   [2,900 H100e](../numbers.md#e8-floor-1e26-pause-p50)), the coalition-share formula, thirteen
   against fourteen formal checks, and the declared path's T_d.
5. **Verdicts follow from conventions.** "Every party fails the line" is now conditional on the two
   conventions that produce it: the whole untraced pool charged to every party, and cloud and
   distillation given no detection. The pathway order is a partial order:
   [9](../numbers.md#path-pareto-ours) of [28](../numbers.md#path-pairs) pairs are fixed by our grades,
   and the rest is a judgement with its rule stated. Whether self-improvement is necessary is a
   judgement on indirect evidence. E6's [72 cells](../numbers.md#e6-o2-cells) are an illustrative
   grid, and its finding is structural to the rebuilt models, not evidence about real parties. E5's
   covert discovery rate has two biases that cannot be signed against each other, so no verdict
   resting on it holds in either direction; the verdicts on unregistered chips rest on response
   alone.
6. **The record's independence.** The paper now says every level was run by Claude models of the
   family that wrote the work, what each was told and kept from, and that separate instances share
   training, so the record is only that independent. The finding against Emery-Xu et al.'s
   Proposition 2 is now set out in the paper with its evidence: at their Figure 2 parameters (mu
   [1.44](../numbers.md#rec-ex-mu), enmity [0.9](../numbers.md#rec-ex-eta)) a profitable deviation
   exists at every finite decisiveness tested, with gains up to
   [0.017](../numbers.md#e6-ex-prop2-br-gain-max), so the proposition fails as stated there and holds
   in the limit. Contacting the authors is the owner's.
7. **The threat model.** A cyber-decisive system below D1, outside the protocol yet best placed to
   attack its verification layer, is stated as a gap. The log's guarantee is conditional on an honest
   hash majority, a premise the paper says is undefended against a state that commands or coerces
   miners; whether anchoring beats a log cosigned by rival operators is unanalysed. L3's boundary is
   drawn by who makes the change, and L3 is said to rest on self-report among rivals, binding only
   declared loops.

Its minor points: the density of labels (the labels appendix), formatting artefacts (fixed in the
build), the conclusion's note on process (removed), the title and abstract (the owner's), Barrett
and Dannenberg's result carried to a disputed C\* (marked as our conjecture), and beta (a design
choice, with its effect on T_d and the line). Its request for three missing literatures,
international verification and licensing bodies, the economic cost of compute controls, and
state-level attacks on proof-of-work, is not met: no search for them has been run, and they are
left open below.

## The integrity desk's findings

Its report: the paper's use of its library is sound in direction and often loose in degree; one
cited claim is contradicted by its source. The findings it ranked first, with what was done:

| Finding | Resolution |
|---|---|
| "Weak transfer" cited to SPIRAL and Huan et al., which report broad transfer (the one important note) | Fixed: "mixed transfer, weak for most math-tuned models but broader under" reinforcement learning and self-play |
| Quotations no held passage contains: Nevo et al.'s "is currently not possible" (twice), Ansari's "No prototype" | Fixed: both paraphrased, Nevo et al.'s as "not yet achievable" |
| Heim and Koessler's "only a very crude proxy for risk", genuine in the public text but used about gaming | Fixed: tied to proxy quality, as the source uses it |
| Figures a source does not give: the 80% horizon beside Kwa et al.; utilisation's spread; Davidson et al.'s jump J; Ho et al.'s compute share | Fixed: Kwa et al. cited for the metric only and the horizon to METR's data; the spread named as our ratio of two sources; J given as Davidson et al.'s thresholds; Ho et al.'s share confirmed in the full text (its section 4.1) and scoped to pre-training gains on two benchmarks |
| RepliBench cited three times for models failing identity checks, which it says they "struggle to pass"; Egan and Heim and Heim et al. cited for that finding though they only propose such checks | Fixed: "struggle to pass", dated to the models evaluated; the other works credited as proposals |
| Prior work credited beyond its abstracts: the height-clocked licence, lapse by default and k-of-n renewal, and "if and only if" on the spectral radius | Fixed: Mouallem et al. for a height clock in trusted hardware; each flexHEG part to its own report; "if and only if" dropped and the spectral radius credited to Burtsev |
| The conclusion states E18's jumps and E5's covert times without their qualifications | Fixed: E18 a substitute backtest; E5's times central estimates under a transfer that does not hold for a fast run |

It also found ten sources with no abstract held and every library source without reading notes, so
that many claims could be checked only against an abstract silent on them; each section has one
note listing those. Where it could check, it found overstatement more often than error: "may"
dropped, a possibility stated as a rule. The six of its notes we dismissed each rest on a full
text the project had opened, at the place the dismissal names; keeping those passages on the
sources' pages in Paperwright would let its desk see them next time.

## Coverage

The level checked less than the paper cites.

- **The library.** Of the 289 sources the paper cited at import, 160 were in Paperwright's library:
  those with a DOI, an arXiv ID or an ISBN. The other 129, reports, web pages, laws, datasets and
  repositories with only a URL, could not be added, since Paperwright adds sources only by
  identifier.
- **The grey literature was not checked.** By the integrity desk's count, about 65 sentences rest
  only on such keys and were not checked, and about 68 more cite both kinds and were checked only in
  their library part.
- **Mostly abstracts.** About 178 cited claims rest on library sources. A full-text passage bore on
  about 20 of them; the rest were checked against an abstract alone, and in sections 7 to 18 every
  one was. A claim an abstract is silent on was neither confirmed nor contradicted.
- **No reporting checklist** was given with the materials, so none was checked.

So level 5 says nothing about the 129 grey sources, and little about claims whose source's abstract
is silent. The research files' own source checks, where each source was opened by whoever cited it,
are what stands behind those claims, and Paperwright did not repeat them.

## Left for the owner

- **Title and authors.** The paper in Paperwright has no authors set, and the reviewer asked for a
  title and abstract that say what the paper finds.
- **Statements.** Funding and competing interests; Paperwright's checks find neither.
- **An archived release with a DOI.** The data, code and AI-use statements are set in Paperwright;
  they point at the public repository, which a journal will want archived at a fixed version.
- **Emery-Xu et al.** Whether to tell the authors that their Proposition 2 fails as stated at their
  Figure 2 parameters, before the paper says so in public.
- **Whether to split the paper** into three, as the reviewer suggests.

Open in the repository, not the owner's alone:

- the three literatures the reviewer asked for (international verification and licensing bodies, the
  cost of compute controls, state attacks on proof-of-work);
- the grey literature, checkable only by hand;
- three direct quotations without a page (Anthropic's announcement, Heim and Koessler, Gan), and
  tables referred to in words rather than by label;
- a second pass of the three desks on the revised paper, and level 6's second fresh reviewer.

## Every note

Sections are numbered as Paperwright numbers them:

| No. | Section | File | Reviewer | Integrity | Editor |
|---|---|---|---|---|---|
| 1 | Introduction | `paper/01-introduction.md` | 4 | 1 | 11 |
| 2 | What superintelligence is: six definitions | `paper/10-definitions.md` | 3 | 8 | 16 |
| 3 | The physical and energetic perspective | `paper/11-physical.md` | 1 | 9 | 12 |
| 4 | The computational and algorithmic perspective | `paper/12-computational.md` | 1 | 11 | 13 |
| 5 | The dynamical perspective | `paper/13-dynamical.md` | 0 | 9 | 12 |
| 6 | The cognitive and functional perspective | `paper/14-cognitive.md` | 0 | 8 | 10 |
| 7 | The organisational and economic perspective | `paper/15-organisational.md` | 1 | 5 | 13 |
| 8 | Which pathways lead there, ranked | `paper/16-pathways.md` | 3 | 4 | 10 |
| 9 | The protocol: what it must do, and the line | `paper/20-protocol-line.md` | 3 | 2 | 10 |
| 10 | One limit per mechanism | `paper/21-protocol-limits.md` | 2 | 5 | 12 |
| 11 | Verification, and whom it trusts | `paper/22-protocol-verification.md` | 2 | 6 | 12 |
| 12 | Defection, coalitions and secret programmes | `paper/23-protocol-defection.md` | 0 | 1 | 12 |
| 13 | What stays allowed, and where the protocol fails | `paper/24-protocol-limits-of.md` | 2 | 5 | 10 |
| 14 | Formal results | `paper/30-formal.md` | 3 | 2 | 12 |
| 15 | Experiments | `paper/31-experiments.md` | 4 | 4 | 13 |
| 16 | The verification record | `paper/32-verification.md` | 4 | 3 | 14 |
| 17 | Limitations | `paper/33-limitations.md` | 1 | 1 | 8 |
| 18 | Conclusion | `paper/40-conclusion.md` | 1 | 2 | 6 |
| paper | The whole paper | | 2 | 1 | 0 |

Each note by its Paperwright id, with the decision and what was done, one line each. The full
resolutions are in Paperwright, under each note.

| Note | Desk | Section | Decision | What was done |
|---|---|---|---|---|
| `n_0ne0ycNmgvD9a9kv` | reviewer | paper | owner | Data, code and AI-use statements set in Paperwright; an archived release with a DOI is the owner's. |
| `n_gklMrWQ2fTNp5Gmw` | reviewer | paper | owner | The labels and symbols appendix added; whether to split the paper into three is the owner's call. |
| `n_5iiVWO1apI7xQyMx` | integrity | paper | open | Grey literature: keys with no DOI, arXiv ID or ISBN cannot be held or checked; recorded under Coverage as this level's limit. |
| `n_IPTVx-pptl5OUCii` | reviewer | 1 | fixed | 'Every party fails the line' made conditional on the two conventions, here and in D4, section 9, the limitations and the conclusion. |
| `n_Wjy9OagPUG-DWhZv` | reviewer | 1 | fixed | Introduction reframed around the negative results, opening with 'What cannot yet be measured'; title and any split left to the owner. |
| `n_nGH0a0F70_eqin7r` | reviewer | 1 | fixed | The introduction says no operational trigger exists yet; D1's free parameters named; the per-OOM figure marked as at fixed compute. |
| `n_xzfS09iYGeJinnmu` | reviewer | 1 | fixed | Key inputs with value and status now in the methods appendix; section 9 says which conclusions scale with the illustrative T_r. |
| `n_NeCzg_cXRBihQ6hk` | integrity | 1 | dismissed | Dismissed: Barnett and Scher's and Gan's full texts state the race of breakout against detection plus response. |
| `n_vXrE_7Z_kpqYrx5L` | editor | 1 | accepted | Applied: 'and it has been stated for AI in words and as a formula'. |
| `n_iJ8zHY7TxjKaheC1` | editor | 1 | accepted | OOM now defined at first use: 'A change of one order of magnitude (OOM) in C\*'. |
| `n_ju2FoJGeFdaPOhaq` | editor | 1 | accepted | The later 'and OOM means an order of magnitude' removed. |
| `n_JUmHDpQM63jtUKfI` | editor | 1 | accepted | Applied: 'but leave undefined what is to be prohibited'. |
| `n_E9xeNFz_jNTqds7E` | editor | 1 | accepted | Applied: 'six were downgraded to a design, a definition, a framing or a judgement'. |
| `n_oNEPnhLxGe9i2yQb` | editor | 1 | accepted | Split: '...breakout time and the line. It then explains the mechanisms...'. |
| `n_AfWCfTIcT5OWlkAa` | editor | 1 | fixed | Dangling sentence removed; covert detection times now in the new opening list. |
| `n_26gNW3Fg1qvBalUD` | editor | 1 | accepted | Applied: 'five levels have run, the third only in part'. |
| `n_OrvjTs-aLdCCY191` | editor | 1 | accepted | Applied: T_b and T_r in parentheses, with T_d and T_resp named at first use. |
| `n_m76NJqX6jdzEldmp` | editor | 1 | accepted | Applied: 'The idea is old. It appears as timely detection...'. |
| `n_J9iO0_nh1-fEyUOc` | editor | 1 | accepted | Applied: the margin m, then D4's name for such holdings, each in its own sentence. |
| `n_SrsvnBhUFXpqnqBy` | reviewer | 2 | accepted | The step from Barrett and Dannenberg to a disputed C\* marked as our conjecture, also in D3, section 9 and the limitations. |
| `n_zUjNHOZoo17Z_I85` | reviewer | 2 | fixed | New paragraph in D4: beta a design choice, its effect on T_d and the line, an aggregate over attempts, and Proposition 1.11. |
| `n_N47bJwwPLk9R_Lb6` | reviewer | 2 | fixed | D1's test says alpha, O_k, t_k and psi_k are left to agreement and C\*'s sensitivity to them is unmeasured. |
| `n_-06gWqT5FQiSwiUe` | integrity | 2 | fixed | RepliBench dated and narrowed: the models evaluated 'struggled to pass' identity checks; 'The gates hold for now' removed. |
| `n_Dr_7fNzTWw7Rtl8M` | integrity | 2 | dismissed | Dismissed: Pistillo and Villalobos's full text charges a distilled model at its teacher's compute. |
| `n_tqZlU0xL_5iBa-0s` | integrity | 2 | dismissed | Dismissed: Barnett and Scher's glossary defines breakout time. |
| `n_CbVL7pBcKfbIHQvx` | integrity | 2 | accepted | Hardened organisms 'resist elicitation substantially better', with Hofstatter et al.'s counter-case beside them. |
| `n_iPjwwMxXzjtmUpqL` | integrity | 2 | accepted | Applied: 'Elicitation sometimes also lifts benign models'. |
| `n_A8wRs_0z4sDEmgj4` | integrity | 2 | dismissed | Dismissed: each claim rests on a full text the project opened, with its location recorded. |
| `n_ImJqO9lyuciyn5Ie` | integrity | 2 | fixed | Heim and Koessler's 'very crude proxy' now tied to proxy quality, not gaming. |
| `n_F_fEGKeof7WqJn_S` | integrity | 2 | fixed | Attribution split: organisations to Genewein et al. and Ngo, matched cost to Anthropic's policy, wall-clock time to OpenAI's framework. |
| `n_nW3c7Xm0NNbblotC` | editor | 2 | fixed | Now 'one of them only because their coverage ends (censored)'. |
| `n_2CiTpSdP35t7HS-Z` | editor | 2 | accepted | Applied: 'T_b inherits all of C\*'s uncertainty'. |
| `n_iyg9eJqZHtmeCYdT` | editor | 2 | fixed | D4's evidence sentence split, the choice in parentheses and 'on our arithmetic' beside the figure. |
| `n_Wu3RdxN71PdO0nCo` | editor | 2 | accepted | Applied: 'None is new at its core (where we write "not found", that is a claim about our search), and'. |
| `n_jjNgy4-TPrfFDImu` | editor | 2 | fixed | Third requirement its own sentence: 'And it must be verifiable among rivals'. |
| `n_J12ybsq1gpn_kQb1` | editor | 2 | accepted | Applied: 'with the human-held inputs fixed. It does not measure the ratio of successive gains,'. |
| `n_UDXsFCRKIKzSOSbA` | editor | 2 | fixed | Reworded with a subject: 'Our search did not find time and money matched together ...'. |
| `n_i-_u2DenJPrzgy7u` | editor | 2 | accepted | Applied: the parallel 'holds only where..., only for..., and only for...'. |
| `n_hYgxM-ZsbP32obyl` | editor | 2 | fixed | Barrett and Dannenberg's group counts reworded around the ledger links. |
| `n_IyMJMuFBd-d7TJr3` | editor | 2 | accepted | Applied: 'Verdicts flip with these parameters: on RE-Bench, the lead passes...'. |
| `n__i3QxJEpXmKxfMRt` | editor | 2 | fixed | Reworded around the ledger links: catastrophe certain when the threshold's location was uncertain. |
| `n_36xKIV9ujUUB8lak` | editor | 2 | accepted | Applied: 'A trigger must meet three tests. It must be measurable early, which...'. |
| `n_K4hDD8do-o8hXfh2` | editor | 2 | accepted | Applied: the speedrun spread in parentheses, then 'At that noise the rule fires almost as often...'. |
| `n_JHEv-BwpV6RUS3iC` | editor | 2 | fixed | Second requirement its own sentence, with the Heim and Koessler fix. |
| `n_tDpAhjO3k291Ueoq` | editor | 2 | accepted | Applied: 'D1 cannot give early warning: it holds only once a system beats an institution.' |
| `n__An3hlfcwXpckCNs` | editor | 2 | accepted | Applied: 'the verdict on unregistered chips survives'. |
| `n_vRhd5fwimegQd1mf` | reviewer | 3 | fixed | Pool multiples reconciled: one untraced chip counted as one H100e, each floor named, only the bound's multiple called a point. |
| `n_50h84EAsWBfNOurq` | integrity | 3 | accepted | Now 'so training at the scales it tested need not sit at one site'. |
| `n_Imvd-DqTxlejeP8f` | integrity | 3 | fixed | Halving time now for a fixed language-model loss, with its interval as ledger links. |
| `n_hzFMPaBb_VJFowbB` | integrity | 3 | fixed | Utilisation named as model FLOPs utilisation, between a distributed run's low end and large-batch inference. |
| `n_NRVEoSyvsubN20QT` | integrity | 3 | accepted | Now 'In simulation, Streaming DiLoCo keeps'. |
| `n_hILh9GT0KrViASb7` | integrity | 3 | fixed | Jing et al.'s reading applied: no night-time warming distinguishable from zero; the cluster's power a lower bound. |
| `n_3ELyFrnDWNvkyW3i` | integrity | 3 | fixed | Power per H100e names its two ends; FP8 is the lowest precision the sources show training at scale. |
| `n_0kI2-ixDwIpSN1eE` | integrity | 3 | fixed | CMOS headroom stated as Ho et al.'s median estimate against the H100's FP16 efficiency. |
| `n_UAF-WT164mygJ84V` | integrity | 3 | fixed | Each end of the years to the CMOS ceiling names its rate and source (You and Owen; Pilz et al.). |
| `n_sM6l_ZAO6d09GrTN` | integrity | 3 | fixed | Kimpson et al.'s two papers separated: facility power tells the kind of work, chip power the amount only weakly. |
| `n_BvRO_3Ax2-jx7qVa` | editor | 3 | fixed | Pool sentences rewritten in the reconciliation; 'a point, not a range' attaches to the bound's multiple alone. |
| `n_HcgRBTjd-TDy_vTH` | editor | 3 | fixed | Now '(from its abstract alone)', placed on the one paper it qualifies. |
| `n_v41iFt2mE3vEShaM` | editor | 3 | fixed | Now 'Supply-side data cannot show the pool smaller:'. |
| `n_Bu4q5Jdlwjlm5pyI` | editor | 3 | accepted | Colon and 'physical inputs'. |
| `n_PVR6l4eriSdAbFMk` | editor | 3 | accepted | Colon, and 'of' attaches kT ln 2 to Landauer's bound. |
| `n_6qYjTZ4RC0eqjMI7` | editor | 3 | accepted | 'though only slowly'. |
| `n_6txzTgCTrvFRP7Gf` | editor | 3 | accepted | 'at small batch to v'. |
| `n_CCpduUrIBPCR9GZY` | editor | 3 | accepted | 'On a transfer from past weapons programmes'. |
| `n_-t1aUAUhXu_TGhDJ` | editor | 3 | accepted | 'Experiment E8 is a calculation on ledger inputs, not a test.' |
| `n_zwMborNkoR98tlui` | editor | 3 | fixed | The run length named as the longest Rahman finds rational under a pause. |
| `n_fd_Cb68yr4jGEaOy` | editor | 3 | accepted | 'The quantity e is ...'. |
| `n_WErwk7cqlhG_Lktq` | editor | 3 | accepted | The assumption on T is its own sentence. |
| `n_mfd-lY_49QCCoT9R` | reviewer | 4 | fixed | E1's forecast-error clause unpacked: what was forecast, from what, the metric, why understated, the bound, where it overshoots. |
| `n__PNkWG9iK3muVMZV` | integrity | 4 | fixed | Davidson et al.'s post-training jumps given as thresholds, not a range. |
| `n_bobxj4R9u27QydgB` | integrity | 4 | accepted | 'A variant of the gap grows'; the step to self-teaching marked as our reading. |
| `n_mhwZbGIqljR3mo5G` | integrity | 4 | accepted | 'self-play and verifier-grounded reinforcement learning'. |
| `n_QbyKYz1juxqOBmVj` | integrity | 4 | accepted | 'a student of equal or greater capacity can exceed its teacher'. |
| `n_d_vHf7EX5szReVAd` | integrity | 4 | fixed | Central rates scoped to language models, both ends cited. |
| `n_nb4kAM7Plz8FK832` | integrity | 4 | fixed | Snell et al.'s 'may' and scope kept: on the hardest questions test-time compute 'may not be' one-to-one exchangeable. |
| `n_-mjbALaSJhiY_SmO` | integrity | 4 | accepted | 'distillation passes a teacher's reasoning to smaller models'. |
| `n_wa5BGuteFqZ1UyFw` | integrity | 4 | accepted | SPIRAL no longer cited for weak transfer: 'mixed transfer, weak for most math-tuned models but broader under' RL and self-play. |
| `n_aQYmhJRXY0Ulq1Yj` | integrity | 4 | accepted | 'much reported emergence may be a metric artefact'. |
| `n_I8y7UZ48E2j8dHHE` | integrity | 4 | fixed | Pistillo narrowed to 'the routes as loopholes in a compute threshold'. |
| `n_2q9rv-nEDCdNnNwx` | integrity | 4 | accepted | 'predictability that is better in aggregate than per task'. |
| `n_xD_DggYb8QRw0r01` | editor | 4 | accepted | 'so it is neither a lever nor a channel'. |
| `n_s--zCoUyYC6bUWoL` | editor | 4 | accepted | 'though the sign was not robust'. |
| `n_rIWFcmZy34z_CUXi` | editor | 4 | accepted | Split into two clauses. |
| `n_0SR5DKt45VlVMOaZ` | editor | 4 | fixed | 'Post-training adds a jump J:' merged with the integrity rewording of J. |
| `n_F0OYjmJNHtbKC8fL` | editor | 4 | fixed | Same rewrite as the reviewer note: each qualifier now has its subject. |
| `n_cRyzBfDdXRhyBr2-` | editor | 4 | accepted | Applied: inference costs more than it saves in training compute, visible on registered chips but not on consumer GPUs. |
| `n_YVCav7JcQfbjG2-b` | editor | 4 | accepted | Colon before 'the computational terms of breakout time'. |
| `n_3dpkhUoehOsTSJqT` | editor | 4 | accepted | 'no collapse on accumulation'. |
| `n_bjVG3-wSvyp_-7VB` | editor | 4 | accepted | Parentheses around the gap's name. |
| `n_zgjGzLwnQ2JwjcoN` | editor | 4 | fixed | The ledger unit is right; reworded so the days counted are days of E18's window. |
| `n_-lml_if3lmWYBi1C` | editor | 4 | accepted | Sentence split. |
| `n_bPzftnbpCaUMdEEk` | editor | 4 | fixed | Reworded around the ledger link: models 'among the' most capable. |
| `n_B_EnY3Mn3H3eScFP` | editor | 4 | accepted | 'the number of OOM of inference compute that replaces one OOM of training compute'. |
| `n_HvDFI0_AG1lBLb4d` | integrity | 5 | accepted | 'can become supercritical'. |
| `n_T4OeuA9lFZrNQu9r` | integrity | 5 | accepted | 'wide and may be biased'. |
| `n_HbxKfY64tOkfOPK4` | integrity | 5 | accepted | 'Models struggle to pass identity checks'. |
| `n_-_8sbeR6JtcKU21M` | integrity | 5 | fixed | Kwa et al. cited for the metric only; the horizon figure to METR's data. |
| `n_4v19OtuITBV00O6q` | integrity | 5 | accepted | Each source credited for its own part: which host types to target, which links to cut. |
| `n_3goD8PmIq9FfHjdR` | integrity | 5 | fixed | Zweiger et al. narrowed to the models tested; the other attributions stand on full texts. |
| `n_cg_BD3UAEjm4xuZz` | integrity | 5 | fixed | 'If and only if' dropped: loops with nonnegative couplings run away when rho(K) exceeds one; Burtsev credited. |
| `n_M3DsEhOybp9VU2zl` | integrity | 5 | accepted | Applied with the repository's key for Whitfill and Wu. |
| `n_qaSSBsZxrlcNRewO` | integrity | 5 | fixed | Burtsev's amplification rate 'approaches' its value, in the limit the source derives. |
| `n_hN0-FVGiipfhB3LE` | editor | 5 | accepted | 'resist runaway'. |
| `n_PWnRRGJ_ExnkvdQJ` | editor | 5 | accepted | 'are untested'. |
| `n_49GisPpOaXHxEPH1` | editor | 5 | accepted | Applied: compute fixed first, then the corrected gain with its percentile in parentheses. |
| `n_ZdFHaIa0LO-Izvct` | editor | 5 | fixed | Burtsev's rate written with K, approached above a gain of one. |
| `n_E9O1uwi9jeo3gPe-` | editor | 5 | fixed | Closure is now chi, so e is only P2's energy per useful operation. |
| `n_VJ8HPMHL7j0BMUa3` | editor | 5 | accepted | Applied: 'This is D2's K' as its own sentence. |
| `n_XQ6us6lAguMPCL3k` | editor | 5 | fixed | The chip and revenue loops prior work; learning from use and replication, in this form, an unsearched extension. |
| `n_KBWISxD-gPginPHW` | editor | 5 | accepted | Condition leads. |
| `n_6r83s3S3fCw6uZZ9` | editor | 5 | accepted | Applied: 'its estimates leaned subcritical, and two held-out sets did not remedy this'. |
| `n_J2WO12Q-zucAfbIu` | editor | 5 | fixed | Reworded around the ledger units: the loop graph's entries, then those E11 bounded. |
| `n_RFMRgMRFFQtwA-Y6` | editor | 5 | accepted | 'No gain is yet measured well enough'. |
| `n_gv6Jz__X99DrRolG` | editor | 5 | accepted | 'prior work, as is the program's metaphor'. |
| `n_Bvd2BT4kah4i72mJ` | integrity | 6 | fixed | The CTF's undergraduate share a ledger link; Morris et al.'s levels and Pope et al.'s model named; the rest stand. |
| `n_4ZHfWE_KSqm8EEre` | integrity | 6 | accepted | 'each has human baselines, expert ones for all but persuasion'. |
| `n_l7bweme5ugck4Wi2` | integrity | 6 | fixed | Benton et al. kept on its full text; Greenblatt et al. and Finke et al. softened. |
| `n_U1AJqGavA-ZSx5hN` | integrity | 6 | fixed | FrontierMath's saturation now shown with ledger links. |
| `n_vR1Z2mxWvuyJzEnG` | integrity | 6 | accepted | 'the detectors tested failed against adaptively retrained small models'. |
| `n_5Rsw7g9BOPr5a36x` | integrity | 6 | accepted | 'seen test sets may partly measure memory'. |
| `n_izu0eSsIn2VnRV7c` | integrity | 6 | fixed | Applied: 'without the compensating arithmetic mean that Fourati criticises'. |
| `n_cDv5_VAaOIusknty` | integrity | 6 | fixed | 'an evolutionary coding agent run on general language models'. |
| `n_RO6twV3jKw2A-l5t` | editor | 6 | fixed | F3's proposal for the line, and the loop the optimiser joins, both named. |
| `n_Z2JcsdAkci5JN32M` | editor | 6 | accepted | Applied: '(none of them an organisation)'. |
| `n_Z6IhyYpZhlQ6ixVp` | editor | 6 | fixed | Applied: 'We did not find a measure of copies from held compute', with Pope et al. as a model of inference cost. |
| `n_WvYbIl3qPBrChwrE` | editor | 6 | accepted | CTF defined at first use. |
| `n_1pJJXUOcVfX812Q7` | editor | 6 | accepted | 'times' added after the second figure, outside its ledger link. |
| `n_N75h9Shalt0BOmrf` | editor | 6 | accepted | 'No battery compares a system with an organisation'. |
| `n_kYCkjCvTILUFi5dp` | editor | 6 | accepted | Applied: 'at equal compute and money; it is censored, never extrapolated'. |
| `n_HajLsAxTt168JK98` | editor | 6 | accepted | Applied, and the sentence before split so the E3 caveat stands alone. |
| `n_dHhjyJ9pLUDqEQ6-` | editor | 6 | accepted | Applied: 'It gives the endpoint as a definition, not a trigger.' |
| `n_0sme4p8sMl2xYtnN` | editor | 6 | accepted | Applied: copies n 'is the number of instances', and 'quality is' S's best score. |
| `n_igzZSEj-muKMLoBN` | reviewer | 7 | fixed | E6's grid ranges given as ledger inputs; the finding structural to the rebuilt models, not evidence about real parties. |
| `n_U5t5CpkJ6cNo6kPr` | integrity | 7 | accepted | Comparator named; the comparison said to rest on Emery-Xu et al.'s Proposition 2. |
| `n_iChpQHnjt-Ua4pBz` | integrity | 7 | fixed | VerWey cited only for lead times from fab construction records. |
| `n_dx1WWbKgo9w1iaSh` | integrity | 7 | fixed | No race model with a full verification regime found; Gan's and Aarne and Petrie's named as closest. |
| `n_8-KgmAIy4lQppZxA` | integrity | 7 | fixed | O3's citation scoped to chokepoints and chip tracking; the other attributions stand on full texts. |
| `n_rj7lpi-E_uSyiGWQ` | integrity | 7 | fixed | Hendrycks et al. cited for the frame, not for O2's definition. |
| `n_6Wu3EvKL7F1whHWJ` | editor | 7 | accepted | 'above the no-information case'. |
| `n_cS6xPI5wpy_guB5e` | editor | 7 | accepted | Applied: 'only the pace is seen: training compute grows'. |
| `n_U4tvlJB0ni-SruEY` | editor | 7 | accepted | Applied: 'C7 applies D4 to coalitions, following the hardwired-pause threshold'. |
| `n_ozdjyLy4H4g44oZ9` | editor | 7 | accepted | Applied: 'the history comes from the table's sources'. |
| `n_IYJwTLMRz0EzFkss` | editor | 7 | accepted | Applied: 'The erosion horizon and the leak fraction are both modelled'. |
| `n_bYyPprPRF7jWM2Oe` | editor | 7 | accepted | 'a rank correlation r_s'. |
| `n_mJD7oPj_r5-OqAL-` | editor | 7 | fixed | Applied, ending 'eventually found or disclosed', since South Africa disclosed its programme. |
| `n_XgcdOr6yKLwFsfWa` | editor | 7 | accepted | EUV defined at first use. |
| `n_BrbWPImq1SFUK1x3` | editor | 7 | accepted | Applied: 'the largest share a coalition may hold'. |
| `n_xTWc9Y1xqBM1_h7i` | editor | 7 | fixed | Semicolons applied; the follow-up period named. |
| `n_YsVr58vlOjsfL5tH` | editor | 7 | accepted | Applied: 'the share of output escaping accounting'. |
| `n_NBpvAxKfzkxnzuJv` | editor | 7 | accepted | Applied: 'but not in China'. |
| `n_CRrwfjSXpVsZD3SR` | editor | 7 | accepted | 'times' added outside the ledger link. |
| `n_l5mC-DTU7qj5ke-6` | reviewer | 8 | fixed | Now a partial order: the Pareto-ordered pairs listed, the ranks labelled a judgement with their rule stated. |
| `n_Qc_3sxfth-rdPK2v` | reviewer | 8 | fixed | Ho et al.'s compute share and E1's reconciled as different outcomes; necessity stated as a judgement. |
| `n_dmMrJlCenvVRxoG4` | reviewer | 8 | fixed | Line rejoined; the grade change reported in full. |
| `n_iFFIHIv3b4oSGBSk` | integrity | 8 | fixed | Lines rewrapped so no ledger link starts a line; the grade change reads in full. |
| `n_G7zcmHN8BH-KaZwQ` | integrity | 8 | dismissed | Dismissed: Koopmanschap and Barten, Nevo et al., Zweiger et al. and MTAIR say it in their full texts. |
| `n_7dI0e40K2hdvOCv3` | integrity | 8 | accepted | Both conditions now stated. |
| `n_LLRYVQ0O6VzGi-ab` | integrity | 8 | fixed | Ho et al.'s figure scoped to pre-training gains on two language-modelling benchmarks; necessity our judgement. |
| `n_08lK-Zz39UCcAygR` | editor | 8 | accepted | Applied: 'our grades order those' pairs 'the same way'. |
| `n_iGw9uPhVrnHmhdlE` | editor | 8 | accepted | Applied: 'three blind graders and ourselves, grades its effect highest'. |
| `n_1YObna5TEV9nT73T` | editor | 8 | fixed | Rewrapped in the source so the grade's link does not start a line. |
| `n_s1Ymt-fEO7sGoQ2o` | editor | 8 | fixed | 'It is placed third, by the judgement above, because it is the most visible'. |
| `n_VcATX4OSDbLa8GNs` | editor | 8 | fixed | Own sentence naming what has the room: software efficiency. |
| `n_oNLiPxVNv4vyv3m4` | editor | 8 | accepted | Applied: 'are Pareto-ordered: one pathway is graded higher on both criteria'. |
| `n_OnAyD_bxIRgPCP1Z` | editor | 8 | accepted | Applied: 'if the two effects are read as equal'. |
| `n_xweFDQrNCMMsYQz_` | editor | 8 | accepted | Applied: 'only if compute's share of research input were below' the threshold. |
| `n_wHc-iyD2sxOqQnKi` | editor | 8 | accepted | Comma added. |
| `n_64jPJuGJZ5555Uxi` | editor | 8 | accepted | Applied: 'We did not open the book itself, so our confidence in this reading is moderate'. |
| `n_extEk3ThKafvrzs5` | reviewer | 9 | fixed | Cloud reconciled: chips registered and counted; the gap is attributing chip-time to the renter, with no measured rate. |
| `n_pjdNbKryPaHX6Mf6` | reviewer | 9 | fixed | The illustrative T_r called a placeholder from one case, its T_d not E5's, and what scales with it named. |
| `n_5BWgsXuZKXM8EL_Z` | reviewer | 9 | fixed | Lapsed chips leave fewer chips but not less progress; Proposition 1.11 stated. |
| `n_6_gJaVh0SLeXDXls` | integrity | 9 | fixed | Gan's model 'at its illustrative payoffs' does not support prevention; the flexHEG attribution stands on its full text. |
| `n_LNvs7xBOH_2XMl1F` | integrity | 9 | fixed | Barrett and Dannenberg's step marked as our conjecture in D4. |
| `n_xP2cU6XXxvTxEFgw` | editor | 9 | accepted | Applied: 'While blocs disagree, the old tables stand'. |
| `n_Vxx9apNKyiuW_0Qr` | editor | 9 | accepted | Applied: 'or the path could cross the line within one tabulation period'. |
| `n_zjZTnJI_iHITgry7` | editor | 9 | accepted | Applied: 'so the holding lapses. The costs are hold-up and tables that fall behind algorithms.' |
| `n_SEigPIZw5g3399my` | editor | 9 | fixed | Now 'Chips lapsed on a violation stay lapsed for that party', as the formal file's (A1.8) has it. |
| `n_1hfTbTOGHUbaDd1F` | editor | 9 | accepted | Applied: 'The verdicts on unregistered chips rest on response alone: those chips hold no licence that could lapse.' |
| `n_Vimtgkk8ecUT5hR8` | editor | 9 | accepted | Applied: 'following flexible hardware-enabled guarantees (flexHEG)'. |
| `n_qOXW1GX9DwcgPXL0` | editor | 9 | accepted | Applied: 'and the judgement it needs where the evidence does not decide is unmeasured'. |
| `n_oJExK9OLEMpNXOw-` | editor | 9 | accepted | Applied: 'T_b(p), the time from a party's holdings to C\* (...), is tabulated'. |
| `n_5YbWw5JLl0N4PF7w` | editor | 9 | fixed | Rewritten with the cloud fix: these paths are restricted at the source (L1, L2, L4). |
| `n_cnerQCV4GmxJodu1` | editor | 9 | accepted | Applied: 'a declared path must show a T_b of'. |
| `n__F0oXnnP77SyRibZ` | reviewer | 10 | fixed | L2 gives the bound floor over a pause's run and as chip-time at any run length; the pool's multiple is over that floor. |
| `n_3nsdhj1lweVqLdzs` | reviewer | 10 | fixed | L3's boundary drawn by who makes the change; the inspector's checks named; self-report among rivals stated. |
| `n_lpx-1Fl4bcLtD2Q4` | integrity | 10 | accepted | L1's checkpoint trigger said to extend compute thresholds as an initial filter for scrutiny. |
| `n_Q4MkDl558eDvmdVr` | integrity | 10 | accepted | 'no loop gain for it is measured' applied. |
| `n_g3HK2xC_yLf3429R` | integrity | 10 | fixed | The H100e unit no longer credited to Sastry et al.; L1 cites California's law for counting modifications. |
| `n_4jwICAiGJXqmI1Kg` | integrity | 10 | fixed | RepliBench: models 'struggle to pass' the checks; providers' checks credited as proposed only. |
| `n_rRXHrONrCc65qE7M` | integrity | 10 | fixed | Nevo et al.'s judgement paraphrased, not quoted: 'not yet achievable'. |
| `n_5fsqa2xySbMZqa5h` | editor | 10 | accepted | 'where' became 'whereas'. |
| `n_yU-WiQ1IfpfBPP8L` | editor | 10 | accepted | Comma added after 'Off the registry'. |
| `n_a7tqvlZaQ9HNzmYN` | editor | 10 | dismissed | Dismissed: the chip-time floor is already the FP8 bound, and the editor withdrew the note. |
| `n_o0QW56CkfR5-Yoxm` | editor | 10 | accepted | Reordered: new chips above a technical threshold, defined as in export rules, get a unit identity. |
| `n_KE4YiwPWgjJHmCDM` | editor | 10 | accepted | 'more narrowly than in the MIRI draft' moved next to 'restricted'. |
| `n_OinL2htZPSMlSTeF` | editor | 10 | fixed | Now 'two parties need a cross-party gate too (L4, L5 or the pool)'. |
| `n_2XbsTsKd7NFQKqnB` | editor | 10 | accepted | Now 'our search found no threshold on the teacher's elicited capability, so ours is a design choice'. |
| `n_o1K8rgup_Ox6mLmu` | editor | 10 | accepted | FDA is spelled out at its first use in the paper. |
| `n_DFvz54BHo8fUeT6g` | editor | 10 | accepted | Now 'Since loops that are each subcritical can, in models, be supercritical together'. |
| `n_4_vEs8ZWb2sn4N5I` | editor | 10 | accepted | Comma added before 'and the registry must resolve'. |
| `n_4XS3-GidKLYu4f0b` | editor | 10 | fixed | The pool's multiple is over the FP8 bound chip floor. |
| `n_fFH_9QOalrdQwU_8` | editor | 10 | fixed | The floor stated as a bound at full utilisation and the FP8 peak. |
| `n_Fc-llGfARFYTeZyx` | reviewer | 11 | fixed | Lapse by default says what is not modelled (incentives, acceptance, disputes, false lapses); E25's false stops given. |
| `n_fnq685WZxCKB9_0J` | reviewer | 11 | fixed | Proposition 9.4 cited from the formal record; the log made conditional on an honest hash majority. |
| `n_j4-lmF80lYqSYcyr` | integrity | 11 | fixed | Three attributions corrected (Bonneau et al.'s section, flexHEG's open problem, Baker's tips); E6's finding marked as ours. |
| `n_td5J9vugfzuiKU42` | integrity | 11 | fixed | The taxonomy's 'No prototype' paraphrased, not quoted, and the mechanism named. |
| `n_USUFwWcsqrVOroeQ` | integrity | 11 | accepted | Physical access 'has broken' current server CPUs' trusted execution, so touched chips are assumed breakable. |
| `n_4-50rpCVwuSIJQTA` | integrity | 11 | fixed | Licence clock credited part by part: the counter to flexHEG, the header-checking enclave to Mouallem et al. |
| `n_Pvx6Zr8_dsIvBNa6` | integrity | 11 | accepted | The evader's best path cited to Washburn and Wood, not Baker et al. |
| `n_yCcxFlCtfxLsMcyd` | integrity | 11 | fixed | No method yet proves a declaration true: proof of learning spoofed, data proofs tested only against known attacks. |
| `n_KYQKE-Gy1TK0TAQi` | editor | 11 | fixed | Now 'leave only a bypass built in before the chip exists'. |
| `n_Ef9ccyxayCZMnuF1` | editor | 11 | accepted | Now 'Reserving short periods for holdings near the line softens it.' |
| `n_1zIzGeqpFyeYdds1` | editor | 11 | accepted | Now 'following designs by RAND and others'. |
| `n_N1-fyCrXI4it7bO3` | editor | 11 | accepted | Now '; and a flaw in fixed hardware breaks every chip until it is replaced,'. |
| `n_ETr-JJOdELgPE-O0` | editor | 11 | accepted | Now 'which it may not when the prize is a decisive advantage'. |
| `n_cn5GDt_1NXxJnUX2` | editor | 11 | fixed | The taxonomy's rating its own sentence, with its subject. |
| `n_KE7ShRNbhC906S4Z` | editor | 11 | accepted | Now '; a class break breaks a whole design until a fix re-keys it'. |
| `n_-LL1aFNrHaB5sxO0` | editor | 11 | fixed | Bonneau et al.'s specification named, with combined national beacons. |
| `n_ksf3KIaedkcfmAKf` | editor | 11 | accepted | Split: 'The draws use block hashes an attacker must pay to bias'. |
| `n_yr51cVc-QW0RQNHN` | editor | 11 | accepted | Now 'above the no-information case'. |
| `n_emsvW39e0Q7CcwPb` | editor | 11 | accepted | Now 'a broken secure element'. |
| `n_ZkZ5_dmxfcxBf0t8` | editor | 11 | accepted | Now 'Silence and deadlock cause a lapse'. |
| `n_QukGW64go4WB040F` | integrity | 12 | fixed | MIRI's withdrawal notice now has its own ledger id; the other attributions stand on opened sources. |
| `n_Ix7Zt97XLzDLZsRv` | editor | 12 | accepted | Now 'no fund pays a state that much'. |
| `n_w0OOmLCpyUJtnD3X` | editor | 12 | accepted | Now 'does not hold for a fast run'. |
| `n__UeQo1Mv7fNA_WRj` | editor | 12 | accepted | Comma added after 'outsiders'. |
| `n_mPxWVtOs5ywkPo1a` | editor | 12 | accepted | Now 'As an interim rule, which gives no prevention guarantee, parties'. |
| `n_Egy_PtMSxFGl-5jv` | editor | 12 | accepted | NPT is spelled out at its first use in the paper. |
| `n_od6SrQVRowQ6wQSE` | editor | 12 | accepted | Now 'there the regime can only deter'. |
| `n_mE_8PJWjBN1Ilc2G` | editor | 12 | accepted | Applied: 'with response counted from notice and assets frozen, the notice period N must satisfy'. |
| `n_EzYtb_tmKE0b1fsV` | editor | 12 | accepted | Now 'it slows the drift the pool can use'. |
| `n_BtfBelMmYNPSFfuS` | editor | 12 | fixed | MIRI's notice its own sentence and ledger link, a match only our illustrative inputs make. |
| `n_NFzyMZ6kEJs20gmb` | editor | 12 | accepted | Now '(our arithmetic, assuming every gain reaches the holder)'. |
| `n_ijzQHxYJEQ1sA2Jc` | editor | 12 | accepted | Now 'The protocol is designed to shrink the pool'. |
| `n_g_S8todAGmXG_5J4` | editor | 12 | fixed | The coalition bound named, in Theorem 7.2's drift form. |
| `n_gb9nsImosZ6liBor` | reviewer | 13 | fixed | Useful AI's freedom narrowed to the interim rule; costs estimated only where the ledger has a number, the rest named. |
| `n_pLMRobizOSx9N51P` | reviewer | 13 | fixed | A cyber-decisive system below D1 stated as a gap in the threat model, able to attack the verification layer. |
| `n_Uh9btu7yYurMqoZd` | integrity | 13 | fixed | Handa et al. cited only for today's everyday use. |
| `n_CJI0pZZ_RIHqtZUr` | integrity | 13 | fixed | Barnett and Thiergart cited for lower bounds only; the expert-level point kept as ours, from D5. |
| `n_Kztd2v21_M5BDMsn` | integrity | 13 | fixed | Nevo et al.'s judgement paraphrased, not quoted. |
| `n_vGobPvMRA2HaDAgQ` | integrity | 13 | fixed | Mouallem et al. credited for a height clock in trusted hardware. |
| `n_LJn39Zb0bC-Z48rD` | integrity | 13 | fixed | Sealed declarations credited to their own sources, not the log's. |
| `n_8EhJ7bFa51SOj5_P` | editor | 13 | accepted | Now 'The flexHEG design gives expiring licences'. |
| `n_1e_UqQL16y_YZ6T_` | editor | 13 | accepted | Now 'MIRI's draft gives thresholds, inspections and frozen withdrawal'. |
| `n_KFxRAH7TRNG_UfCu` | editor | 13 | accepted | Now 'as a point estimate'. |
| `n_RsyRwt-NwLhOQ0g2` | editor | 13 | accepted | Now 'burdens small actors'. |
| `n_Puyx76FYsBOscUHa` | editor | 13 | fixed | Recast with the integrity fix: above expert level D5 has no demonstrations to elicit with. |
| `n_j-s7LAQolTnRlIUG` | editor | 13 | fixed | Now 'building chips and models outside the regime open to a state with its own chip chain'. |
| `n_3R1b3wUEx15pLhzW` | editor | 13 | accepted | Now 'others give the IAEA-style line'. |
| `n_IQAaV9odPCjDl4JD` | editor | 13 | accepted | Now 'the fifth, teacher-keyed distillation, extends prior work narrowly'. |
| `n__t8p0IobdupQW6bz` | editor | 13 | fixed | The clause moved to the first subsection: 'only under the interim rule, which gives no prevention guarantee'. |
| `n_FlsrxFdb3skBkU6l` | editor | 13 | accepted | Now 'holds only below a ceiling, which is raised only on evidence'. |
| `n_7eE35J90NpbNNfRv` | reviewer | 14 | fixed | The two biases in E5's rate set side by side: no verdict resting on it holds in either direction. |
| `n_YzY_iHbs-4hot_Cc` | reviewer | 14 | fixed | Proposition 7.1 stated once, its fixed-algorithm case labelled. |
| `n_PfkUL4eEpjaBlRsL` | reviewer | 14 | fixed | Website proof links removed; the longer proofs in the proofs appendix; textbook results marked and credited. |
| `n_2RGWH5GqFQcT9Dfa` | integrity | 14 | accepted | Complements and substitutes: Whitfill and Wu's baseline model finds substitutes, now said. |
| `n_sht5fpDPwhqrzii5` | integrity | 14 | fixed | Each formal attribution says what its source is cited for. |
| `n__KQVxxPvjkMRYoNK` | editor | 14 | accepted | Applied in the rewritten Corollary 1.6a sentence: 'times at the high end'. |
| `n_8E7fd7oP-s9hl4vi` | editor | 14 | accepted | Applied: 'least-closed' and 'most-closed', merged with the integrity rewording. |
| `n_2rkubEfcmcVBpz5-` | editor | 14 | fixed | G(x) = x at fixed algorithms, so section 12's form is Proposition 7.1's special case. |
| `n_bv5Txj2HYPwMPszp` | editor | 14 | accepted | Applied: 'as in the partial-factor format'. |
| `n_59bN1PawaCXG_Kue` | editor | 14 | fixed | Proof links removed in favour of the proofs appendix. |
| `n_BAY8ljq1OGyCY4oF` | editor | 14 | accepted | Applied: 'where the ratio tends to 1'. |
| `n__ddFmeqmxGMJNozC` | editor | 14 | accepted | Applied: 'the evader is missed with chance'. |
| `n_clxLXhtll5yI3U14` | editor | 14 | accepted | Applied: 'Without re-checks, and if findings occur only while it works'. |
| `n_rwI5RzHyDB0UFGiQ` | editor | 14 | accepted | Applied: 'which needs no chain; the height adds only an expiry for chips that are online'. |
| `n_mD6U_Fwkjt1z3aH3` | editor | 14 | accepted | Applied: Lemma 1.1 called an identity; Gan's condition at a constant rate. |
| `n_eGPVf4VKWRCxWLPz` | editor | 14 | accepted | Applied: 'and no deviation profits a party with'. |
| `n_3VX63L6Msguvo2lE` | editor | 14 | fixed | Corollary 1.6a's relation stated in full, for the launch-speed time. |
| `n_5GGgJnO5sL5eoGHS` | reviewer | 15 | fixed | E5's cases split into outside discoveries and disclosures, censored at disclosure; the sample's bias stated. |
| `n_6yCD43yOzlht7CBm` | reviewer | 15 | fixed | E1 narrowed: an unstable fit, not shown unidentified; the full-sample rate set against A3's published range. |
| `n_QxaQYh8xKrvooKpo` | reviewer | 15 | fixed | E11 accounts for every entry: by measurement, by a natural range, by accounting, or unbounded. |
| `n_zc1n232PYvo843Oh` | reviewer | 15 | fixed | The methods appendix gives each experiment's question, data, sample, method and status. |
| `n_r5HjlCB6GV5CxI0u` | integrity | 15 | fixed | Chip sampling is Shavit's modelled estimate; E8's sources each credited for their part. |
| `n_pZaSSWixRn0deutj` | integrity | 15 | accepted | Applied: metering's rate is from simulated datacentre power, not a real facility. |
| `n_24ZK1BymJWik3VWp` | integrity | 15 | fixed | E21 names the system and the runs, its selection biased up. |
| `n_YwTJiiFUNBzlHCgh` | integrity | 15 | accepted | E6 reproduces Barrett and Dannenberg's analytical framework, not their experimental results. |
| `n_xHW7sLITkxkjAHTE` | editor | 15 | accepted | Applied in the rewritten E1 paragraph: 'public data fix no interval'. |
| `n_Pwznt3YtyOKQQBEr` | editor | 15 | accepted | Applied: 'No battery compares a system with an organisation'. |
| `n_4r9OF69tbjFFxI6B` | editor | 15 | accepted | Applied: the gain at fixed compute, then the condition under which it would exceed one. |
| `n_pZVPt9-R26zbqxZo` | editor | 15 | fixed | Reworded around the ledger links: the graph's entries, then each kind of bound. |
| `n_OpsBc4IBiRq6c5Pt` | editor | 15 | accepted | Applied: 'Since its baselines time one person on single tasks'. |
| `n__hEQX1DHYPwDrWMP` | editor | 15 | accepted | Applied: 'succeeds per attempt with probability'. |
| `n_dQfEVzM3c09vdSsz` | editor | 15 | accepted | Applied: 'The crossover budget t* rises with release date'. |
| `n_Z-1kstsbmO5QF0FK` | editor | 15 | accepted | Applied: 'where the expression predicts no delay'. |
| `n_CVqJJYf8VZG5kraY` | editor | 15 | accepted | Applied: 'tests that assumption by regressing'. |
| `n_4KHNCR15p5_AuGVT` | editor | 15 | accepted | Applied: 'a decisive test would need' its stages, 'so the ranking cannot be tested'. |
| `n_eEsIjcEs87MpnO0Z` | editor | 15 | fixed | The unit is right: days of Epoch's window on which both models have a compute estimate. |
| `n_kJuhh4JTP3_MpQTK` | editor | 15 | accepted | Applied, naming the system as the integrity desk asked. |
| `n_xkc0plTYpYS52cmo` | editor | 15 | accepted | Applied: E13 and E14 'would measure' C8's energy and distribution inputs. |
| `n_37HqGpXf3eJ4xZyY` | reviewer | 16 | fixed | An import artefact of the flattener, fixed there; the source's list items are whole. |
| `n_NLdTuBnbEfEPwP_U` | reviewer | 16 | fixed | The fourteenth check and Propositions 1.10 and 1.11 said to postdate the level 6 rerun; all fourteen pass now. |
| `n_7e0GP1OUJzyv_xRS` | reviewer | 16 | fixed | Emery-Xu et al.'s Proposition 2: evidence in the paper; fails as stated at their parameters, holds in the limit. |
| `n_uwi8yD4Kdso7nEtF` | reviewer | 16 | fixed | Who ran each level: Claude models of the family that wrote the work, and what each was told; the record only that independent. |
| `n_bHtVUFkj0NEFXErz` | integrity | 16 | fixed | The fourteenth check dated from git, after level 6; all fourteen rerun and pass. |
| `n_2DwRvzDbKMY8dQPS` | integrity | 16 | dismissed | Dismissed: Fréchet and Bostrom were opened in full by the second level 1 search. |
| `n_yY_Jp17Xz102VnKl` | integrity | 16 | fixed | Emery-Xu et al.'s Proposition 2 narrowed to its Figure 2 parameters, with the failing step named. |
| `n_Clvc9bRJxyYACsKT` | editor | 16 | fixed | An import artefact of the flattener; the source's item is whole. |
| `n_fouW-FzJ8BLxi2A9` | editor | 16 | fixed | The levels named L1 to L6 and distinguished from Part II's limits. |
| `n_Q0MlF7v7kTqjiMnb` | editor | 16 | fixed | An import artefact of the flattener; the source's item is whole. |
| `n_moZJ6Tcp_ECf3dEQ` | editor | 16 | accepted | Applied: 'declines to give an order of arrival'. |
| `n_c8uT8i_AlgWMZTnP` | editor | 16 | fixed | An import artefact of the flattener; the source's item is whole. |
| `n_-KnAuZtTWG1KD8F8` | editor | 16 | accepted | Applied: 'a definition, a framing, a judgement or a design'. |
| `n_MT9hADEkNtL1Gz_g` | editor | 16 | fixed | An import artefact of the flattener; the source's item is whole. |
| `n__EAETEst8BDFO1CH` | editor | 16 | accepted | Applied: semicolons in C8's item, the E27 clause its own sentence. |
| `n_aIrBiNXulvCHNz9A` | editor | 16 | fixed | An import artefact of the flattener; the source's item is whole. |
| `n_HrTZqY74JmhMvJmu` | editor | 16 | fixed | An import artefact of the flattener; the source's item is whole. |
| `n_mmUKXzNgkoEjACdS` | editor | 16 | fixed | The fourteenth check came after the level 6 rerun. |
| `n_Cb12rwHj7ARMsNpO` | editor | 16 | fixed | An import artefact of the flattener; the source's item is whole. |
| `n_wSXadoIDu6CcMXxt` | editor | 16 | fixed | An import artefact of the flattener; the source's item is whole. |
| `n_pLoCPvy-tMFX3-gU` | editor | 16 | fixed | Rewritten with the Emery-Xu evidence. |
| `n_FtyMT8tobDFIW-LV` | reviewer | 17 | fixed | Fifth footing added, attempts that can be bounded; L3's self-report and the cyber threat named. |
| `n_oGTktAq_mlqGRxEV` | integrity | 17 | fixed | Barrett and Dannenberg's reason given; disagreement acting the same way marked as our conjecture. |
| `n_e84UNSdWEGNdwY62` | editor | 17 | accepted | Applied: 'an interim rule that gives no prevention guarantee'. |
| `n_PwMSbTRvkMFBtoTt` | editor | 17 | fixed | Echoes Part II: treaties often ask little beyond what states would do anyway. |
| `n_-JhVyufSSu-xpJgx` | editor | 17 | fixed | Heading is now 'What would make the protocol fail'. |
| `n_W6HIqL_lwtsi6ndd` | editor | 17 | accepted | Applied: 'registered chips are to attest what they load'. |
| `n_Bn4-1KCldIKIFKIW` | editor | 17 | accepted | Applied: 'cannot tell whether a fast run is found sooner or later than a slow one'. |
| `n_oMN1iGK22Qf8tRas` | editor | 17 | fixed | Conclusion first, restated with the two conventions. |
| `n_-OB8a1qhvBywdRu5` | editor | 17 | accepted | Applied: 'measured against such an adversary'. |
| `n_fiDrc0v-APPoWuuR` | editor | 17 | accepted | Applied: 'A model that games its evaluations hides adaptively'. |
| `n_AaA6a93nzriSbzE0` | reviewer | 18 | accepted | 'Then Paperwright's desks.' removed. |
| `n_c7ryI5bhI_Hl8DOc` | integrity | 18 | accepted | Covert times stated as transfers, central estimates that do not hold for a fast covert run. |
| `n_aJ0Ms9b9cnflRNUG` | integrity | 18 | accepted | E18's jumps stated as a substitute backtest; the lag it stands in for untestable on public data. |
| `n_V0g5Pxe4Vm_pCNwB` | editor | 18 | fixed | Now 'a count of the untraced pool, and a measure of how far E27's historical stocks stand in for chips'. |
| `n_MeuKqq4fmelx4zZo` | editor | 18 | fixed | Comma splices split into one finding per sentence, the covert clause taking the integrity desk's wording. |
| `n_5bVlyR6Li8--5BIJ` | editor | 18 | accepted | Applied: 'Four results would change this picture most'. |
| `n_OEvoKyeX5JfjPLd6` | editor | 18 | accepted | Applied: 'a protocol that would stop it while useful AI stays allowed and keeps improving'. |
| `n_qWa425GGS4sRR5As` | editor | 18 | accepted | Applied: 'from one above 1'. |
| `n_IyrDD0tnwLEaFEoT` | editor | 18 | fixed | The fragment is deleted (with the reviewer's note). |
