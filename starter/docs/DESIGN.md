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

## 3. The rules, as numbers

| # | Rule |
| --- | --- |
| R1 | A one-to-one session commits the volunteer for **1 hour**. |
| R2 | A small group session commits the volunteer for **2 hours**. |
| R3 | A session takes **exactly one** volunteer. A second is refused. |
| R4 | A volunteer's weekly hour limit is set per volunteer. The seeded ones are **4 hours**. |
| R5 | A weekly hour limit may not be negative. Setting it to a negative number is refused. |
| R6 | A placement's status is one of **`scheduled`**, **`held`**, **`missed`**, **`cancelled`**. It starts `scheduled`. |
| R7 | Every status change is allowed **only from `scheduled`**. Anything else is refused. |

## 4. The class diagram as expected

```
        Volunteer                         Session
  +-------------------+            +----------------------+
  | + name            |            | + site               |
  | - _weekly_limit   |            | + day                |
  | + hours_committed |            | + start_hour         |
  +-------------------+            | - _volunteer         |
  | + weekly_limit    |            +----------------------+
  |   (property, R5)  |            | + volunteer          |
  +-------------------+            |   (property, R3)     |
           ^                       | + hours_for_volunteer|
           |                       | + description        |
           |                       +----------------------+
           |                             ^          ^
           |                             |          |
           |                      OneToOne          SmallGroup
           |                   + student_name       + subject
           |                                        + capacity
           |                             |          |
           |                             |          |
           |        Placement            |          |
           |   +--------------------+    |          |
           +---| + volunteer        |<---+----------+
               | + session          |
               | - _status          |
               +--------------------+
               | + status (property)|
               | + mark_held   (R7) |
               | + mark_missed (R7) |
               | + cancel      (R7) |
               +--------------------+
                         ^
                         |
                      Program
               +--------------------+
               | + volunteers       |
               | + sessions         |
               | + placements       |
               +--------------------+
               | + session_report   |
               | + missed_report    |
               | + settle           |
               | + place  (R3, R4)  |
               +--------------------+
```

`+` is public, `-` is non-public.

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
