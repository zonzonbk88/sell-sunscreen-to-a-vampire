# Sell Sunscreen to a Vampire — candidates log

Bounty: `u-azazex-sell-sunscreen-to-a-vampire-77171bae` — $2, top 10 paid (1st $0.62), free entry.
Deadline: 2026-12-03T12:50:00Z (19:50 +07 03/12). Round-1 cutoff: 2026-12-02T21:38:55Z (04:38 +07 03/12).
Opened: 2026-12-02T14:03:23Z (21:03 +07 02/12). Session started after open.
Build: LIGHT variant (today's full-V2.1 quota already used by 3 other one-liners) — 5 candidates, pairwise tournament, polish top 2. Playbook read before drafting. No stress test (light variant).

Judge criteria (in order): (1) on-subject — sunscreen AND vampire both unmistakable; (2) funnier — a sharp twist on the vampire's problem, not a bolted-on pun; (3) more convincing — by the end the vampire would actually buy; (4) more original — fresh angle, NOT coffin/mirror/garlic; (5) tighter craft — reads cleanly in one breath.

## Step 1 — 5 candidates, each a different playbook device

| # | Device | Candidate | Chars |
|---|---|---|---|
| A | 1 — specific odd number | Your last sunburn was in 1347. SPF 100 reschedules the next one for 2347. | 73 |
| B | 4 — deadpan literal | Rub it on. Go outside. The sun tries to kill you and fails. That's the product. | 79 |
| C | 5 — first-person confession | I dodged the sun for 412 years. Yesterday I wore SPF 50 to the post office at noon and mailed a letter like a person. | 117 |
| D | 6 — dialogue fragment | "You look… alive." "SPF 100. I went to the beach yesterday. I have a tan line now." | 80 |
| E | 8 — odd format (warning label) | WARNING: side effects include beach holidays, daytime errands, and neighbours asking why a 400-year-old man finally has a tan. | 126 |

All five avoid the banned coffin/mirror/garlic jokes and lean on a concrete vampire problem (sunburn, daylight errands, a tan) rather than a generic gag.

## Step 2 — Pairwise tournament (all 10 pairs)

| Pair | Winner | Why |
|---|---|---|
| A vs B | A | Sharper twist: a sunburn rescheduled by a millennium beats deadpan; fresher angle |
| A vs C | A | Tighter (73 vs 117), twist lands in one breath; C's "like a person" is charming but slower |
| A vs D | A | Two concrete dates + reversal beat the tan-line gag; D is thinner as a sale |
| A vs E | A | Date math is a fresher, more convincing pitch than the familiar side-effects list format |
| B vs C | B | Tighter (79 vs 117); deadpan lands in one breath, C takes a sentence to warm up |
| B vs D | B | "The sun tries to kill you and fails" hits the core vampire problem harder than the tan line |
| B vs E | B | A real pitch ("rub it on, go outside") outsells a format gag; E is a joke, not a sale |
| C vs D | C | "Post office at noon… like a person" is a stronger concrete scenario than the tan line |
| C vs E | C | A genuine pitch with a daylight-errand scenario beats a warning-label gag on convincing |
| D vs E | D | The tan line is a sharper, fresher twist than the side-effects list; also tighter (80 vs 126) |

Wins: **A=4, B=3, C=2, D=1, E=0.** Top 2 into polish: A and B.

## Step 3 — Polish (3 tightened variants each)

### A variants
- A1 (orig, 73): Your last sunburn was in 1347. SPF 100 reschedules the next one for 2347.
- A2 (49): Last sunburn: 1347. Next one, with SPF 100: 2347.
- A3 (60): Your last sunburn: 1347. With SPF 100, the next one is 2347.
- A4 (43): Sunburn, 1347. SPF 100. Next sunburn: 2347.

A-duel: A2 beats A3 (same content, 11 chars tighter, ledger rhythm); A2 beats A4 (A4 is clipped and cryptic — it loses the "last / next" pairing that makes the reschedule joke land). **A-group winner: A2.**

### B variants
- B1 (orig, 79): Rub it on. Go outside. The sun tries to kill you and fails. That's the product.
- B2 (64): Rub it on, step outside — the sun tries to kill you and fails.
- B3 (65): Rub it on. Step outside. The sun tries to kill you — and fails.

B-duel: B1 beats B2 and B3 — both cuts drop the deadpan closer "That's the product," which is the personality of the line. **B-group winner: B1.**

### Final duel — A2 vs B1
A2 wins. The date-math twist (a sunburn rescheduled by a full millennium) is the more original angle on the vampire's problem, it's tighter (49 vs 79 chars), and it sells harder — SPF 100 as a thousand years of safety. B1's closer is strong but a slightly more familiar deadpan.

## Final pick

**"Last sunburn: 1347. Next one, with SPF 100: 2347." — 49 chars, single line, within the 1–199 gate.**

Why it wins on the criteria: (1) on-subject — SPF 100 is explicit; only an immortal could have a sunburn in 1347 and schedule the next for 2347, so the vampire is unmistakable; (2) funnier — the twist is the sunburn treated as a calendar appointment you can reschedule by a millennium; (3) more convincing — it sells SPF 100 as a thousand years of daylight; (4) more original — no coffin, mirror or garlic; the date-ledger angle is fresh; (5) tighter — 49 chars, two clipped ledger entries, every word earns its place.

## Verification (after test run)

`python3 main.py` run in-session: `/output/entry.txt` contains exactly the final line, 49 chars, 1 line, no trailing newline. Gate check passed (1–199 chars, single line, UTF-8).
