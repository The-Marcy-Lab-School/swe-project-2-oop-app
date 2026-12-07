# Instructor rubric — The Homework Hub, four-hour sitting

**Not fellow-facing.** Fellows get `starter/RUBRIC.md`, which is the same 30
points without this page's grading order or the reference check.

## Grade in this order

Reading code first is how you lose an afternoon. Do these three first; they take
two minutes per submission and they tell you where to look.

**1. Does it run from a fresh clone?**

```
git clone <their repo> && cd <repo>
python3 -m venv .venv && source .venv/bin/activate && pip install pytest
pytest && python src/cli.py
```

`tests/test_example.py` covers `volunteer.py`, which fellows do not edit. **If
those two tests fail, suspect their environment, not their code**, and do not
take points for it under Section 5.

**2. Check the reference.**

```
python scripts/check_reference_use.py <their repo>
```

It compares `src/placement.py` against `reference/placement.py` with comments and
docstrings stripped, so deleting the header or renaming a variable does not hide
a copy. Calibration from testing:

| Score | Means |
| --- | --- |
| 100% | Identical. Section 3 scores 0. |
| 93%+ | The reference with cosmetic edits. Section 3 scores 0. |
| 80–93% | Read both side by side before deciding. |
| under 50% | Their own work, even where the behavior matches. |

**`README.md` question 3 is the cross-check.** Run the script before reading
their answer, then compare. The first `README.md` point is partly for their
account of what works matching what you find, so a fellow whose Q2 and Q3 are
accurate earns it and one who overclaims does not.

**This does not depend on the fellow declaring it.** `README.md` question 2 asks
them to, and answering honestly costs them nothing beyond the same 6 points — but
the script is the record. A fellow who used it and said so and a fellow who used
it and did not both lose Section 3; only the second has a professionalism problem
worth a conversation.

**3. Read `docs/DESIGN.md` section 5 and `README.md`.** Put 5a's diagram next to
section 4's and read the delta — that is the fastest honest summary of what they
built that exists. 5d tells you what they think is wrong with the design, and 5e
tells you where to stop looking.

## The 32 points

Identical to `starter/RUBRIC.md`. Section 1 — 7 · Section 2 — 5 · Section 3 — 6 ·
Section 4 — 7 · Section 5 (tests) — 3 · `DESIGN.md` section 5 — 2 ·
`README.md` — 2 · Craft — −1 to −3.

## Marking notes

**Sections are independent.** No section is withheld because another is
unfinished. A fellow with Sections 1, 3 and 4 working and no tests scores 20 of
30, and that is a real pass.

**Section 2, the 3 points.** The discriminator is *leaves the first one in
place*. A setter that raises but has already overwritten the attribute gets 1 of
3 — it is the exact mistake the Mod 2 assignments drilled, and the given
`Volunteer` shows the correct order.

**Section 4, `session_report`.** One `isinstance()` or `type()` in that loop
takes both points even if the output is perfect. The whole point of Section 1 was
to make the check unnecessary.

**Section 4, `place`, the 3 points.** Both refusals must change nothing. The
common partial failure is adding the hours before checking whether the session
was free, so a refused placement still costs the volunteer hours. Check
`hours_committed` after a refusal.

**`DESIGN.md` section 5, the diagram.** Mark 5a on whether the diagram matches
*their* code, not on whether it matches ours. A fellow who built something
different from section 4 and drew it accurately gets the point; a fellow who
copied section 4 back unchanged while their code plainly differs does not. An
honest "nothing changed, and here is why" gets it.

**`README.md` questions 4 and 5, the second point.** Mark it on whether the
answer is specific, not on whether the fellow worked the way we would have. "I
built Section 4's reports before `place()` because they only needed Placement" is
full marks. "It was hard but I figured it out" is not.

**What is diagnostic rather than scored.** Section 5 and `README.md` 4–5 are
worth 3 points between them, but they are the most useful part of the
submission: the diagram delta, 5c, and how they actually worked show how a
fellow turned a written requirement into classes under time pressure, which is
the thing a four-hour code sample cannot show on its own. Read them even when
the code is obviously strong or obviously weak.
