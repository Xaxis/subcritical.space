# Verification, and whom it trusts

Each party the design trusts is listed in @tab:protocol-trust, with what it is trusted for, what a
breach would break and what limits the damage.

Table: Whom the verification design trusts, and for what {#tab:protocol-trust}

| Party | Trusted for | A breach breaks | Limited by |
|---|---|---|---|
| The chip's secure element | Licences, attestation | Every on-chip channel [@chuang2026teefail] | Inspection, metering, re-execution; makers' diversity |
| Bitcoin's hash majority | Licence dates; one log history | Backdating, split views | Its cost |
| Rival log replicas | Publishing every entry | Proof of non-issuance | t signatures |
| Licensors from rival blocs | Renewal, refusal | Hold-up; collusion | Published rules |
| The inspection beacon | Unpredictable draws | Draws a miner steers | Rival contributions |
| Makers' unit records | A complete registry | Unregistered chips | Cross-checks |
| Evaluators | Not leaking weights | Weight theft | Enclaves |
| Chokepoint states | Binding themselves | Every limit | Nothing technical |

## Chips registered at birth

A registered chip runs only on a licence that names it, expires after one period
([3 months](../research/numbers.md#prot-licence-months) in flexHEG's example) and is renewed by k of n
licensors outside the holder's bloc: flexHEG's design [@petrie2025flexheg1; @petrie2025flexheg2;
@aarne2025flexheg3], following designs by RAND and others [@petrie2024offline; @kulp2024hem;
@aarne2024securechips; @sastry2024compute]. A feasibility taxonomy rates multiparty cryptographic
control speculative, with no prototype [@ansari2026taxonomy]. It fails through chips made without it
or before it, a vendor opposed to kill switches [@nvidia2025nobackdoors], hold-up and a broken secure
element.

## Lapse by default

A licence lapses unless renewed on logged evidence (declarations, attested powered time and location,
inspections granted) and k signatures by a published rule. Silence and deadlock cause a lapse,
flexHEG's default [@aarne2025flexheg3], so no halt waits on a political finding; rule changes need
every major bloc. The price is hold-up: rival blocs' licensors able to deny k signatures can stop
every chip a holder has, useful AI included. Reserving short periods for holdings near
the line softens it. This is noted, not modelled: the licensors' incentives, how blocs and licensors
are chosen, dispute resolution, why a state would accept the switch, and how often hold-up or false
lapses would stop useful AI. Only the clock's false stops are measured: in E25 a powered-time budget
set on Bitcoin's record before 2021 would have stopped [6.3%](../research/numbers.md#e25-oos-2021)
of 2021's licences early, which a margin of [1.012](../research/numbers.md#e25-oos-margin) would
have avoided.

## The licence clock

A licence names a recent Bitcoin block hash and ends at a block height; the chip follows the most-work
chain and stops there or when its powered-time counter reaches the budget. The counter is flexHEG's
[@petrie2025flexheg2], and an enclave that checks block headers and acts only after a set number of
blocks is in [@mouallem2026alerting]; the combination is an application. So lapse caps compute, not
the date: a refused holder keeps up to one budget per chip.

## Sealed declarations and the log

One log anchored in Bitcoin holds declarations, weight hashes, licences and exports [@laurie2013ct;
@gipp2015timestamping; @tomescu2017catena; @burford2020trustmachine]. Nothing in it can then be
backdated or shown two ways (Proposition 9.4 of the
[formal record](https://subcritical.space/research/formal#c9-the-height-clocked-licence)), but only
while honest miners hold most of the hash power, which a state commanding or coercing enough miners
could break; that premise is not defended here. Anchoring adds time without a time server, so no
licence predates the block it names, and one order of entries whatever the log's operators do;
whether that beats a log cosigned by rival operators is not analysed. To prove a licence was
*not* issued, a problem flexHEG leaves open [@petrie2025flexheg1], a chip accepts one only with t
signatures from replicas under rival operators, which spreads the trust without removing it. No
method yet proves a declaration true: proof of learning can be spoofed [@fang2023polbroken], and
proofs about training data are tested against known attacks, not proven [@choi2023potd].
Declarations go to evaluators only. This is a design choice on illustrative payoffs: in E6's rebuilt race models, disclosing compliance raised disaster risk above the no-information case across its grid (O2), after Armstrong et al. [@armstrong2016racing].

## Inspections

Challenges await accusations, which states rarely make [@opcw-ec109-dg22], so inspections are random at
a published probability [@avenhaus1996compliance; @avenhaus2002inspection; @vonstengel2016recursive].
The draws use block hashes an attacker must pay to bias, mixed with rival blocs' contributions, as
Bonneau et al.'s section 6.2 and combined national beacons do
[@bonneau2015bitcoinbeacon; @nist2019beacon]; a withheld reveal counts as a missed inspection. A known
last period unravels, so licences renew indefinitely [@fithian2026hardwired]; complying is then
rational only if membership outweighs an attempt (Theorem E.1), which it may not when the prize is a
decisive advantage. Inspections see declared sites only, and expose secrets [@coe2020arms].

## When a trusted party fails

Lapse does not bound a broken secure element, which enforces it. Physical access has broken the
trusted execution of current server CPUs [@chuang2026teefail; @buhren2021glitch], so the chips an
attacker touches must be assumed breakable; a class break breaks a whole design until a fix re-keys
it [@vanbulck2018foreshadow]; and a flaw in fixed hardware breaks every chip until it is replaced,
bounded only by makers' diversity [@nemec2017roca; @buhren2019sev]. Inspection, metering and
re-execution remain: a holder that quietly breaks its own chips runs on forged renewals until they
find it, then faces judgement, not lapse, which nothing here answers. States compel keys
[@lavabit2014court]; keys made per chip and never exported, firmware needing every major bloc and
keys registered at birth [@harack2025oxford] leave only a bypass built in before the chip exists.
Collusion beyond k licensors and t replicas is attributable, not prevented, and rival blocs colluding
against a third party are unbounded [@aarne2025flexheg3]. Every breach here is by people; an attack
by a capable system is outside the threat model.

## The evader's best path

An evader takes the path least likely to be detected [@washburn1995interdiction], so the miss is the
maximum over paths of the chance no channel detects before T_b(p) - T_resp(p), as in path analysis
[@snell2007itc20; @ward2016safeguards]; surveys combine channels only qualitatively
[@wasil2024verification]. Multiplying miss rates understates it (Theorem 3.1): in E5's
illustration the product is about 10^[-14](../research/numbers.md#e5-memo-log10-miss-1y) a year, while
the untraced pool is missed [91%](../research/numbers.md#e5-pmiss-max-1y) of the time, and cloud and
distillation have no channel. Channels are merged first by the textbook bound on a union and the
common-cause practice of risk assessment [@mosleh1998nureg5485]: channels on one hardware anchor count
as one, and inspections that follow tips are not independent of the tips, which give the IAEA most
of its suspect sites [@baker2023nuclear].
