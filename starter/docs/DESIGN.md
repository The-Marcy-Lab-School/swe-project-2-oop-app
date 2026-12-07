# The Homework Hub — Design Document

**Sections 1 to 4 are written for you.** They are the requirements as a product
developer wrote them up after talking to the Homework Hub's director: the
problem in their own words, turned into features you can build, with every rule
written as a number. Read them before you write any code. They are the whole
specification — if something is not in here, you are not expected to build it.

**Section 5 is yours, and you fill it in at the end.** The diagram in section 4
is what the product developer *expected* the code to look like. Once you have
built the thing, it will not match in every detail. Section 5 is where you say
how your code actually turned out and why.

---

## 1. The stakeholder's problem

> "We run homework help in two community centers and three school cafeterias.
> About forty volunteers, a couple hundred kids over a term. The whole thing
> lives in a group chat and a clipboard, and two things go wrong constantly.
>
> First, I'll have two volunteers think they've got the same Wednesday slot, or
> none of them do, and twelve kids are sitting there with no adult. Second, I've
> got volunteers who say yes to everything, burn out in three weeks, and then I
> lose them *and* all their kids at once. I need to stop saying yes on their
> behalf.
>
> I don't need an app. I need something that won't let me double-book a session
> and won't let me overload a volunteer."
>
> — The Director, The Homework Hub

## 2. The feature requests

Translated from the above. These are the features, in the order they matter.

1. **Keep a list of volunteers**, each with a name and the maximum number of
   hours they are willing to give in a week.
2. **Keep a list of sessions.** A session happens at a site, on a day, at an
   hour. There are two kinds, and they are not interchangeable:
   - a **one-to-one**, which is for one named student
   - a **small group**, which has a subject and a cap on how many students
3. **Place a volunteer on a session.** The system must **refuse** this when:
   - the session already has a volunteer, or
   - the placement would take the volunteer past their weekly hour limit
   A refusal tells the user why. It does not place the volunteer, and it does not
   change anything.
4. **Record how a placement turned out**: it was held, it was missed, or it was
   cancelled before the day. A placement that has already been settled one way
   cannot be settled again a second way.
5. **Two reports:**
   - every session, what kind it is, and who is on it
   - every placement that was missed, and which volunteer it belonged to

**Not in scope.** The director did not ask to *undo* anything, so nothing here
frees a session back up or gives a volunteer their hours back. Marking a
placement `cancelled` records that it was called off; it does **not** unstaff the
session or reduce `hours_committed`, and you are not asked to make it do either.

Build what is above and nothing more. If you think that is the wrong call, say so
in section 5d — that is what 5d is for.

## 3. The rules, as numbers

| # | Rule |
| --- | --- |
| R1 | A one-to-one session commits the volunteer for **1 hour**. |
| R2 | A small group session commits the volunteer for **2 hours**. |
| R3 | A session takes **exactly one** volunteer. A second is refused. |
| R4 | A volunteer's weekly hour limit is set per volunteer; the seeded ones are **4 hours**. A placement is refused when it would take their committed hours **above** that limit. Reaching the limit exactly is allowed. |
| R5 | A weekly hour limit may not be negative. Setting it to a negative number is refused. |
| R6 | A placement's status is one of **`scheduled`**, **`held`**, **`missed`**, **`cancelled`**. It starts `scheduled`. |
| R7 | Every status change is allowed **only from `scheduled`**. Anything else is refused. |

## 4. The class diagram as expected

