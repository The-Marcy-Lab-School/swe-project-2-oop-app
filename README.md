# Mod 2 Project, Scoped to Four Hours

Working document. Not fellow-facing. The five-day project on `main` is unchanged until we agree to scoped down project.

**Why.** Four hours in person, written alone, tells us what a fellow can do
without help, and rehearses the shape of a take-home interview.

**What is on this branch.** `README.md` is this plan, and **`starter/` is the
entire four-hour project** — everything a fellow receives, including their own
`PROJECT.md`, `README.md`, `RUBRIC.md` and `docs/DESIGN.md`. Those two things are
all that is here.

**Nothing instructor-only lives in this repo.** It is public and fellows clone
it, so the reference checker is kept with the gradebook instead — see
**Grading** below.

The five-day project's files are deliberately **not** here. They were inherited
from `main` when the branch was cut, which made the branch look unchanged when
you opened it — the root `PROJECT.md` was still the five-day brief. They are
removed. `main` still has every one of them and is untouched.

## Decided

| | Decision |
| --- | --- |
| Paths | **One**, not two. The requirements are handed over as fact for one path. |
| Domain | **The Homework Hub**, an after-school volunteer program. Checked: not used by the case study (venue tickets), the Mod 2 assignments, or the existing assessment exhibits. |
| Higher-order functions | **Not required.** Agreed with Ben from v1 of Mod2 that advanced functions and the fundamentals are enough. A forgotten parenthesis in `@requires_status("paid")` raises nothing, prints nothing, does nothing — a twenty-minute silent hole in a timed sitting. They reappear as the second **If you finish early** item, where nothing depends on getting them right. |
| `REFLECTIONS.md` and the share-out | **Dropped.** Reflection on the project is assessed separately. |
| Marks | **32 points, section by section.** `DESIGN.md` section 5 and `README.md` are worth **2** each — at 1 point apiece a fellow under time pressure correctly skips them, and skipping them loses the thing we wanted them for. |
| Rubrics | **One, and fellows can see it.** `starter/RUBRIC.md` is the whole of it. There is no second instructor version — marking nothing a fellow was not told about is the point. Grading guidance lives in **Grading** below, in this document, which is not fellow-facing and comes out before any merge. |
| Worked `@property` | **Provided** on `Volunteer`. Syntax recall is noise in four hours. Fellows still write their own on `Session`. |
| `DESIGN.md` and the UML | **No longer written from scratch, but still updated.** Sections 1–4 are given: the requirements as a product developer wrote them up, with the diagram as expected. **Section 5 is theirs**, filled in at the end — they **update the given diagram to match the code they actually wrote** rather than drawing a new one, say why each thing changed, and name one thing about the design they would change. Three parts only, so nothing in it repeats `README.md`. Authoring a design document costs forty-five minutes and grades slowly; correcting one costs fifteen and cannot be faked without having built the thing. |

## What fellows build in four hours

One path. Four classes.

| | Class | What they do |
| --- | --- | --- |
| 1 | The entity superclass and **two subclasses** | **Write from nothing.** `super().__init__()`, one attribute of its own per subclass, and two methods each subclass answers differently. |
| 2 | The **intermediary** | **Write from nothing.** Holds both entities plus a status. Three transitions, each refusing an invalid move with a message instead of performing it. |
| 3 | The **coordinator** | **Finish four methods started for them.** Two reports, a return, and the action with both refusals. |
| 4 | `Volunteer` | **Nothing — it is already written and they do not touch it.** It is in the starter for two reasons: the program needs volunteers to exist before anything else works, and it is the one place a fellow can read a finished validating `@property` before writing their own on `Session`. |

Plus **two pytest tests**, and **one validating `@property` they write
themselves**.

There are two properties in this project and it is worth being clear about which
is which. `Volunteer`'s is **given** — a weekly hour limit that refuses a
negative number, a numeric bound. `Session`'s is **theirs** — refusing to staff a
session that already has a volunteer, a state check. Same syntax, different kind
of rule, so a fellow can copy the shape from the given one and still has to work
out the logic of their own.

### The Time Allotment (4.5 hours with 0.5 hours for opening up project, getting directions, etc.)

