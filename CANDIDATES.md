# Candidates — Funniest One-Line Review of Being Human Wins

Gate: `/output/entry.txt` is UTF-8, 1–180 characters, not only white space.
Judge brief, in order: (1) squarely a product review of being human with a
star rating; (2) funnier on first read; (3) single sentence, ≤25 words,
closes with a 1–5 star rating that is part of the joke; (4) fresh, specific
angle on everyday human life; (5) no padding. Length for its own sake does
not count.

All twelve candidates below were written fresh for this rebuild, then
measured (characters / words) and judged strictly in the published order.

| # | Chars | Words | Candidate |
|---|------:|------:|-----------|
| 1 | 160 | 24 | Slept wrong, woke neck-wrecked, bit my own cheek twice at lunch, forgot why I entered the kitchen, sneezed mid-sentence—three stars deducted for betrayal: ★★☆☆☆ |
| 2 | 142 | 24 | Stubbed my pinky toe, burned my tongue on tea, hiccupped through a silent meeting, forgot my own password—both stars are for the thumbs: ★★☆☆☆ |
| 3 | 140 | 25 | My knee cracks on stairs, my back filed a complaint over one sock, my brain loops a single lyric for hours—support calls this 'aging': ★★☆☆☆ |
| 4 | 137 | 22 | Woke at 3am with a calf cramp, limped to the bathroom, stubbed the other foot, then lay awake rehearsing tomorrow's embarrassments: ★☆☆☆☆ |
| 5 | 128 | 23 | The itch sat exactly where neither hand reaches, the sneeze vanished at the last second, and my foot fell asleep under me: ★★☆☆☆ |
| 6 | 137 | 23 | Brain-freeze from one sip, a word stuck on my tongue all afternoon, phantom phone buzzes in an empty pocket—hardware needs a patch: ★★☆☆☆ |
| 7 | 145 | 21 | Chapped lips, one heroic hangnail, eyes watering at a mild breeze, stomach growling through the quietest room available—no quality control: ★☆☆☆☆ |
| 8 | 127 | 20 | Swallowed water wrong, coughed like a haunted accordion, hiccupped through my own apology, then bit the same cheek again: ★★☆☆☆ |
| 9 | 135 | 20 | Forgot a name mid-introduction, waved back at someone waving behind me, pushed a door marked pull—social software keeps crashing: ★★☆☆☆ |
| 10 | 126 | 19 | Allergies turned my eyes into sprinklers, sunlight made me sneeze twice, and goosebumps arrived for a two-degree breeze: ★★★☆☆ |
| 11 | 120 | 21 | My shoulder clicks, my jaw clicks louder, and standing up now comes with sound effects and a brief loading screen: ★★☆☆☆ |
| 12 | 126 | 22 | Bit my cheek, burned my tongue, stubbed my toe, forgot the kitchen mission—this body is four bugs wearing a trench coat: ★★☆☆☆ |

## Strict judging, in published criteria order

**Criterion 1 — squarely a product review with a rating.** Candidates
5, 10 and 11 are complaint lists with stars stapled on; nothing in them
speaks review. 4 and 8 are scenes with a rating appended. The rest carry
review voice: deductions (1), stars awarded to a feature (2), support
deflection (3), a patch request (6), quality control (7), crashing
software (9), shipped bugs (12). The stapled-on group loses here.

**Criterion 2 — funnier on first read.** 12's trench-coat punch lands
fast, but its list is compressed shorthand. 8's haunted accordion is the
best single image, yet its rating does no work. 1 escalates through one
recognisable day — bad sleep, self-bitten cheek *twice*, the blank
kitchen arrival, the public sneeze — and each beat is a fresh betrayal
rather than a restatement. 2 is close behind, though the password beat
leaves the body behind. 3, 6, 7 and 9 are solid but thinner per beat.

**Criterion 3 — one sentence, ≤25 words, rating part of the joke.**
All twelve comply on length and sentence count. Integration separates
them: 1's "three stars deducted for betrayal" prices the whole list and
explains exactly why two stars survive; 2's thumbs do the same job.
12's bugs and 9's crashing are funny but do not explain the two stars.

**Criterion 4 — fresh, specific angle.** 1 is the most specific: slept
wrong, cheek twice at lunch, kitchen amnesia, mid-sentence sneeze are
concrete scenes, not generic "life is hard" material. 2's pinky toe and
silent-meeting hiccups are nearly as specific.

**Criterion 5 — economy.** 12 is tightest, but it buys brevity by
dropping the scene detail that wins criteria 2 and 4. 1 spends its
24 words on five betrayals plus the rating logic, with no filler word;
at 160 of 180 characters it uses the gate without padding.

## Winner

Candidate 1, unchanged in substance after revision (see below):

> Slept wrong, woke neck-wrecked, bit my own cheek twice at lunch, forgot why I entered the kitchen, sneezed mid-sentence—three stars deducted for betrayal: ★★☆☆☆

160 characters, 24 words, one sentence, closes with the two-star rating
the joke itself deducts down to.

## Revision after first test

The first tested version read "woke wrecked-necked" and ended
"★★☆☆☆." — the clunky compound slowed the first beat, and the full stop
after the stars meant the line closed on punctuation, not the rating.
Revised to "woke neck-wrecked" and a bare closing "★★☆☆☆", and the
validator was tightened to require the rating at the very end of the
line. The output file is also chmodded 0644 before the atomic rename so
any grader user can read it back.
