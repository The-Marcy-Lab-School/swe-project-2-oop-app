# Rubric — 32 points

**Delete this file before you submit.**

It is here so you know exactly what is being marked. Nothing is marked that is
not on this list.

**Each section is marked on its own.** Nothing is withheld because something
else is unfinished, and there is no penalty for an unfinished section beyond
the points for that section. Three finished sections score better than five
half-finished ones.

---

## Section 1 — `Session`, `OneToOne`, `SmallGroup` — 7 points

| Pts | For |
| --- | --- |
| 2 | `Session.__init__` stores `site`, `day` and `start_hour`, and `__repr__` returns something that identifies which session it is |
| 2 | Both subclasses call `super().__init__()`, and each adds its own attribute — `student_name` on one, `subject` and `capacity` on the other |
| 3 | Both subclasses override `hours_for_volunteer()` and `description()`, and `description()` uses that subclass's own attribute |

## Section 2 — the validating property — 5 points

| Pts | For |
| --- | --- |
| 2 | The volunteer on a session is held in a non-public attribute and reached through a `@property` |
| 3 | Rule **R3**: the setter refuses a second volunteer, says which volunteer already has it, and **leaves the first one in place** |

## Section 3 — `Placement` — 6 points

| Pts | For |
| --- | --- |
| 2 | Holds the volunteer, the session and a non-public status that starts `"scheduled"`, with `status` readable but not assignable |
| 3 | Rule **R7**: all three of `mark_held`, `mark_missed` and `cancel` refuse from any status but `"scheduled"`, say why, and leave the status untouched |
| 1 | `__repr__` names at least the volunteer and the status |

## Section 4 — `Program` — 7 points

| Pts | For |
| --- | --- |
| 2 | `session_report()` returns one line per session naming what it is and who is on it, **with no `isinstance()` and no `type()`** |
| 1 | `missed_report()` returns one line per missed placement, naming its volunteer |
| 1 | `settle()` calls the matching method on the placement and returns what it returned |
| 3 | `place()` enforces **R3** and **R4**, and on a refusal creates no placement, adds no hours, and assigns no volunteer |

## Section 5 — tests — 3 points

| Pts | For |
| --- | --- |
| 2 | Two tests that pass, against code you wrote, one proving a refusal and one proving the refusal changed nothing |
| 1 | The two given tests in `tests/test_example.py` still pass |

## `docs/DESIGN.md` section 5 — 2 points

| Pts | For |
| --- | --- |
| 1 | **5a and 5b**: the diagram is redrawn to match the code you actually wrote, with a reason for each change. An honest "nothing changed" with a reason counts. |
| 1 | **5c, 5d and 5e**: the feature request that was hardest to turn into classes, one thing you would change about the design, and a specific statement of what is unfinished |

## `README.md` — 2 points

| Pts | For |
| --- | --- |
| 1 | **Q1, Q2 and Q3**: it runs from the commands you give, and your account of what works and whether you used the reference matches what we find |
| 1 | **Q4 and Q5**: a real answer about how you worked — an order you changed and why, or a specific problem and what you actually did about it |

## Craft — not a section, applied across the whole thing

| Pts | For |
| --- | --- |
| −1 to −3 | `main` does not run from a fresh clone; dead or commented-out code left behind; a refusal message a user could not understand; names that do not say what they hold |

---

## Things that are not marked

- **How much you finished.** Only what works, section by section.
- **Using `reference/placement.py`.** It costs Section 3's 6 points and nothing
  else. Tell us in `README.md` — the cost is the same either way, and we can see
  it regardless.
- **Style beyond readability.** No marks for clever code. A long obvious method
  beats a short puzzling one.
- **The extra credit list.** It is genuinely extra.
