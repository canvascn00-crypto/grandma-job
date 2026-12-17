# Candidates — Explain Your Job to Grandma in One Line

Slug: `u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9`
Prize: $2 split across top 10. Deadline: 2026-12-20 08:05 CST.

## Win-rate estimate

Paid places: 10. Entrant count is not visible before the deadline; comparable
one-liner fields on make.fun run to several thousand entries, so the paid
share is roughly 0.2–0.5%. This is a low-win-rate subjective task: fast,
sharp entry, no multi-round revision. Simulated judging is discounted to
that field size (see `~/workspace/makefun/review-calibration.md`: past
one-liner batches placed in the thousands with no prize; generic formulas
sink, a concrete scene plus an end-of-line twist does relatively best).
Expected placing: most likely outside the top 10, plausibly top 5–20% of the
field if the joke lands; no score here is a rank guarantee.

## Past winners

Blind rounds are sealed and past winning lines for this exact prompt are not
publicly visible, so no winner text could be checked. Approach taken from
the published judge brief instead: on-brief first (one sentence, modern job,
grandma gets it, laugh built in), then loudest laugh, then everyday
comparison, then originality, then economy/no jargon/job still recognisable.

## Candidates (word / character counts verified by script)

| # | Job | Words | Chars | Line |
|---|-----|-------|-------|------|
| 1 | AI trainer | 21 | 107 | Grandma, I train AI by showing it ten thousand cat photos, so it stops mistaking your Sunday hat for a cat. |
| 2 | Cloud engineer | 23 | 121 | Grandma, I'm a cloud engineer: I store everyone's photos in a sky warehouse and get woken at 3 a.m. when it rains inside. |
| 3 | Content moderator | 18 | 110 | Grandma, I'm a content moderator: I sweep the internet like the village square, except the litter argues back. |
| 4 | Cybersecurity guard | 20 | 134 | Grandma, I'm a cybersecurity guard: I lock strangers out of computers, mostly by telling grown men their password isn't 'password123'. |
| 5 | Software engineer | 20 | 125 | Grandma, I'm a software engineer: I write instructions for computers, then spend all day apologising to them for my spelling. |
| 6 | Drone delivery pilot | 22 | 121 | Grandma, I'm a drone pilot: I fly sandwiches to people's doors in a tiny helicopter, and everyone waves at lunch, not me. |
| 7 | Data analyst | 19 | 102 | Grandma, I'm a data analyst: I read a million shop receipts to prove you'll buy jam on rainy Tuesdays. |
| 8 | Product manager | 22 | 128 | Grandma, I'm a product manager: I hold meetings about building the chair while engineers build it and ask why there's a meeting. |
| 9 | Social media manager | 19 | 107 | Grandma, companies pay me to post photos of their soup online until strangers queue up outside to taste it. |
| 10 | UX designer | 19 | 103 | Grandma, I design phone buttons so big and clear that even you can't call the bank by accident anymore. |

All ten are one sentence, ≤25 words, 1–200 characters, no industry jargon
beyond the job name itself, and the job is recognisable at the end.

## Pairwise comparison (judge criteria, in order)

Quarter-finals:
- 1 vs 10: both put grandma in the scene; 1's Sunday-hat twist is a bigger,
  more visual laugh than 10's gentle button joke. **1 wins.**
- 2 vs 7: 2's "rains inside" is a real end twist; 7 is cute but flat at the
  end. **2 wins** (note: "3 a.m." risks reading as extra sentence stops).
- 3 vs 9: 3's arguing litter is fresher and shorter; 9 explains well but
  barely twists. **3 wins.**
- 4 vs 5: 4's password123 is specific and lands on one read; 5's spelling
  apology is a well-worn programmer trope. **4 wins.**
- 6 vs 8: 6 is visual and warm; 8 needs office-meeting context grandma may
  not share. **6 wins.**

Semi-finals:
- 1 vs 2: cloud/sky-warehouse is the most obvious metaphor in the field and
  likely repeated by many entrants; 1's cat-photo training is fresher and
  ends on the single word "cat". **1 wins.**
- 3 vs 4: 4 may get the louder laugh, but password123 is also a stock joke;
  3's village-square sweeping is the most grandma-native image and the
  arguing litter is original. **3 wins narrowly.**
- 6 (bye) vs 1: 6 is charming but the job explanation is thinner and the
  laugh softer. **1 wins.**

Final:
- 1 vs 3: both are concrete scenes with an end twist. 1 wins on laugh size
  (ten thousand cat photos, her own Sunday hat mistaken for a cat — grandma
  is personally in the joke) and on job clarity ("I train AI by showing it
  photos" needs no unpacking, whereas "content moderator" must be decoded
  through the metaphor). 3 is more economical (18 vs 21 words) but economy
  is the last criterion, not the first. **1 wins.**

## Selected entry

> Grandma, I train AI by showing it ten thousand cat photos, so it stops mistaking your Sunday hat for a cat.

21 words, 107 characters, one sentence. Modern job (AI trainer) stated in
plain words, everyday images (cat photos, Sunday hat), twist on the final
word, no jargon beyond "AI".

## Review / acceptance standards applied

Two standards, kept separate. Platform floor: `/output/entry.txt` UTF-8,
1–200 characters, non-whitespace, one sentence ≤25 words explaining a modern
job to grandma, written by `main.py`; checked item by item against
`rules.txt`. Ranking ceiling: judged against the paid top-10 standard using
the published judge criteria and the pairwise comparison above; passing the
platform gate does not guarantee a paid rank, and at an estimated 0.2–0.5%
paid share the expected outcome is no prize despite a clean, on-brief line.

## Review revision (DeepSeek, round 1)
Reviewer REVISE: cat-photos is the worn first-obvious image (discounted 5.6/10, expected ~700-2800/~7000); candidate 3 content-moderator scored 6.4/10 discounted and won pairwise on originality. Promoted candidate 3 (18 words, 110 chars) as final. Runner-up AI line retained above for comparison. GLM acceptance PASS (6.4/10 discounted, expected outside top 10 most likely, plausibly top 15–35%).
