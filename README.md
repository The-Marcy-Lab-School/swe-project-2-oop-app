# Mod 2 Project, Scoped to Four Hours

Working document. Not fellow-facing. The five-day project on `main` is unchanged.

**Why.** Four hours in person, written alone, tells us what a fellow can do
without help, and rehearses the shape of a take-home interview.

**Why four hours is not a shortened five days.** Five days measures design
judgment and persistence. Four hours measures whether the core patterns are in
the hands. So the cut is not "less of everything" — it is **keep only what is
invisible unless they write it, and hand over the rest.**

> This file sits at `README.md` so it renders when you open the branch. Before
> any merge it moves to `docs/` and `README.md` becomes the four-question file
> fellows fill in. The original student README is at
> `docs/README-student-original.md`.

## Decided

| | Decision |
| --- | --- |
| Paths | **One**, not two. The spec is handed over as fact, so two paths means two specs to get airtight and double the chance the broken one is what half the room drew. |
| Domain | **The Homework Hub**, an after-school volunteer program. Checked: not used by the case study (venue tickets), the assignments, or the Yoodli exhibits. |
| Higher-order functions | **Dropped.** Ben on PR #5: an advanced extension, and the fundamentals are enough. A forgotten parenthesis in `@requires_status("paid")` raises nothing, prints nothing, does nothing — a twenty-minute silent hole in a timed sitting. |
| `DESIGN.md` and the UML | **Dropped.** Fellows receive a spec instead. The design *reasoning* is assessed by the conceptual questions. |
| `REFLECTIONS.md` and the share-out | **Dropped.** Yoodli carries them. |
| Worked `@property` | **Provided.** Syntax recall is noise in four hours. |
| Conceptual questions | **Spoken, through Yoodli.** One artifact per fellow, no scheduling problem. |
| Fellows see the categories in advance | **No.** The category name gives away most of the answer's shape. |
| A correct definition with no tradeoff | **Scores zero.** Settled. |
| Weighting | **Proposed: project 60%, Yoodli 40%.** Not settled. The build is the larger signal, but 40% is enough that a fellow who ran out of time and still understands the system is not written off — which is the whole reason the questions exist. |

## What fellows build in four hours

One path. Four classes.

| | Class | What they do |
| --- | --- | --- |
| 1 | The entity superclass and **two subclasses** | **Write from nothing.** `super().__init__()`, one attribute of its own per subclass, and two methods each subclass answers differently. |
| 2 | The **intermediary** | **Write from nothing.** Holds both entities plus a status. Three transitions, each refusing an invalid move with a message instead of performing it. |
| 3 | The **coordinator** | **Finish four methods started for them.** Two reports, a return, and the action with both refusals. |
| 4 | The worked-example entity | **Nothing. Provided complete.** |

Plus **one validating `@property`** they write, and **two pytest tests**.

### The budget

The room is booked for four and a half hours. **Thirty minutes is not build
time** — late arrivals, cloning, the virtual environment, one green `pytest`.
The clock starts when every machine can run the starter.

| Minutes | Elapsed | Work |
| --- | --- | --- |
| 15 | 0:15 | Read the spec, trace one action through the provided code |
| 50 | 1:05 | The superclass and two subclasses |
| 25 | 1:30 | The validating `@property` |
| 50 | 2:20 | The intermediary: status and three refusing transitions |
| 50 | 3:10 | Four coordinator methods |
| 25 | 3:35 | Two pytest tests |
| 10 | 3:45 | `README.md` answers, commit, submit |
| 15 | 4:00 | Buffer |

The first fifteen minutes are not slack — starting to type before reading the
spec is the most common four-hour failure.

**The budget goes in the code.** Each file they write opens with its own box, so
a fellow knows they are behind without asking:

```py
# ============================================================
#  SECTION 2 of 5  —  about 50 minutes
#
#  If you pass 60 minutes here, move to Section 3. Copy
#  reference/session.py in first so the rest still runs, and
#  say in your README that you used it.
# ============================================================
```

No clock times. "Done by 1:05" is a second sum to do under pressure, and a
fellow who lost ten minutes to an environment problem reads it as already having
failed. Minutes-on-this-section needs no arithmetic.

## What we give them, and why

**The rule: provide everything the objectives do not assess, and leave unwritten
everything they do.** Anything else is time stolen from the thing being measured.

Every file is in one of three states, and the words are chosen to need no
explaining:

