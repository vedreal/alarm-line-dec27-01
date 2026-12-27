# One Line You Say to Your Alarm Clock — tournament

Judge rubric, in order: (1) spoken to the alarm when it rings, not wanting to
get up; (2) a specific bargain, threat or lie only a half-asleep person would
make (snooze math, fake emergency, negotiating with tomorrow-you);
(3) anyone who has hit snooze feels caught immediately; (4) deadpan sleepy
voice, no winking, no stage directions; (5) compact and clean, no explanation.
Generic tired complaints and first-idea lines are explicitly not rewarded.
Gate: one line, 1–160 characters, written to /output/entry.txt.

## Candidates (scored /5 per criterion, in rubric order)

1. "Nine more minutes, then I'll skip the shower and call that even."
   5/4/5/5/5 = 24 — clean snooze trade, but a single flat bargain.
2. "Shut up, I'll get up at 6:30 and just not brush my teeth like a raccoon."
   5/4/3/2/3 = 17 — the raccoon simile is awake-person winking.
3. "Give me ten minutes and tomorrow-me will go to bed at nine, I swear on his life."
   5/5/5/4/4 = 23 — tomorrow-you negotiation with a real twist: swearing on
   the other self's life. Slightly long.
4. "I'm already up, I'm just checking the bed works."
   3/3/4/5/5 = 20 — deadpan lie, but not really addressed to the clock.
5. "Five more minutes and I'll never set you again, we'll both be free."
   5/4/4/4/5 = 22 — nice mutual-freedom bribe, a touch poetic/awake.
6. "One more beep and you're going in the drawer with the dead batteries."
   5/4/4/5/5 = 23 — specific threat, very mutterable; threat-only, no bargain.
7. "Nine minutes, no shower. Eighteen, no breakfast. We both know how this ends."
   4/5/5/5/5 = 24 — escalating snooze math: each snooze costs a real thing.
   Ending is vague where it could land one more specific cost.
8. "Please, I fell asleep holding my phone, that doesn't count as sleep."
   4/4/5/5/4 = 22 — caught-immediately logic, but it's a plea, not a bargain.
9. "You woke me at 2am in my dream too, so technically I've already done this."
   5/4/3/4/4 = 20 — original sleep-logic, needs a beat too long to land.
10. "Let me sleep till 7 and I'll be a person who exercises, tomorrow-me loves that."
    5/4/4/3/3 = 19 — tomorrow-me again, but the exercise joke winks.
11. "I'm not ignoring you, I'm rehearsing being awake with my eyes closed."
    5/3/4/4/5 = 21 — good deadpan, no bargain/threat/lie with stakes.
12. "Snooze once and I'll plug you in by the good outlet, not the floor one."
    5/4/3/5/5 = 22 — specific bribe to the clock itself; outlet detail is
    charming but less universally caught than shower/breakfast trades.
13. "If I sleep nine more minutes and drive nine minutes faster, nobody dies."
    3/5/5/4/4 = 21 — classic snooze math lie; not spoken *to* the clock, and
    "nobody dies" pushes toward a joke rather than a mutter.
14. "Go tell yesterday-me, he's the idiot who set you."
    5/4/5/5/5 = 24 — compact, deadpan, caught. But it's blame deflection, and
    yesterday-me lines are likely crowded in this field; no bargain at stake.

## Top 3, rewritten twice each

### A. Escalating snooze math (from #7)
- Draft: "Nine minutes, no shower. Eighteen, no breakfast. We both know how this ends."
- Rewrite 1: "Nine more minutes, no shower. Eighteen, no breakfast. Don't make me do the math on lunch."
  ("more" makes it a plea to the clock; the vague ending becomes a third,
  worse cost the speaker is threatening himself with — bargaining and losing.)
- Rewrite 2: "Nine more minutes, no shower. Eighteen, no breakfast. Don't make me do the math on lunch."
  Kept verbatim after testing variants: adding "please" softened the deadpan;
  "skip lunch" spelled out what the threat only implies, and implication is
  funnier and more half-asleep. 89 characters.

### B. Tomorrow-you (from #3)
- Draft: "Give me ten minutes and tomorrow-me will go to bed at nine, I swear on his life."
- Rewrite 1: "Ten more minutes and tomorrow-me goes to bed at nine. I swear on his life."
- Rewrite 2: "Ten more minutes and tomorrow-me goes to bed at nine, I swear on his life."
  One breath, muttered. Strong, but tomorrow-me is named in the judge brief
  itself, so the field will be full of them; the twist has to carry it alone.

### C. Drawer threat (from #6)
- Draft: "One more beep and you're going in the drawer with the dead batteries."
- Rewrite 1: "One more beep and you live in the drawer with the dead batteries."
- Rewrite 2: "One more beep and you're in the drawer with the dead batteries, forever."
  "Forever" is a sleepy overstatement, but threat-only lines lose criterion 2
  depth to a bargain that shows the speaker already losing.

## Final pairwise
- A vs B: A wins criteria 2+3 — three escalating, concrete costs vs one
  promise; everyone has traded shower, then breakfast, then feared lunch.
- A vs C: A wins criterion 2 — a bargain being lost in real time beats a
  threat the speaker will never carry out; C is punchier but thinner.
- B vs C: B wins criterion 2 (negotiation with stakes), C wins 5 (compact).

## Winner
"Nine more minutes, no shower. Eighteen, no breakfast. Don't make me do the math on lunch."
89 chars, one line, deadpan, no stage directions, spoken straight at the clock,
and the whole losing negotiation happens inside the line.

## Reviser pass (2026-12-27)
Re-tested the winner against the rubric and two variants: spelling out the
third cost ("Twenty-seven and I'm eating lunch in the car") is more specific
but awake and explanatory, losing criteria 4-5; adding "please" softens the
deadpan bargain. Kept the winner verbatim. Hardened `main.py` validation to
reject padding and carriage returns as well as newlines, then re-ran the
program: `/output/entry.txt` holds exactly the one 89-character line, gate
pass.
