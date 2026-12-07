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
| Domain | **Not The Library of Things.** Recommendation below, needs your pick. |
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
| 3 | The **coordinator** | **Complete four stubbed methods.** Two reports, a return, and the action with both refusals. |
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

**The budget goes in the code.** Each stub opens with its own box, so a fellow
knows they are behind without asking:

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

**The rule: provide everything the objectives do not assess, and stub everything
they do.** Anything else is time stolen from the thing being measured.

*Filenames below follow the recommended domain and change if the domain does.*

| File | State | Why we provide it |
| --- | --- | --- |
| `docs/SPEC.md` | **complete** | The design, handed over: a text UML diagram, one line per class on what it owns, every relationship with its direction, every rule as a number. Replaces `DESIGN.md`. In a four-hour build the spec is load-bearing — one ambiguity costs a fellow twenty minutes they cannot get back. |
| `src/cli.py` | **complete** | The whole menu loop and every `input()` validation. Mod 1 organization, not Mod 2: forty-five minutes that prove nothing about OOP. |
| `src/seed.py` | **complete** | Starting data. A program with no data looks broken, and "is it me or is it empty" burns the orientation window. |
| `src/tutor.py` | **complete** | **The worked example** — a non-public attribute behind a validating `@property` that raises `ValueError`, plus a `__repr__`. |
| `pytest.ini` | **complete** | `pythonpath = src`. Verified: without it a test importing from `src/` dies at collection with `ModuleNotFoundError`, which is unrecoverable in a timed sitting. |
| `tests/test_example.py` | **complete** | One passing test using `pytest.raises`. Green on minute one means a later red test is their code, not their setup. |
| `reference/session.py`<br>`reference/placement.py` | **complete**, for the abandon point | The two load-bearing sections only. See below. |
| `src/session.py` | **stub** | Theirs. Docstring names the three classes and the two methods each subclass overrides. |
| `src/placement.py` | **stub** | Theirs. The status values are given as a module-level tuple; each transition is stubbed with a docstring saying what it must refuse. |
| `src/program.py` | **two methods given, four stubbed** | Partly theirs. |
| `tests/test_program.py` | **two named empty tests** | Theirs. Each docstring says what it must prove. |

**Why stubs rather than empty files.** A stub carries a signature, a docstring
and `raise NotImplementedError`. It makes the spec unambiguous at the exact place
a fellow is working, it matches the shape of a real take-home, and
`NotImplementedError` makes an unattempted method loud — an empty function
silently returns `None` and passes a weak test.

**Why the worked `@property` is provided.** Decorator syntax recall is noise. A
fellow who understands validation but cannot remember whether it is
`@limit.setter` or `@setter.limit` loses twenty-five minutes to a syntax error
and we learn nothing. The risk is mechanical copying; the mitigation is that the
rule they must write is a **different shape** — the provided one is a numeric
bound, the one the spec asks for is a state check. Copying the syntax works,
copying the logic does not.

**`README.md`, scaled down** to four questions, replacing the old README and
`REFLECTIONS.md` both: how do I run it; which class owns the rule that refuses
the main action and which line performs it; name one thing you would change
about the design you were handed; **what is not finished**. The last one matters
most in a timed assessment — it gives partial credit a place to live.

## The dependency problem

"Move on" is useless advice if the next section cannot be built without this
one, and the coordinator is downstream of everything:

```
  the subclasses ─┐
  the @property  ─┼─→  the coordinator's methods  ─→  the tests
  the intermediary ┘
```

A fellow stuck at minute 60 was locked out of three hours. Three fixes.

**1. A reference for the two load-bearing sections only — not one per section.**
A reference exists **only where something downstream depends on it**:

| Section | Reference? | Why |
| --- | --- | --- |
| The subclasses | **yes** | Blocks the polymorphic report entirely |
| The intermediary | **yes** | Blocks three of the coordinator's four methods |
| The validating `@property` | **no** | Twenty-five minutes, one method, the module's signature skill. A fellow who cannot write it should not be handed it. |
| The coordinator | **no** | Nothing downstream |
| The tests | **no** | Nothing downstream |

Two things stop it becoming a shortcut. **A section built from a reference scores
zero for that section, and everything downstream stays fully available** — so
taking one at minute 60 and finishing the rest beats burning three hours, which
is the correct outcome. And the references are deliberately **minimum viable**:
bare messages, a plain `__repr__`, nothing more. Taking one unblocks you and buys
you nothing elegant. They are in git from the first commit, so `git diff` shows
exactly what a fellow wrote — **a working program is not the grade.**

**2. The tests requirement names no class.** "Write two tests against any part of
the system you have built." A fellow who only finished the subclasses still earns
it in full. Costs nothing, removes a whole cascade.

**3. The coordinator's methods are ordered independent-first** — the report
needing only the subclasses, then the report needing only the intermediary, then
the return, then the action with both refusals last, since it is the convergence
point. A fellow who never reaches it still has three working methods.

## The domain — needs your pick

### Already used in Mod 2

| Artifact | Domain |
| --- | --- |
| Case study | **A venue and its events** — so the library is *not* the case study |
| Assignments | Boro Bikes, a bike share |
| Yoodli exhibits | A gym's memberships · a rec center's court bookings · a food order |
| Project paths | Borough Food Rescue · The Library of Things |

Between the bike share, the gym and the courts, "sign a thing out and bring it
back" is well covered.

### Recommended: The Homework Hub

A volunteer tutoring program in two community centers and three school
cafeterias, matching tutors to students who asked for help, currently run on a
group chat and a clipboard. Two things keep going wrong: a tutor is
double-booked and twelve kids sit with no adult, and a tutor who said yes to
everything burns out in three weeks and drops every student at once.

| Role | The Homework Hub |
| --- | --- |
| Worked example | `Tutor`, with a weekly-hours limit behind a validating property |
| Superclass, two subclasses | `Session`, with `OneToOne` and `SmallGroup` |
| What they answer differently | How many students it seats, how long it runs |
| Intermediary | `Placement` — a tutor, a session, a status: `scheduled`, `held`, `missed` |
| Coordinator | `Program` |
| Refusal 1 | The session is already staffed |
| Refusal 2 | The tutor is at their weekly-hours limit |

**Why.** Not a lending system and not an events system, so it collides with
nothing above. It is education work, worth more on these fellows' résumés than
inventory. And the refusals carry weight, which is what makes the
guard-versus-edge-case reasoning land: refusing a tutor's twelfth hour is not
bureaucracy, it stops one burned-out volunteer dropping twelve kids at once.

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

- **The domain** — the recommendation above, or the alternative.
- **Weighting** — 60/40 proposed, not settled.
- The **Mod 2 Yoodli** Part A follow-up asks "tell me about the higher-order
  function in your project," and exhibit C is a status decorator. Defensible as
  is, since decorators are still taught in 2.6 and assessed in assignment 2-3 —
  but that follow-up needs its **"If not"** version to become the default, since
  no scoped project will have one.
- Internal notes and this whole document come out of `README.md` before any
  merge to `main`.