- **Given** — written for them, not to be edited.
- **Started** — the method names and a description of each are there; they write
  the bodies.
- **Theirs** — they write the whole file.

*Filenames follow the recommended domain and change if the domain does.*

| File | State | Why |
| --- | --- | --- |
| `docs/SPEC.md` | **Given** | The design, handed over: a text UML diagram, one line per class on what it owns, every relationship with its direction, every rule as a number. Replaces `DESIGN.md`. In a four-hour build the spec is load-bearing — one ambiguity costs a fellow twenty minutes they cannot get back. |
| `src/cli.py` | **Given** | The whole menu loop and every `input()` validation. Mod 1 organization, not Mod 2: forty-five minutes that prove nothing about OOP. |
| `src/seed.py` | **Given** | Starting data. A program with no data looks broken, and "is it me or is it empty" burns the orientation window. |
| `src/volunteer.py` | **Given** | **The worked example** — a non-public attribute behind a validating `@property` that raises `ValueError`, plus a `__repr__`. |
| `pytest.ini` | **Given** | `pythonpath = src`. Verified: without it a test importing from `src/` dies at collection with `ModuleNotFoundError`, which is unrecoverable in a timed sitting. |
| `tests/test_example.py` | **Given** | One passing test using `pytest.raises`. Green on minute one means a later red test is their code, not their setup. |
| `reference/session.py`<br>`reference/placement.py` | **Given**, for use only if stuck | See **The reference folder** below. |
| `src/session.py` | **Theirs** | The superclass and two subclasses. |
| `src/placement.py` | **Started** | The status values are given as a list at the top; each transition has its name and a description of what it must refuse. |
| `src/program.py` | **Started** | Two methods written, four left to write. |
| `tests/test_program.py` | **Started** | Two test functions, named, each with a description of what it must prove. |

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

Three reasons that beats an empty file. It puts the spec at the exact place a
fellow is working, so they are not flipping between two documents. It matches the
shape of a real take-home. And the raised error makes an unattempted method
**loud** — an empty function silently returns `None` and can pass a weak test,
which flatters a fellow who did nothing and misleads the grader.

**Why the worked `@property` is given.** Decorator syntax recall is noise. A
fellow who understands validation but cannot remember whether it is
`@limit.setter` or `@setter.limit` loses twenty-five minutes to a syntax error
and we learn nothing. The risk is mechanical copying; the mitigation is that the
rule they must write is a **different shape** — the given one is a numeric bound,
the one the spec asks for is a state check. Copying the syntax works, copying the
logic does not.

**`README.md`, scaled down** to four questions, replacing the old README and
`REFLECTIONS.md` both: how do I run it; which class owns the rule that refuses
the main action and which line performs it; name one thing you would change
about the design you were handed; **what is not finished**. The last one matters
most in a timed assessment — it gives partial credit a place to live.

### The reference folder

**What it is.** A folder called `reference/` holding **two finished, working
Python files** — one for the subclasses, one for the intermediary. They are real
code that satisfies the spec. Nothing in the program imports them, and nothing
uses them, until a fellow chooses to copy one into their own file.

**Why it exists.** Those two sections block later work. Without them there is no
coordinator to build and nothing to report on. Rather than let a fellow lose
three hours to being stuck on the first thing, they can take the finished version
and keep going.

**How a fellow uses it.** Past the section's sixty minutes: copy the matching
file's contents into their own file, write one line in their `README.md` saying
they used it, carry on with the next section.

**What it costs them.** That section scores **zero**. Every later section scores
normally. A fellow who takes one reference at minute 60 and finishes the rest
scores far better than one who burns three hours on the first — which is the
correct outcome, because noticing you are stuck and protecting the rest of your
time is precisely what a take-home measures.

**Why only two files.** A reference exists **only where something downstream
depends on it.** Nothing else qualifies:

| Section | Reference? | Why |
| --- | --- | --- |
| The subclasses | **yes** | Blocks the polymorphic report entirely |
| The intermediary | **yes** | Blocks three of the coordinator's four methods |
| The validating `@property` | **no** | Twenty-five minutes, one method, the module's signature skill. A fellow who cannot write it should not be handed it. |
| The coordinator | **no** | Nothing downstream |
| The tests | **no** | Nothing downstream |

**Why it will not be abused.** Three things. The files are deliberately
**minimum viable** — bare refusal messages, a plain `__repr__`, nothing more — so
taking one unblocks you and buys you nothing elegant. They are in git from the
first commit, so `git diff` shows exactly what a fellow wrote. And each one costs
that section's points, so a system assembled from both scores near nothing.
**A working program is not the grade** — graders read the `README.md` note and
the diff before reading any code.