**Thirty minutes is not build
time** — late arrivals, cloning, the virtual environment, one green `pytest`.

| Minutes | Elapsed | Work |
| --- | --- | --- |
| 15 | 0:15 | Read `docs/DESIGN.md` sections 1–4, trace one action through the given code |
| 50 | 1:05 | The superclass and two subclasses |
| 25 | 1:30 | The validating `@property` |
| 50 | 2:20 | The intermediary: status and three refusing transitions |
| 50 | 3:10 | Four coordinator methods |
| 25 | 3:35 | Two pytest tests |
| 15 | 3:50 | Fill in `docs/DESIGN.md` section 5, commit, submit |
| 10 | 4:00 | Buffer |


**The budget goes in the code.** Each file they write opens with its own box, so
a fellow knows they are behind without asking:

```py
# ============================================================
#  SECTION 3 of 5  —  about 50 minutes
#
#  If you pass 60 minutes here, copy reference/placement.py
#  in and move on. Three of the four Program methods need
#  this, so do not leave it empty. Note in README.md that
#  you used it.
# ============================================================
```

## What we give them, and why

**Fellows are assessed here on the most crucial applied objectives** — the ones
that are invisible unless they write the code themselves. Those are the only
things left unwritten. Everything else is written for them. The conceptual
objectives are assessed separately, outside the build, so nothing in these four
hours needs to reach for them.

Every file is in one of three states, and the words are chosen to need no
explaining:

- **Given** — written for them, not to be edited.
- **Started** — the method names and a description of each are there; they write
  the bodies.
- **Theirs** — they write the whole file.

*Filenames follow the recommended domain and change if the domain does.*

| File | State | Why |
| --- | --- | --- |
| `docs/DESIGN.md` | **Given in part** | Sections 1–4 are written for them: the stakeholder's problem in their own words, the feature requests a product developer translated it into, every rule as a number, and the class diagram as expected. **Section 5 is theirs, filled in at the end** — **5a** the updated diagram, **5b** why each thing changed, **5c** one thing about the design they would change. Nothing in it repeats `README.md`. In a four-hour build this document is load-bearing: one ambiguity in it costs a fellow twenty minutes they cannot get back. |
| `src/cli.py` | **Given** | The whole menu loop and every `input()` validation. Mod 1 organization, not Mod 2: forty-five minutes that prove nothing about OOP. |
| `src/seed.py` | **Given** | Starting data. A program with no data looks broken, and "is it me or is it empty" burns the orientation window. |
| `src/volunteer.py` | **Given** | **The worked example** — a non-public attribute behind a validating `@property` that raises `ValueError`, plus a `__repr__`. |
| `pytest.ini` | **Given** | `pythonpath = src`. Verified: without it a test importing from `src/` dies at collection with `ModuleNotFoundError`, which is unrecoverable in a timed sitting. |
| `tests/test_example.py` | **Given** | Two passing tests against `Volunteer`, using `pytest.raises`. They touch nothing a fellow writes, so they pass at minute 0 and still pass at minute 240 — see **The given tests must never break** below. |
| `reference/placement.py` | **Given**, for use only if stuck | The one reference file. See **The dependency problem** below. |
| `src/session.py` | **Theirs** | The superclass and two subclasses. |
| `src/placement.py` | **Started** | The status values are given as a list at the top; each transition has its name and a description of what it must refuse. |
| `src/program.py` | **Started** | Two methods written, four left to write. |
| `tests/test_program.py` | **Started** | Two test functions, named, each with a description of what it must prove, each ending in `pytest.skip(...)` so the suite stays green until they write it. |

**What a "Started" file actually looks like.** Each unwritten method has its name,
its parameters, a short description of what it must do and what it must refuse,
and one line that raises an error saying it has not been written yet:

```py
def check_out(self, volunteer, session):
    """Place a volunteer on a session.

    Refuse if the session is already staffed.
    Refuse if the volunteer is at their weekly-hours limit.
    Return the new Placement if it worked, or None if it was refused.
    """
    raise NotImplementedError("Write this method.")
```

