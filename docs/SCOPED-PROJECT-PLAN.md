# Mod 2 Project, Scoped to Four Hours

Working document for the scoped-down, in-person version of this project. Not
fellow-facing. The five-day project on `main` is unchanged.

**Why the change.** Four hours in person, written alone, tells us what a fellow
can do without help — and rehearses the shape of a take-home interview, which is
what a hiring cycle will actually ask of them.

**Why four hours is not a shortened five days.** Five days measures design
judgment and persistence. Four hours measures whether the core patterns are in
the hands. Those are different instruments, so the cut is not "do less of
everything" — it is "keep only what is invisible unless they write it, and hand
over the rest."

---

## What fellows will build in four hours

One path only: **The Library of Things**. Four classes.

| | Class | What they do with it |
| --- | --- | --- |
| 1 | `Item`, `Book`, `PowerTool` | **Write from nothing.** A superclass and two subclasses. Each subclass calls `super().__init__()`, adds an attribute of its own, and overrides `due_in_days()` and `late_fee_per_day()` so a laptop and a hammer answer differently. One validating `@property`. |
| 2 | `Loan` | **Write from nothing.** The intermediary: holds a member, an item, and a status. Three transitions — checked out, returned, lost — and each one refuses an invalid move with a message rather than performing it. |
| 3 | `Library` | **Complete four stubbed methods.** The coordinator. Checkout with both refusals (item already out, member at their limit), return, the overdue report, and one report that loops over mixed item types calling a shared method with no type checking. |
| 4 | `Member` | **Nothing — provided complete.** It is the worked example. |

Plus **two pytest tests**: one proving a setter raises `ValueError`, one proving
a refused action left the collection unchanged.

### The four hours

The room is booked for four and a half. **Thirty minutes of that is not build
time** — it absorbs late arrivals, cloning, the virtual environment, and one
green `pytest` run. The clock does not start until every machine in the room can
run the starter.

| Minutes | Elapsed | Work |
| --- | --- | --- |
| 15 | 0:15 | Read `SPEC.md`, trace one checkout through the provided code |
| 50 | 1:05 | `Item`, `Book`, `PowerTool` |
| 25 | 1:30 | The validating `@property` |
| 50 | 2:20 | `Loan`: status and three refusing transitions |
| 50 | 3:10 | Four `Library` methods, one of them the polymorphic report |
| 25 | 3:35 | Two pytest tests |
| 10 | 3:45 | `README.md` answers, commit, submit |
| 15 | 4:00 | Buffer |

The first fifteen minutes are not slack. Starting to type before reading the
spec is the most common four-hour failure, and tracing one checkout is also what
surfaces the provided `Member` property as the pattern to copy.

**The budget goes in the code.** Every stub file opens with its own time box, so
a fellow can tell they are behind without asking and without a proctor
interrupting the room:

```py
# ============================================================
#  SECTION 2 of 5  —  budget: 50 minutes  (target: done by 1:05)
#
#  Item, Book, PowerTool.
#  If you are past 1:15, move on to loan.py and come back.
#  A subclass that stores its attributes and returns a wrong
#  number scores more than a perfect class that does not exist.
# ============================================================
```

Three things make that work rather than just add pressure. The budget is paired
with an **elapsed target**, because "50 minutes" means nothing at minute 140. It
names the **abandon point**, which is the instruction fellows most need and least
give themselves. And it says **what to do instead**, so moving on reads as
strategy rather than failure. Triaging a fixed budget across unequal tasks is
the actual skill a take-home measures, and most candidates fail it by sinking two
hours into the first interesting problem.

---

## What we give them

The rule: **provide everything the objectives do not assess, and stub everything
they do.** Anything else is time stolen from the thing being measured.

### Provided complete, not to be edited

| File | Why |
| --- | --- |
| `docs/SPEC.md` | The design, handed over: a text UML diagram, one line per class on what it owns, every relationship with its direction, every business rule as a number. **Replaces `docs/DESIGN.md`.** In a four-hour build the specification is load-bearing, and one ambiguity in it costs a fellow twenty minutes they cannot get back. |
| `src/cli.py` | The whole menu loop and every `input()` validation. This is Mod 1 organization, not Mod 2 — it costs forty-five minutes and proves nothing about OOP. |
| `src/seed.py` | Three members, six items. A program with no data looks broken, and "is it me or is it empty" burns the orientation window. |
| `src/member.py` | **Complete, including a validating `@property` setter that raises `ValueError`.** The worked example. |
| `pytest.ini` | `pythonpath = src`. Verified: without it a test importing from `src/` dies at collection with `ModuleNotFoundError`. That failure in a timed sitting is unrecoverable. |
| `tests/test_example.py` | One passing test using `pytest.raises`. Green on minute one means a later red test is their code, not their setup. |

### Stubbed: signature, docstring, `raise NotImplementedError`

`src/item.py` · `src/loan.py` · four methods of `src/library.py` · two named test
functions in `tests/test_library.py`

Stub-with-docstring is right for three reasons. It makes the spec unambiguous at
the exact place a fellow is working. It matches the shape of a real take-home.
And `NotImplementedError` makes an unattempted method loud, where an empty
function silently returns `None` and passes a weak test.

### Why the worked `@property` is provided

In four hours, decorator syntax recall is noise. A fellow who understands
validation perfectly but cannot remember whether it is `@limit.setter` or
`@setter.limit` loses twenty-five minutes to a syntax error, and the result tells
us nothing we wanted to know.

The risk is mechanical copying. The mitigation is that the rule they must write
is a **different shape**: `Member`'s rule is a numeric bound — a borrowing limit
cannot be negative — and the rule the spec asks them to write on `Item` is a
state check. Copying the syntax works; copying the logic does not.