```
  Volunteer                               Placement
+------------------------------+      +-----------------------------+
| + name                       |      | + volunteer                 |
| + hours_committed            |      | + session                   |
| - _weekly_limit              |      | - _status                   |
+------------------------------+      +-----------------------------+
| + weekly_limit   (property)  |      | + status      (property)    |
|     refuses R5               |      | + mark_held         (R7)    |
| + hours_left()               |      | + mark_missed       (R7)    |
| + __repr__()                 |      | + cancel            (R7)    |
+------------------------------+      | + __repr__()                |
                                      +-----------------------------+

  Session                                 Program
+------------------------------+      +-----------------------------+
| + site                       |      | + volunteers                |
| + day                        |      | + sessions                  |
| + start_hour                 |      | + placements                |
| - _volunteer                 |      +-----------------------------+
+------------------------------+      | + add_volunteer()   given   |
| + volunteer      (property)  |      | + add_session()     given   |
|     refuses R3               |      | + session_report()          |
| + hours_for_volunteer()      |      | + missed_report()           |
| + description()              |      | + settle()                  |
| + __repr__()                 |      | + place()        (R3, R4)   |
+------------------------------+      +-----------------------------+
            ^
            |  is a
     +------+------+
     |             |
+--------------+  +--------------------+
| OneToOne     |  | SmallGroup         |
+--------------+  +--------------------+
| + student_name| | + subject          |
|              |  | + capacity         |
+--------------+  +--------------------+
| overrides    |  | overrides          |
|  hours_for_  |  |  hours_for_        |
|  volunteer() |  |  volunteer()       |
|  description()| |  description()     |
+--------------+  +--------------------+
```

`+` is public, `-` is non-public. `given` marks a method already written for you.

### Relationships

The only inheritance in this system is `OneToOne` and `SmallGroup` being kinds of
`Session`. **Everything else is one object holding another**, and every reference
is **one-way** — nothing points back.

| This class | holds | Direction | Why |
| --- | --- | --- | --- |
| `Placement` | a `Volunteer` and a `Session` | one-way | A placement is *about* them. Neither keeps a list of its placements; `Program` can find them by looking. |
| `Session` | a `Volunteer`, in `_volunteer` | one-way | So a session can answer "am I staffed?" on its own, which is what lets R3 be enforced here rather than somewhere else. |
| `Program` | lists of all three | one-way | The coordinator owns the collections and the rules. |
| `OneToOne`, `SmallGroup` | — | **is a** `Session` | Each is a kind of session, not a thing that has one. |

**Nothing is bidirectional, on purpose.** A `Volunteer` could have held a list of
its placements, and then every placement created or settled would have to update
two places. Instead `Program` can scan `placements` when it needs them, which is
slower and has only one copy of the truth.

**Where R3 is enforced, and why it appears twice.** The refusal itself lives in
`Session`'s `volunteer` property, next to the data it protects, so no code
anywhere can staff a session twice. `Program.place()` is where that refusal
becomes a message a user reads. You will write `place()` so that a refused
placement changes nothing — so it either asks the session whether it is free
before assigning, or lets the property refuse and handles that.

**Why `Placement` exists.** The status belongs to the pairing of a volunteer and
a session, not to either one of them. The same volunteer has a different status
on every session they take, and the same session would have a different status
for a different volunteer. There is nowhere else for it to live.

---

## 5. What you actually built (FILL IN)

**Fifteen minutes, at the end.** This is not a reflection. Sections 1 to 4 were
written before any code existed, by someone who had talked to the director but
had not built anything. You are the only person who knows how those
requirements actually turned into classes, and this is where you say so.

### 5a. The updated diagram (FILL IN)

**Copy the diagram from section 4 down here, and change it so it matches the
code you wrote.** Leave the one in section 4 alone — the point is that someone
can hold the two side by side and see what building it taught you.

Change whatever is now wrong. Add attributes and methods you added. Rename what
you renamed. Mark anything you did not build with `NOT BUILT`. If it is the same,
say so and move on; an honest "no changes" beats an invented one.

```
(your diagram here)
```

### 5b. Why each change (FILL IN)

One line per change you made above. If nothing changed, write one line saying
the diagram survived contact with the code.

| What changed | Why |
| --- | --- |
|  |  |

### 5c. Which feature request was hardest to turn into classes (FILL IN)

Point at one of the five in section 2 and say what was not obvious about it:
what the requirement did not tell you, and what you decided instead.

### 5d. One thing you would change about the design you were handed (FILL IN)

You did not choose this design. Now that you have built it, say where it is
wrong.

### 5e. What is not finished (FILL IN)

Be specific. A method name and what it does not do yet is worth more than "I ran
out of time".