**Why not just an empty file?** The description sits where the fellow is
working, so they are not flipping between two documents. And the raised error
makes an unattempted method **loud** — an empty function returns `None`, which
can pass a weak test and hide that nothing was written.

**Why the worked `@property` is given.** Remembering whether it is
`@limit.setter` or `@setter.limit` is not what we are measuring, and a fellow can
lose twenty-five minutes to that typo. They still write their own: the given rule
is a numeric bound, the one they write is a state check — so copying the syntax
works and copying the logic does not.

**`README.md`** asks five short questions worth 2 points: how to run it, what
works and what does not, whether they used the reference, what order they built
in and whether they changed their mind, and the hardest part and how they worked
it out. The last two are the only record of *how* a fellow worked rather than
what they produced, which a finished repo cannot show. The design reflection
stays in `docs/DESIGN.md` section 5, next to the diagram it corrects.

### The given tests must never break

Anything we ship green has to stay green for all four hours, or a fellow spends
twenty minutes debugging our code instead of theirs. Two rules make that true.

**The given tests only touch `Volunteer`**, which is Given and never edited. They
cannot be affected by anything a fellow writes, adds, or breaks.

**The Started tests end in `pytest.skip()`, not `NotImplementedError`.** A skip
keeps the suite green and still shows up in the output as work remaining. An
unwritten test that *fails* would mean `pytest` is red from minute one, which
destroys the only signal a fellow has that their own code is working. An empty
test body is worse again — it passes, and tells them nothing.

### If you finish early

Not graded, and nothing below is worth starting unless everything above is done.

1. **Add a menu command.** `src/cli.py` is given and working; add one option to
   it that calls a method you wrote, and validate its input the way the others do.
2. **Write a decorator.** Replace the repeated status check at the top of the
   three transition methods with one decorator that refuses from the wrong status.
   This is the one place decorators appear in the scoped project, and it is
   deliberately optional.
3. **Propose a sixth feature.** The director asked for five; write up a sixth
   they did not ask for but would want, in the style of `docs/DESIGN.md`
   section 2, and show where it would sit in the diagram. Updating the diagram
   is no longer an extra — it is 5a.

## The dependency problem

"Move on" is useless advice if the next section cannot be built without this
one, and the coordinator is downstream of everything:

```
  the subclasses ──────┐
  the @property ───────┼──→  the coordinator's four methods
  the intermediary ────┘
```

A fellow stuck at minute 60 was locked out of three hours. Three fixes.

### 1. One `reference/` file, for the only section that blocks the rest

`Placement` is the sole load-bearing section. Counting what each section actually
blocks among the coordinator's four methods:

| Section | Blocks | Reference? |
| --- | --- | --- |
| The subclasses | the session report, and the hours half of `place` | no |
| The validating `@property` | the "already staffed" refusal inside `place` | no |
| **The intermediary** | **the missed report, `settle`, and `place` — three of four** | **yes** |
| The coordinator | nothing | no |
| The tests | nothing | no |

A fellow who never writes the subclasses still has two working coordinator
methods. A fellow who never writes `Placement` has almost nothing. So there is
**one file, `reference/placement.py`**, and no others.

**What it is.** One finished, working Python file. Nothing imports it and nothing
uses it until a fellow copies its contents into `src/placement.py`.

**How a fellow uses it.** Past that section's sixty minutes: copy it in, answer
`README.md` question 3 saying they used it, carry on. The declaration is in
`README.md` rather than `DESIGN.md` so it sits next to "how do I run it" and is
the first thing a grader reads.

**And we can see it without being told.** `check_reference_use.py`, kept with
the gradebook rather than in this repo, compares a submission against the
reference with comments and docstrings stripped, so deleting the header or
renaming a variable does not hide a copy. Tested: 100% on a verbatim copy, 93.8%
on one with renamed variables and methods, 38.4% on independent work of the same
behavior. The declaration is a courtesy; the script is the record. See
**Grading**.

**What it costs them.** That section scores **zero**, and every other section
scores normally. Taking it at minute 60 and finishing the rest beats burning
three hours on it, which is the correct outcome — noticing you are stuck and
protecting the rest of your time is what a take-home measures.