### `README.md`, scaled down

Four questions, roughly ten lines of answer. Replaces the old `README.md` and
`docs/REFLECTIONS.md` both.

1. How do I run it?
2. Which class owns the rule that refuses a checkout when a member is at their
   limit, and which line performs the refusal?
3. Name one thing you would change about the design you were handed, and why.
4. What is not finished?

Question 2 takes a grader straight to the line that matters. Question 3 is the
only place a fellow can push back on a design they did not choose, and it is
where the sharpest ones will separate themselves. **Question 4 matters most in a
timed assessment** — it gives partial credit somewhere to live, and a fellow who
ran out of time but can say precisely what is missing has demonstrated something
real.

### What is dropped

| Dropped | Reason |
| --- | --- |
| Requirement 7, the higher-order function | The record supports it. Ben on PR #5: an advanced extension of the fundamental topic, and assessing the fundamentals is enough. In a timed sitting a decorator is actively hostile — PR #5 documented that a forgotten parenthesis in `@requires_status("paid")` raises nothing, prints nothing, and does nothing. That is a twenty-minute silent hole. |
| `docs/DESIGN.md` and the UML diagram | Forty-five to sixty minutes, slow to grade, and the easiest deliverable in the module to produce without understanding. The design *reasoning* is assessed directly instead. |
| Writing a specification | Inverted — they receive one. |
| `docs/REFLECTIONS.md` and the five-minute share-out | Replaced by Yoodli. |
| Persistence, `@dataclass`, `@classmethod`, `@staticmethod`, ABCs, `__mro__` | Already Above and Beyond, or already *assignment only*. |
| The second path | See below. |

### One path, not two

The decisive argument is authoring, not grading. In a five-day project the brief
is the deliverable and the fellow's own design absorbs any vagueness in it. Here
the specification is handed over as fact and every stub is written against it, so
two paths means two specifications to get airtight, two sets of stubs, two seed
files, two answer keys — and double the chance that the one with a hole in it is
the one half the room drew.

Path B is also the cleaner of the two by Ben's assessment on PR #6: Path A's
expiry refusal needed a delivery-time rule invented for it, while Path B's
refusals "can be checked from stored data." An item is either on loan or it is
not.

**The cost, stated plainly:** everyone builds the same thing, so copying a
neighbor's screen is easier than with two paths. That is a proctoring problem
rather than a design problem. If it turns out to be a real concern, the cheap fix
is reordering the seed data per fellow so identical output is visible — not a
second path.

---

## Objectives and skills kept

Skill numbers are the rows of the Mod 2 skills inventory. Requirements are
renumbered R1 to R6, from the old nine.

### In the build

| Skill | A fellow must be able to… | From | New req | pytest |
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

Eleven of the twelve are pytest-visible. That is the point of the scoping: this
instrument should measure what a test can see, and leave judgment to the part of
the assessment built for judgment.

### Kept, but assessed by conceptual questions instead of the build

These are Evaluate and Analyze objectives. A fellow demonstrates them by
reasoning for three minutes; making them build it instead costs forty.

| Skill | A fellow must be able to… | From |
| --- | --- | --- |
| 1 | Explain what `self` refers to, and why it is a parameter | 2.1 |
| 6 | Decide whether an attribute should be non-public, using the "would an invalid value break the system" test | 2.3 |
| 20 | State a duck-typed contract, and say when it is preferable to an ABC | 2.5 |
| 24 | Identify the coordinator in a system and say what it owns and enforces | 2.8 |
| 27 | Decide whether a reference is one-way or bidirectional, and defend it | 2.7 |
| 28 | Decide which object is responsible for creating a connection | 2.8 |

### Dropped from assessment here

Skills 9 to 12, 15, 16, 18, 19 (already *assignment only*), 21 to 23 and 33
(decorators and higher-order functions), 29 and 30 (UML and specification
writing).

---

## Internal notes — remove before merging to `main`

### Yoodli has to carry two objectives

Dropping `docs/REFLECTIONS.md` and the share-out removes the only place these
were assessed:

- *Defend every design decision in your system to a reviewer, naming the
  alternative rejected and the reason.*
- *Explain the stakeholder's problem, walk a room through the diagram,
  demonstrate one refusal live.*

Point Yoodli at those directly rather than at a generic reflection prompt. The
version that fits this project, about three minutes: **walk through the design
you were handed, name one decision in it you disagree with and what you would
have done instead, then demonstrate one refusal and say which class enforces
it.**

### The conceptual question bank is deliberately not in this repo

Five categories, three questions each, drawn one per category. The full bank with
grading notes is held outside this repository and should move to Notion rather
than here.

**This repository is public.** A branch on it is world-readable and appears in the
public events feed, so anything committed here is visible to fellows whether or
not the branch is ever merged — and a fellow who knows the five category names in
advance knows most of the shape of each answer. The bank needs a private home.

Open questions for the two of us:

- **Written or spoken?** Spoken through Yoodli gives one artifact per fellow and
  no scheduling problem. Written is easier to compare side by side if the goal is
  ranking a cohort rather than assessing each fellow individually.
- **Where it sits in the day.** Not inside the four hours. The build budget has
  no room for fifteen to twenty minutes of questions, and a fellow answering them
  with code half-written answers badly for reasons unrelated to what they know.
- **Weighting.** Suggested: two points per question, ten total, scored as a
  separate line from the build. It tells us something the build cannot — whether
  a fellow who did not finish still understands the system they were building.
- **The scoring rule is the part worth arguing about.** Every question is scored
  on whether the fellow **names a cost of the option they chose**, not on whether
  they pick the answer we would pick. A correct definition with no tradeoff in it
  scores zero by design. No code is shown to fellows; they may offer an example
  if it helps them make a point.