## The dependency problem

"Move on" is useless advice if the next section cannot be built without this
one, and the coordinator is downstream of everything:

```
  the subclasses ─┐
  the @property  ─┼─→  the coordinator's methods  ─→  the tests
  the intermediary ┘
```

A fellow stuck at minute 60 was locked out of three hours. Three fixes.

**1. A reference for the two sections that block later work** — not one per
section. Described in full under **The reference folder** above: two finished
files, usable past a section's sixty minutes, costing that section's points and
leaving every later section fully available.

**2. The tests requirement names no class.** "Write two tests against any part of
the system you have built." A fellow who only finished the subclasses still earns
it in full. Costs nothing, removes a whole cascade.

**3. The coordinator's methods are ordered independent-first** — the report
needing only the subclasses, then the report needing only the intermediary, then
the return, then the action with both refusals last, since it is the convergence
point. A fellow who never reaches it still has three working methods.

## The domain

### Already used in Mod 2

| Artifact | Domain |
| --- | --- |
| Case study | **A venue and its events** — so the library is *not* the case study |
| Assignments | Boro Bikes, a bike share |
| Yoodli exhibits | A gym's memberships · a rec center's court bookings · a food order |
| Project paths | Borough Food Rescue · The Library of Things |

Between the bike share, the gym and the courts, "sign a thing out and bring it
back" is well covered.

### The Homework Hub

A volunteer tutoring program in two community centers and three school
cafeterias, matching volunteers to middle schoolers who asked for help, currently run on a
group chat and a clipboard. Two things keep going wrong: a volunteer is
double-booked and twelve kids sit with no adult, and a volunteer who said yes to
everything burns out in three weeks and drops every student at once.

| Role | The Homework Hub |
| --- | --- |
| Worked example | `Volunteer`, with a weekly-hours limit behind a validating property |
| Superclass, two subclasses | `Session`, with `OneToOne` and `SmallGroup` |
| What they answer differently | How many students it seats, how long it runs |
| Intermediary | `Placement` — a tutor, a session, a status: `scheduled`, `held`, `missed` |
| Coordinator | `Program` |
| Refusal 1 | The session is already staffed |
| Refusal 2 | The volunteer is at their weekly-hours limit |

**Why.** Not a lending system and not an events system, so it collides with
nothing above. It is education work, worth more on these fellows' résumés than
inventory. And the refusals carry weight, which is what makes the
guard-versus-edge-case reasoning land: refusing a tutor's twelfth hour is not
bureaucracy, it stops one burned-out volunteer dropping twelve kids at once.

**The entity is `Volunteer`, not `Tutor`, deliberately.** "Tutor mode" is already
the Mod 2 term for how fellows may use AI, and Marcy's own tutors are people
fellows go to for help. A `Tutor` class would collide with both.

**The cost:** an hours limit is less visible than "on the shelf or not," so the
spec must state the number and say plainly how hours are counted.

**Alternative — a warming center.** Sites with beds; a family room and an
individual bed differing in occupancy and vacate time; a `Stay` moving through
`reserved`, `checked_in`, `checked_out`, `no_show`. Higher stakes, genuinely not
a lending system. Not my lead because a bed inside a room inside a site is one
more layer of modeling than four hours allows, and "reserved" sits next door to
the venue case study.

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

### Assessed by the conceptual questions instead

Evaluate and Analyze objectives. A fellow shows these by reasoning for three
minutes; building them instead costs forty.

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

## The conceptual questions

Five categories, three questions each, drawn **one per category**. Spoken through
Yoodli, **outside the four hours** — the build budget has no room, and a fellow
answering with code half-written answers badly for reasons unrelated to what they
know.

**They live in Notion**, in *F26 SWE Module Projects* under **Mod 2 Yoodli
Conceptual Questions**, with the full grading notes. They are deliberately not in
this repository: it is public, so a branch is world-readable, and a fellow who
knows the five category names knows most of the shape of each answer.

The scoring rule, since it governs the design: **every question is scored on
whether the fellow names a cost of the option they chose**, not on whether they
pick the answer we would pick. No code is shown; a fellow may offer an example
and gets credit for it.

## Still open

- **Weighting** — 60/40 proposed, not settled.
- Internal notes and this whole document come out of `README.md` before any
  merge to `main`.