**Cutting it to one file fixed a problem.** With a second reference for the
subclasses, that file also contained the class the Section 3 `@property` sits on,
so a fellow taking it for the subclasses got the property free. The workaround
was to leave the property out of the reference and explain the omission, which
was confusing and fragile. With `Placement` as the only reference, the property
is on a class that has no reference at all, so there is nothing to omit and
nothing to explain.

### 2. The tests requirement names no class

"Write two tests against any part of the system you have built." A fellow who
only finished the subclasses still earns it in full. Costs nothing, removes a
whole cascade.

### 3. The coordinator's methods are ordered independent-first

The report needing only the subclasses, then the report needing only the
intermediary, then the return, then the action with both refusals last, since it
is the convergence point. A fellow who never reaches it still has three working
methods.

## The domain

**The Homework Hub.** A new scenario, built for this project. It is not used by
the case study, the Mod 2 assignments, the assessment exhibits, or either path of
the five-day project, so nothing a fellow has already seen gives them a head
start on the design.

A volunteer tutoring program running in two community centers and three school
cafeterias, matching volunteers to middle schoolers who asked for help, currently
run on a group chat and a clipboard. Two things keep going wrong: a volunteer is
double-booked and twelve kids sit with no adult, and a volunteer who said yes to
everything burns out in three weeks and drops every student at once.

| Role | The Homework Hub |
| --- | --- |
| Worked example | `Volunteer`, with a weekly-hours limit behind a validating property |
| Superclass, two subclasses | `Session`, with `OneToOne` and `SmallGroup` |
| What they answer differently | `hours_for_volunteer()` and `description()`. A one-to-one is 1 hour and names its student; a group is 2 hours and names its subject and its cap. |
| Intermediary | `Placement` — a volunteer, a session, and a status: `scheduled`, `held`, `missed`, `cancelled` |
| Coordinator | `Program` |
| Refusal 1 | The session is already staffed |
| Refusal 2 | The volunteer is at their weekly-hours limit |

## Objectives and skills kept

Skill numbers are rows of the Mod 2 skills inventory. Requirements renumbered
R1–R6 from the old nine.

### In the build

| Skill | A fellow must be able to… | From | Req | pytest |
| --- | --- | --- | --- | --- |
| 2 | Define a class with `__init__` that stores instance attributes | 2.2 | R1 | yes |
| 3 | Write `__repr__` that returns a useful debugging string | 2.2 | R1 | yes |
| 4 | Create instances and call instance methods on them | 2.2 | R1 | yes |
| 7 | Expose a non-public attribute through `@property` | 2.3 | R2 | yes |
| 8 | Write a setter that rejects an invalid value instead of storing it | 2.3 | R2 | yes |
| 13 | Define a subclass and call `super().__init__()` | 2.4 | R3 | yes |
| 14 | Override a method and extend the parent's version | 2.4 | R3 | yes |
| 17 | Call one shared method across mixed subtypes without checking type | 2.5 | R4 | yes |
| 25 | Guard a state transition so an object refuses to act from the wrong status | 2.8 | R5 | yes |
| 26 | Move relationship data onto an intermediary object | 2.8 | R5 | no |
| 32 | Hold another object as an attribute and reach through it | 2.2 | R5 | yes |
| — | Two pytest tests, one on a raise and one on a refusal | Mod 1 | R6 | n/a |

Eleven of twelve are pytest-visible. That is the point: this instrument measures
what a test can see, and leaves judgment to the part built for judgment.

### Assessed outside the build

Evaluate and Analyze objectives. A fellow shows these by reasoning for three
minutes; building them instead costs forty. They are assessed by the conceptual
questions, which live in Notion.

| Skill | A fellow must be able to… | From |
| --- | --- | --- |
| 1 | Explain what `self` refers to, and why it is a parameter | 2.1 |
| 6 | Decide whether an attribute should be non-public | 2.3 |
| 20 | State a duck-typed contract, and say when it beats an ABC | 2.5 |
| 24 | Identify the coordinator and say what it owns and enforces | 2.8 |
| 27 | Decide whether a reference is one-way or bidirectional, and defend it | 2.7 |
| 28 | Decide which object creates a connection | 2.8 |

