# Mod 2 Project, Scoped to Four Hours

Working document for the scoped-down, in-person version of this project. Not
fellow-facing. The five-day project on `main` is unchanged.

> This sits at `README.md` so it renders when you open the branch. Before
> anything merges, it moves to `docs/` and `README.md` becomes the four-question
> file fellows fill in. The original student README is parked at
> `docs/README-student-original.md`.

**Why the change.** Four hours in person, written alone, tells us what a fellow
can do without help — and rehearses the shape of a take-home interview, which is
what a hiring cycle will actually ask of them.

**Why four hours is not a shortened five days.** Five days measures design
judgment and persistence. Four hours measures whether the core patterns are in
the hands. Those are different instruments, so the cut is not "do less of
everything" — it is "keep only what is invisible unless they write it, and hand
over the rest."

---

## Confirmed decisions

Three of these came out of the dependency problem below, and they are the load-
bearing ones. **All three are agreed.**

### ✅ 1. `reference/` — but only for the two load-bearing sections

**Two files, not five.** A reference exists only where something downstream
depends on it: the entity subclasses and the intermediary. The validating
`@property`, the coordinator and the tests get none — the property because it is
the module's signature skill and only 25 minutes, the other two because nothing
is downstream of them.

At a section's abandon point a fellow copies the matching reference in, writes
one line in the `README.md` saying they used it, and keeps going. The references
are deliberately minimum-viable, so taking one unblocks you and buys you nothing
elegant.

**A section built from the reference scores zero for that section, and every
section downstream of it stays fully available.** A fellow who takes one
reference at minute 60 and finishes the rest scores far better than one who burns
three hours on the first — which is the correct outcome, because noticing you are
stuck and protecting the rest of your time is precisely what a take-home
measures.

### ✅ 2. The tests requirement names no class

Not "write two tests for `Library`" but **"write two tests against any part of
the system you have built"** — one proving a setter raises, one proving a refused
action changed nothing.

A fellow who only finished `Item` still earns that requirement in full. It costs
us nothing and it removes an entire cascade, which makes it the cheapest fix of
the three.

### ✅ 3. `Library`'s four methods are ordered independent-first

| Order | Method | Needs |
| --- | --- | --- |
| 1 | the shelf report | only the `Item` subclasses |
| 2 | the overdue report | only `Loan` |
| 3 | return an item | `Loan` |
| 4 | checkout, with both refusals | the `@property`, `Loan`, **and** `Member` |

Checkout goes last because it is the convergence point. A fellow who never
reaches it has still shown three working methods, where the old ordering would
have left them with an empty file.

### Still open

- The worked `@property` in `member.py` — **agreed, shipping it.**
- One path only (The Library of Things) — **agreed.**
- **The domain.** The Library of Things is out; see **The domain — decision
  needed** below for the recommendation and one alternative.
- Whether the question bank stays in this repo or moves to private Notion.
- The Mod 2 Yoodli follow-up that assumes the project has a higher-order
  function.
- The four questions at the very bottom of this file.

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
#  SECTION 2 of 5  —  about 50 minutes
#
#  Item, Book, PowerTool.
#
#  If you pass 60 minutes on this section, stop and move to
#  Section 3. Copy reference/item.py in first so the rest of
#  the system still runs, and say in your README that you
#  used it.
# ============================================================
```

No clock times, only minutes spent on the section in front of them — "done by
1:05" is a second sum to do under pressure, and a fellow who started late or
lost ten minutes to an environment problem reads it as already having failed.
Minutes-on-this-section needs no arithmetic and no reference to the room's clock.

The comment does three things. It gives a budget. It names an **abandon point**,
which is the instruction fellows most need and least give themselves. And it says
**exactly what to do instead**, so moving on reads as strategy rather than
failure. Triaging a fixed budget across unequal tasks is the real skill a
take-home measures, and most candidates fail it by sinking two hours into the
first interesting problem.

### The dependency problem, and the way out

"Move on" is useless advice if the next section cannot be built without this one.
That is the case here, and it is the most serious risk in the whole design:

```
  Item + subclasses ─┐
  the @property     ─┼─→  Library's four methods  ─→  the tests
  Loan              ─┘