### Dropped from assessment here

Skills 9–12, 15, 16, 18, 19 (already *assignment only*); 21–23 and 33
(decorators and higher-order functions); 29 and 30 (UML and spec writing).

## What is built

Everything a fellow receives is in `starter/`. Everything in it was run before
being committed: `pytest` gives **2 passed, 2 skipped** on a fresh clone, and
`python src/cli.py` opens the menu and lists volunteers with nothing written yet.

| | |
| --- | --- |
| `starter/PROJECT.md` | The brief. Setup, the first fifteen minutes, the five sections in order, what not to edit, what to hand in, extra credit, common mistakes. |
| `starter/RUBRIC.md` | **32 points, fellow-facing.** They delete it before submitting. |
| `starter/README.md` | Five questions, worth 2 points: how to run it, what works and what does not, whether they used the reference, what order they built in and whether they changed their mind, and the hardest part and how they worked it out. |
| `starter/docs/DESIGN.md` | Sections 1–4 given. Section 5 is theirs and is three parts, chosen not to repeat `README.md`: **5a** the updated diagram, **5b** why each change, **5c** one thing about the design they would change. |
| `starter/src/` | `volunteer.py`, `cli.py`, `seed.py` given · `session.py` theirs · `placement.py`, `program.py` started |
| `starter/tests/` | `test_example.py` given and green · `test_program.py` two skips |
| `starter/reference/placement.py` | The one reference file. |

**The 32 points.** Section 1 (the subclasses) 7 · Section 2 (the property) 5 ·
Section 3 (the intermediary) 6 · Section 4 (the coordinator) 7 · Section 5
(tests) 3 · `DESIGN.md` section 5 **2** · `README.md` **2** · Craft −1 to −3.

Each section is marked on its own, so nothing is withheld because something else
is unfinished. Three finished sections beat five half-finished ones, which is the
behavior the time boxes are trying to produce.

**It was built and completed end to end before being committed**, so the starter
is known to be finishable and the API is known to be consistent. The checks that
matter: both refusals fire and leave nothing behind, the session report runs over
mixed subtypes with no type check, a refused placement costs the volunteer no
hours, and **the two given tests still pass with a full solution in place**.

## Grading

Fellows are marked only against `starter/RUBRIC.md`, which they can read from
minute one. This section is how to apply it, not a second rubric.

**Grading tests are the instruction team's to write.** There are deliberately
none here. The two test files in `starter/tests/` are the fellow's — one given
and green, one for them to write — and anything that checks their work against
the rubric belongs with the gradebook, not in a repo they clone. A fellow who
could read the grading suite would have a checklist of exactly what the marker
looks for, which is a different assessment from this one.

### Do these three before reading any code

Two minutes per submission, and they tell you where to look.

**1. Does it run from a fresh clone?**

```
git clone <their repo> && cd <repo>
python3 -m venv .venv && source .venv/bin/activate && pip install pytest
pytest && python src/cli.py
```

`tests/test_example.py` covers `volunteer.py`, which fellows do not edit. **If
those two tests fail, suspect their environment, not their code** — do not take
Section 5's point for it.

**2. Check the reference.**

```
python check_reference_use.py <their repo>
```

`check_reference_use.py` is **kept with the gradebook, not in this repo.** Two
reasons: fellows clone this repo, and a fellow who can read the checker can see
that editing past roughly 80% similarity stops it flagging — publishing it turns
a check into a target. It also simply is not their tool.

It compares `src/placement.py` against `reference/placement.py` with comments and
docstrings stripped, so deleting the header or renaming a variable does not hide
a copy. Calibrated against three test submissions:

| Score | Means |
| --- | --- |
| 100% | Identical. Section 3 scores 0. |
| 93%+ | The reference with cosmetic edits. Section 3 scores 0. |
| 80–93% | Read both side by side before deciding. |
| under 50% | Their own work, even where the behavior matches. |

Run it **before** reading `README.md` question 3, then compare the two. The
first `README.md` point is partly for their account matching what you find, so
an accurate Q2 and Q3 earns it and overclaiming does not. A fellow who used the
reference and said so and one who used it and did not **both lose Section 3** —
only the second has a professionalism problem worth a conversation.

**3. Read `docs/DESIGN.md` section 5 and `README.md`.** Put 5a's diagram next to
section 4's and read the delta; it is the fastest honest summary of what they
built. 5c says what they think is wrong with the design, and `README.md`
question 2 says where to stop looking.

### Four discriminators

**Sections are independent.** Nothing is withheld because something else is
unfinished. Sections 1, 3 and 4 working with no tests is 20 of 32, and that is a
real pass.

**Section 2, the 3 points.** The discriminator is *leaves the first one in
place*. A setter that raises but has already overwritten the attribute gets 1 of
3 — it is the exact mistake the Mod 2 assignments drilled, and the given
`Volunteer` shows the correct order.

**Section 4, `session_report`.** One `isinstance()` or `type()` in that loop
takes both points even if the output is perfect. Making the check unnecessary
was the whole point of Section 1.

**Section 4, `place`, the 3 points.** Both refusals must change nothing. The
common partial failure is adding the hours before checking whether the session
was free, so a refused placement still costs the volunteer hours. Check
`hours_committed` after a refusal.

### What is diagnostic rather than scored

`DESIGN.md` section 5 and `README.md` 4–5 are 3 points between them, but they
are the most useful part of the submission: the diagram delta, the design
criticism in 5c, and how a fellow actually worked show how they turned a written
requirement into classes under time pressure, which a four-hour code sample
cannot show on its own. Read them even when the code is obviously strong or
obviously weak.

**The answer to watch for in 5c.** The design has a real hole in it, left there
on purpose: cancelling a placement does not free the session or return the
volunteer's hours, so a cancelled session stays staffed forever. `DESIGN.md`
section 2 now says this is out of scope, so a fellow who implements an undo has
misread the brief rather than improved it — do not reward it, and do not
penalize it beyond the time they lost. But a fellow who names it in **5c** has found the sharpest criticism available
of the design they were handed, which is exactly what that question asks for.
Treat it as the model answer.

Mark `README.md` 4 and 5 on whether the answer is **specific**, not on whether
the fellow worked the way you would have. "I built Section 4's reports before
`place()` because they only needed Placement" is full marks. "It was hard but I
figured it out" is not.

## The template problem

Fellows get this by clicking **"Use this template"**, not by cloning. That makes
the repo's root the thing they receive, and right now the root holds this plan.

**A template copy made today would hand every fellow this document** — the
grading order, the reference-checker calibration, the marking discriminators,
the reasoning about what we decided not to assess. `starter/` exists so the two
could sit side by side while we worked, and that was the right call for drafting,
but it cannot ship.

Three ways out:

| Option | What happens |
| --- | --- |
| **A separate repo** — `swe-project-2-four-hour-app` | `starter/`'s contents become its root. This plan stays here as a working branch and never merges. Fellows template from the new repo. **My recommendation:** the five-day and four-hour projects are different assessments, and one template cannot be both. |
| **Replace this repo's `main`** | `starter/` is promoted to the root and the five-day project is gone from `main`. Only right if the five-day version is being retired. |
| **Keep one repo, move the plan** | The plan goes to Notion or a private repo, `starter/` is promoted to the root. Works, but then `main` is the four-hour project and the five-day one only exists in history. |

All three need the same mechanical step: **`starter/`'s contents move to the
repository root**, so a fellow's copy opens on `PROJECT.md` and `src/`, with no
instructor material anywhere in it.

Nothing is blocked on this — the project is finished and verified where it
stands. But it has to be settled before any fellow is pointed at a template.

## Still open

- This whole document, including **Grading**, comes out of `README.md` before
  any merge to `main`. After that, `starter/` is everything in the repo and
  everything a fellow sees.
- Whether the reference folder is announced at the sixty-minute mark, written
  into the brief from the start, or handed out on request. The brief currently
  takes the second option. The reference checker makes the record independent
  of what a fellow declares, so this is a question about how to tell them rather
  than about how we find out.