```

`Library` is downstream of everything. A fellow stuck on `Item` at minute 60 is
locked out of three hours of work, and the result measures how long they were
stuck rather than what they know. Three fixes, applied together.

**1. A reference implementation for the two load-bearing sections only.**

Not one per section. **A reference exists only where something downstream depends
on it**, which is a shorter list than it first looks:

| Section | Reference? | Why |
| --- | --- | --- |
| The entity superclass and its two subclasses | **yes** | Blocks the polymorphic report entirely |
| The intermediary with its status transitions | **yes** | Blocks three of the coordinator's four methods |
| The validating `@property` | **no** | 25 minutes, one method, and the single most-assessed skill in the module. A fellow who cannot write it should not be handed it. |
| The coordinator's four methods | **no** | Nothing is downstream of it |
| The two tests | **no** | Nothing is downstream of it, and it now depends on nothing |

So: **two reference files, both for sections where the task is "write a whole
class from nothing."** Those are the expensive sections and the ones that lock
everything else. The property, the coordinator and the tests have no reference at
all, which keeps the module's signature skill and its largest block of judgment
work entirely the fellow's own.

Each stub header names its reference file if it has one. The rule is in the
comment: past the abandon point, copy it in, write one line in the `README.md`
saying you used it, and keep going.

**Two things keep it from becoming a shortcut.**

Grading: **a section built from the reference scores zero for that section, and
every section downstream of it stays fully available.** A fellow who takes one
reference at minute 60 and finishes the rest scores far better than one who burns
three hours on the first — which is the correct outcome, because noticing you are
stuck and protecting the rest of your time is precisely what the exercise is
meant to measure. The references are in git from the first commit, so `git diff`
shows exactly what a fellow wrote. **A working program is not the grade** —
graders read the README note and the diff before reading any code.

And the reference files are deliberately **minimum viable**: they satisfy the
spec and do nothing more. Bare refusal messages, a plain `__repr__`, no niceties.
Taking one gets a fellow unblocked and gets them nothing elegant, so there is no
reason to reach for it except being genuinely stuck.

**2. Make the tests section depend on nothing.**

Not "write two tests for `Library`" but **"write two tests against any part of
the system you have built"** — one proving a setter raises, one proving a refused
action changed nothing. A fellow who only finished `Item` can still earn that
requirement in full. This costs us nothing and removes an entire cascade.

**3. Order `Library`'s four methods by dependency, independent first.**

So that partial credit is reachable even when something upstream is missing:

| Order | Method | Needs |
| --- | --- | --- |
| 1 | the shelf report | only the `Item` subclasses |
| 2 | the overdue report | only `Loan` |
| 3 | return an item | `Loan` |
| 4 | checkout, with both refusals | the `@property`, `Loan`, **and** `Member` |

Checkout goes last because it is the convergence point. A fellow who never gets
there has still shown three working methods, where the old ordering would have
left them with nothing in the file.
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
| `reference/` | Minimum-viable implementations of the **two** load-bearing sections only. See **The dependency problem** above. |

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

## The domain — decision needed

The scoped project should not reuse The Library of Things. It is the least
interesting of the Mod 2 domains and it is structurally a lending system, which
several other Mod 2 artifacts already are.

### What Mod 2 already uses

| Artifact | Domain |
| --- | --- |
| Case study | **A venue and its events** — the venue runs through every lesson, and its `Venue` class issues reservation numbers |
| Assignments | **Boro Bikes**, a bike share |
| Mod 2 Yoodli, exhibit A | A gym's memberships |
| Mod 2 Yoodli, exhibit B | A rec center's court bookings |
| Mod 2 Yoodli, exhibit C | A food order with a status decorator |
| Project path A | Borough Food Rescue, community fridges |
| Project path B | The Library of Things |

**The case study is the venue, not the library** — so there is no clash there,
but the library is still one of two project paths, and between the gym, the
courts and the bike share, "sign a thing out and bring it back" is well covered.

### Recommended: an after-school tutoring program

**The Homework Hub.** A volunteer tutoring program running out of two community
centers and three school cafeterias. It matches volunteer tutors to students who
have asked for help, and right now it runs on a group chat and a clipboard. Two
things keep going wrong: a tutor gets double-booked and twelve kids sit with no
adult, and a tutor who said yes to everything burns out in three weeks and drops
every student at once.

It maps onto the existing design without changing a single requirement:

| Role in the build | The Homework Hub | Was |
| --- | --- | --- |
| Provided worked example | `Tutor`, with a weekly-hours limit behind a validating property | `Member` |
| Superclass and two subclasses | `Session`, with `OneToOne` and `SmallGroup` | `Item`, `Book`, `PowerTool` |
| What the subclasses answer differently | How many students it seats, and how long it runs | Due date and late fee |
| The intermediary with a status | `Placement` — a tutor, a session, and a status: `scheduled`, `held`, `missed` | `Loan` |
| The coordinator | `Program` — owns the tutors, the sessions and the placements, and enforces both rules | `Library` |
| Refusal 1 | The session is already staffed | The item is already on loan |
| Refusal 2 | The tutor is at their weekly-hours limit | The member is at their borrowing limit |

**Why this one.** It is not a lending system and not an events system, so it
collides with nothing above. It is education work, which is worth more on these
fellows' résumés than inventory. And the refusals carry real weight, which is
what makes the guard-versus-edge-case question land: refusing a tutor's
twelfth hour is not bureaucracy, it is stopping one burned-out volunteer from
dropping twelve kids at once. A fellow can feel why the rule exists, and that is
exactly the reasoning the conceptual questions ask for.

**The cost:** "a tutor has a maximum number of hours" is slightly less visible
than "an item is either on the shelf or it is not," so the spec has to state the
hours rule as a number and say plainly how it is counted.

### Alternative: a warming center

**Sites with beds, and a stay that moves through statuses.** Two kinds of space —
a family room and an individual bed — differing in how many people they hold and
when they have to be vacated. A `Stay` moves through `reserved`, `checked_in`,
`checked_out`, `no_show`. Refusals: the site is full, and the guest already has
an open stay somewhere else.

Higher emotional stakes than tutoring and genuinely not a lending system. Two
reasons I did not lead with it: a bed inside a room inside a site is one more
layer of modeling than four hours allows, and "reserved" puts it next door to the
venue case study.

### Also worth deciding

Dropping the higher-order function requirement leaves the **Mod 2 Yoodli
assessment** out of step with the scoped project. Its exhibit C is a status
decorator, and "Higher-Order Functions and Decorators" is a scored sub-skill,
with a Part A follow-up that asks "tell me about the higher-order function in
your project."

That is defensible as it stands, because decorators are still taught in 2.6 and
assessed in assignment 2-3 — Yoodli is not only asking about the project. But the
Part A follow-up needs its **"If not"** version to become the default wording,
since no fellow's scoped project will have one.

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

### The conceptual question bank is at the bottom of this file

It is there so the two of us can brainstorm against it in one place. **It must
come out before anything here merges to `main`**, along with these internal
notes.

Worth knowing while it sits on this branch: **this repository is public.** A
branch on it is world-readable and shows up in the public events feed, so the
questions are visible to a fellow who goes looking, whether or not the branch is
ever merged. A fellow who knows the five category names in advance knows most of
the shape of each answer. If we want more than a few days of brainstorming time,
the bank should move to a private Notion page and come out of here.

---

## Mod 2 Yoodli Conceptual Questions

Five categories, three questions each. A fellow draws **one question at random
from each category**, so coverage is guaranteed and the specific question is not.
This sits **outside the four hours** — the build budget has no room for it, and a
fellow answering concept questions with code half-written answers badly for
reasons unrelated to what they know.

**No code is shown to the fellow, and none is needed to answer.** Every question
is posed in words and answerable in words. A fellow who *offers* an example to
illustrate a point should be credited for it — an example is evidence they are
reasoning about something concrete rather than reciting — but no question
requires one.

### The scoring rule

Every question is scored on **whether the fellow names a cost of the option they
chose**, not on whether they pick the answer we would pick.

That one rule is what keeps this from being a definitions quiz. "Use composition"
is a recital. "Use composition, and the cost is that reaching through two objects
gives me a chain that breaks if either end is empty" is understanding.

| Score | What it looks like |
| --- | --- |
| **Full** | Takes a position, names what it buys, and names what it costs — the cost of the option they *chose*, not just the one they rejected. |
| **Half** | Correct position, defended one-sided. A benefit with no cost. Or names the tradeoff but will not take a side. |
| **Zero** | Defines the terms correctly and stops. "Inheritance is an is-a relationship and composition is a has-a relationship" is a zero. |

The **Strong answer contains** notes exist so that several graders score the same
way. They are discriminators to listen for, not model answers to read aloud.

### Category 1 — When does an object earn its place?
*From 2.1 (dictionary versus class, an object's interface), 2.2 (composition), 2.7 (responsibilities)*

**1.1** You have a list of dictionaries, each with `title`, `due_date`, and
`borrower`. Someone proposes replacing it with a list of `Loan` objects holding
those same three fields and nothing else. Has anything been gained yet? What
later change makes the class start paying for itself?

> **Strong answer contains:** nothing has been gained yet — same data, more
> ceremony. The class starts paying the moment a *rule* attaches to the data: a
> due date that cannot be in the past, a status that controls what is allowed, a
> fee that is computed rather than stored. Behavior, not data, is what justifies
> a class. Credit for noticing that `loan["titel"]` fails silently where
> `loan.titel` raises, and for `__repr__`.

**1.2** `Member` holds `name`, `email`, `address`, `phone`, `join_date`,
`borrow_limit`, `items_held`, and `fees_owed`, with methods to check out an
item, return one, pay a fee, and email a receipt. What is wrong with it, what
classes would you propose instead, and what does splitting it cost you?

> **Strong answer contains:** too many responsibilities — it is a member, a
> contact record, and a mail service at once. A proposed split: contact details
> as a value object, the receipt as something that is not a member's job at all.
> **The cost must be named:** more objects to hold in your head,
> `member.contact.email` instead of `member.email`, and more files to open to
> answer one question. A fellow who splits it without naming a cost gets half.

**1.3** A system has `Loan`, which holds a status and methods that move it
between states, and `LoanReceipt`, which is created once and never changes.
Which is the value object, and how does that change the way you would test each
one?

> **Strong answer contains:** `LoanReceipt` is the value object — defined
> entirely by the data it holds, two with equal fields are interchangeable.
> `Loan` has identity and a lifecycle. Testing differs accordingly: the value
> object's tests are about construction and equality; `Loan`'s tests are about
> transitions and about what it refuses. Credit for noting that a value object
> is a good `@dataclass` candidate and a stateful one usually is not.

---

### Category 2 — Encapsulation: protection is not prevention
*From 2.3. Includes the guard-versus-edge-case question.*

**2.1** A borrowing limit is stored in a non-public attribute, behind a
property whose setter validates every assignment. A teammate ignores the
property and assigns a negative number straight to the underscore attribute, and
it works. Did encapsulation fail? What did the underscore and the property
actually buy you?

> **Strong answer contains:** no, nothing failed — Python never prevented it.
> The underscore is a message to another programmer, not a lock, and this is the
> difference between a convention and an enforcement. What was bought: the rule
> lives in exactly one place, so every *intended* path validates; and the
> teammate's line is now visibly a violation that a reviewer can point at. A
> fellow who says "encapsulation failed" or "you should use `__` double
> underscore to really hide it" has missed the point — name mangling is also not
> a lock.

**2.2** A class has two properties. The first returns a stored title, exactly as
it was stored, and its setter stores whatever it is given. The second has no
setter at all, and reports whether the item is currently on loan by checking
whether it holds a loan. Which one is pulling its weight, and what would you do
with the other?

> **Strong answer contains:** `is_available` earns it — it computes something
> from state and is correctly read-only. `title` is a pass-through: three lines
> that do what a plain public attribute does, with no rule to enforce. Make it a
> public attribute, or give it a rule if one genuinely exists. Credit for the
> general principle: **a property with no rule in it is ceremony**, and a
> codebase full of them trains you to stop reading them.

**2.3** A member's borrowing limit is 3. For each of these, say whether it is a
guard case, an edge case, or neither, and where it belongs in the code:

- (a) the member is already holding 3 items
- (b) the member's limit was set to 0
- (c) `checkout()` was called with `None` instead of an item

> **Strong answer contains:**
> (a) **guard** — a business rule, checked before acting, belongs in the
> coordinator's `checkout` as a refusal with a message a user can read.
> (b) **edge case** — 0 is legal data at a boundary. Nothing to guard; it must
> simply behave correctly, which means every checkout is refused. This belongs
> in a test, not in a branch.
> (c) **neither** — that is a programming error, and it should raise loudly
> rather than be politely refused.
> The distinction to listen for: **a guard refuses a valid request that breaks a
> rule; an edge case is legal input at a boundary that must still behave; a bad
> type is a bug.** Handling all three the same way is the mistake — wrapping (c)
> in a friendly message hides a bug from the person who needs to see it.

---

### Category 3 — Inheritance or composition
*From 2.4*

**3.1** `PowerTool` and `HandTool` are identical except that `PowerTool`'s late
fee is 5 a day and `HandTool`'s is 1. Should they be two subclasses? What would
have to become true for subclassing to be the right answer?

> **Strong answer contains:** no — a difference in a *value* is an attribute,
> not a type. One `Tool` class taking `late_fee_per_day` as a constructor
> argument. Subclassing earns its place when **behavior** differs: a different
> due-date calculation, a different overdue rule, a method one kind has and the
> other does not. Credit for naming the specific smell — two classes whose
> method bodies are identical.

**3.2** A loan needs a member and an item. One developer makes `Loan` a
subclass of `Member`. Another makes `Loan` a plain class that stores a member as
one of its attributes. Say what goes wrong with the first in concrete terms —
name something it lets you write that should be impossible.

> **Strong answer contains:** a loan is not a member. Inheriting gives `Loan` a
> `name` and a `borrow_limit`, so `loan.name` and `loan.checkout(...)` become
> callable nonsense. Worse, `isinstance(loan, Member)` is now `True`, so any
> loop over members will silently accept loans and corrupt a report rather than
> crash. Composition is the "has a". A fellow who only says "a loan is not a
> member, it has a member" without naming a concrete harm gets half — the
> question asks for the harm.

**3.3** One subclass overrides `due_in_days()` and calls `super().due_in_days()`
inside it. Another overrides it and does not. Describe a situation where each is
the right choice.

> **Strong answer contains:** call `super()` when you are **extending** — the
> parent computes a base loan period and the subclass adjusts it, so the base
> rule stays in one place and a change to it reaches every subclass. Skip
> `super()` when the subclass's rule is genuinely unrelated and the parent's
> work would be wasted or wrong. The tradeoff to listen for: **calling `super()`
> couples you to the parent's logic** — change the parent and every subclass
> moves, which is sometimes exactly what you want and sometimes a surprise.

---

### Category 4 — Polymorphism and contracts
*From 2.5, and the case study objective on tracing a rule*

**4.1** A report function decides what to print by checking each item's type,
with one branch per kind of item — a book branch, a power tool branch, and so
on. It works, and it passes every test. Make the case for changing it anyway,
and name the specific moment it costs someone.

> **Strong answer contains:** it is correct today and wrong the moment a third
> kind of item is added. The cost lands on whoever adds `Instrument`: they must
> find every `isinstance` chain in the codebase, and the one they miss either
> crashes or silently falls through to an `else`. Polymorphism moves the
> decision into the class, so a new kind of item means one new file and no edits
> elsewhere. Credit for naming the benefit as **the caller not needing to know
> the type**, and for noticing that "it passes every test" is not a defense when
> the tests only cover the types that exist.

**4.2** Every item must answer `due_in_days()` and `late_fee_per_day()`. You
could enforce that with an abstract base class, or leave it as a duck-typed
contract written in a docstring. Name the case where each one fails you.

> **Strong answer contains:** duck typing fails **late and far away** — a class
> that forgot `due_in_days()` raises `AttributeError` in the middle of a report,
> and the traceback points at the report rather than at the class with the
> missing method. The ABC fails you when you want to accept an object you did
> not write, or one from elsewhere, that satisfies the contract perfectly
> without inheriting from your base — the ABC refuses it even though it would
> have worked. The tradeoff: **early loud failure plus rigidity, against late
> failure plus flexibility.**

**4.3** A list holds two `Book`s, a `PowerTool`, and one `Member` that got in by
mistake. A report loop calls `.due_in_days()` on every element. What happens, at
what moment, and what does that tell you about what polymorphism does and does
not protect you from?

> **Strong answer contains:** `AttributeError`, at the `Member`, **part way
> through** — after some rows have already printed, which is the detail that
> matters. Polymorphism gives you dispatch, not type safety: it assumes
> everything in the collection honors the contract and nothing checked.
> Protection has to come from whoever fills the list — the coordinator — or from
> an abstract base class. Credit for noticing the report is now half-written,
> which is worse than failing cleanly at the start.

---

### Category 5 — System design tradeoffs
*From 2.7 (references and responsibilities) and 2.8 (coordinator, intermediary, creator responsibility)*

**5.1** `Library` holds every member, every item, and every loan, and enforces
every rule. The alternative: no coordinator at all — `member.checkout(item)`,
with each member holding their own loans. What does each make easy, and what
does each make hard?

> **Strong answer contains:** the coordinator makes cross-entity questions easy
> — "what is overdue across the whole system", "is this item already out" — and
> keeps every rule in one place you can audit. Its cost: it grows into a class
> that does everything, and every new feature touches it. Direct relationships
> keep behavior next to the data and the objects stay small; the cost is that a
> rule involving two entities has no obvious home, "is this item on loan"
> requires scanning every member, and the same rule gets duplicated in two
> places and then diverges. **They must name a cost of the option they chose.**

**5.2** A loan's due date lives on `Loan`. Why does it not live on `Item`, and
why not on `Member`? Then: a member's total outstanding fees — whose data is
that?

> **Strong answer contains:** the due date belongs to the *pairing*, not to
> either side — the same item lent to someone else has a different due date, and
> a member with three loans has three. That is the whole reason the intermediary
> class exists. Total fees is **derived**: it belongs to nobody as stored data
> and should be computed from that member's loans on demand, because storing it
> creates a second copy of the truth that must be kept in step and will
> eventually disagree. Credit for naming that duplication risk explicitly.

**5.3** `Loan` holds a reference to its `Member`. Should `Member` also hold a
list of its `Loan`s? Name the question each direction makes easy, and name what
you now have to keep in step.

> **Strong answer contains:** one-way (loan to member) cheaply answers "who has
> this item?"; to answer "what is Ada holding?" you scan every loan.
> Bidirectional answers both instantly, and the cost is that **every checkout
> and every return now has to update two places** — and any path that forgets
> one leaves the system lying to you, with no error raised. Credit for saying
> where the update belongs: one method on the coordinator, so there is a single
> path that cannot be half-done.

---

### Open questions for the two of us

- **Written or spoken?** Spoken through Yoodli gives one artifact per fellow and
  no scheduling problem. Written is easier to compare side by side if the goal is
  ranking a cohort rather than assessing each fellow individually.
- **Weighting.** Suggested: two points per question, ten total, scored as a
  separate line from the build. It tells us something the build cannot — whether
  a fellow who did not finish still understands the system they were building.
- **Do fellows see the category names in advance?** I would say no. "Inheritance
  or composition" gives away most of the thinking: a fellow who knows the
  category knows to pick one and contrast them.
- **Is the zero-for-a-definition rule too harsh?** It is the part most worth
  arguing about. It is deliberate, but it means a nervous fellow who knows the
  material and recites it under pressure scores the same as one who does not know
  it.
