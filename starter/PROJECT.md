# The Homework Hub

**Four hours. On your own. No AI.**

## The situation

**The Homework Hub** is a fictional after-school tutoring program. Its director
runs homework help at two community centers and three school cafeterias — about
forty volunteers and a couple of hundred kids over a term — and the whole thing
is tracked in a group chat and on a clipboard.

**The problem the director needs solved.** Two things go wrong constantly:

- **Volunteers get double-booked.** Two people think they have the same Wednesday
  slot, or nobody does, and twelve kids turn up to a session with no adult.
- **Volunteers burn out.** The ones who say yes to everything quit within weeks,
  and when they go the program loses them *and* all of their students at once.

The director is not asking for an app. They are asking for something that will
not let them double-book a session and will not let them overload a volunteer.

**What you have been given.** A product developer has already interviewed the
director. They turned what the director said into five numbered feature
requests, wrote every rule down as a number, and drew a class diagram showing
how they expect it to be built. All of that is in [`docs/DESIGN.md`](docs/DESIGN.md), sections 1 to 4.

**Your job.** Translate those requirements into working Python. Then, at the end,
**update the design document** so it describes the system you actually built
rather than the one the product developer imagined.

You are not designing this system. You are implementing someone else's design and
reporting back on what it turned out to be — which is most of what the job
actually is.

## Setup steps (about 15 minutes)

1. Go to the template repository and click **"Use this template"**. Set
   yourself as the owner and give it a descriptive name. This makes your own
   copy — you are not working in the template.
2. Clone **your** copy down to your computer.
3. Create and activate a virtual environment:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. `pip install pytest`
5. Run `pytest` from the project root. You should see **2 passed, 2 skipped**.
6. Run `python src/cli.py`. The menu should appear and the four volunteers
   should list. Most options will say "not written yet" — that is correct, and
   it is what you are here to change.

If any of those six steps fails, put your hand up now. Do not start the work
until all six work.

## Read before you type

Read `docs/DESIGN.md` sections 1 to 4. Then run `python src/cli.py`, choose
option 5, and follow what just happened in the code: `cli.py` called `Program`,
which read the volunteers that `seed.py` built out of `volunteer.py`.

The design is already made. Understanding it before you touch anything is your
whole advantage.

## What to build

**Sections build on each other, so do them in this order.** Each file tells you
how long it should take and what to do if you run over.

| # | File | About | What to write |
| --- | --- | --- | --- |
| 1 | `src/session.py` | 50 min | `Session`, plus `OneToOne` and `SmallGroup` |
| 2 | `src/session.py` | 25 min | The `volunteer` property: **refuse a second volunteer on a session that already has one** |
| 3 | `src/placement.py` | 50 min | `Placement`, and three methods that each **refuse unless the status is still `scheduled`** |
| 4 | `src/program.py` | 50 min | Four methods, in the order they appear in the file |
| 5 | `tests/test_program.py` | 25 min | Two tests |

Then **15 minutes** on `docs/DESIGN.md` section 5, where you update the class
diagram to match the code you wrote and say what changed.

Every rule has a number — R1 to R7 — and they are all listed in
`docs/DESIGN.md` **section 3**. The files point you at the ones they need.

### Files you must not edit

`src/volunteer.py` · `src/cli.py` · `src/seed.py` · `tests/test_example.py` ·
`pytest.ini` · `docs/DESIGN.md` sections 1 to 4

**Read `src/volunteer.py` twice.** It is the only finished example of a
validating `@property` in this repo, and Section 2 asks you to write one of your
own.

## If you get stuck

**Work on paper for two minutes before you work on the screen.** Most of what
feels like a Python problem is a "what is supposed to happen" problem, and
`docs/DESIGN.md` answers that.

**Run `python src/cli.py` after you finish each section**, and any time you are
not sure something works. It runs at every stage, including right now before you
have written anything: whatever is not written yet prints "not written yet" and
hands you back the menu, so nothing you have left for later can crash it.

Running it after each section is how you catch a mistake while you still
remember what you were doing. Fellows who write all five sections and run it for
the first time at the end are debugging five things at once.

**Past the time on the file, move on.** A half-finished Section 3 plus a
finished Section 4 beats a perfect Section 3 and nothing else.

### The reference file

If you are 60 to 70 minutes into **Section 3** and still cannot get it working:
write in `README.md` what you did get working, then copy
`reference/placement.py` into `src/placement.py` and carry on.

It costs you Section 3's points and nothing else. Every later section still
scores in full. Taking it when you are stuck is the right call; spending three
hours on one file is not.

Sections 1, 2, 4 and 5 have no reference file.

## What you hand in

1. **The code**, pushed to `main` in your own copy of the repo, and working
   from a fresh clone of it.
2. **`pytest` passing.** The two given tests must still pass **even after you
   add your code**. They cover `volunteer.py`, which you do not touch, so if they
   ever go red something is wrong with your setup rather than your code.
3. **`docs/DESIGN.md` section 5**, which is three things and nothing that
   `README.md` already asks:
   - **5a**, the **updated diagram** — copy the one from section 4 and add your
     updates to it. You are not drawing a new one. Leave section 4's copy alone
     so the two can be read side by side.
   - **5b**, why each thing changed.
   - **5c**, **one thing about the design you would change**, and why.
4. **`README.md`**, all five answers filled in. **It is worth 2 points.** The
   headings are already in the file; replace the italic prompt under each one. A
   sentence or a few bullets each is plenty.

   | # | Question | What a complete answer looks like |
   | --- | --- | --- |
   | 1 | How do I run it? | The exact commands, from a fresh clone, in order |
   | 2 | What works, and what does not? | Section by section. "Sections 1 and 3 work, Section 4 does the reports but not `place()`" is a full answer. Naming a method that does not work yet earns more than "I ran out of time". |
   | 3 | Did you use `reference/placement.py`? | Yes or no. If yes, roughly when, and what you had working by then. |
   | 4 | What order did you build in, and did you change your mind? | Whether you went 1 to 5 as written, and what made you go back or jump ahead if you did |
   | 5 | What was the hardest part, and how did you work it out? | The bug, the misread rule, or the thing you could not picture — and what you actually did about it. Rereading the design doc, drawing it, printing values, and starting a method over all count. |

   Questions 4 and 5 are the only place anyone sees **how** you worked rather
   than what you produced, so answer them specifically. "It was hard but I
   worked it out" earns nothing.
5. **Delete `RUBRIC.md`** before you submit.

## If you finish early (OPTIONAL)

**None of this is graded.** Do not start any of it until everything above is
done and committed.

1. **Add a menu command** to `src/cli.py` that calls a method you wrote, and
   check its input the way the other options do.
2. **Write a decorator.** All three methods in `placement.py` begin with the same
   status check. Replace it with one decorator that refuses the call when the
   status is wrong.
3. **Propose a sixth feature.** The director asked for five. Write up a sixth
   they did not ask for but would want, in the style of `docs/DESIGN.md`
   section 2, and show where it would sit in your diagram.

## Common ways this goes wrong

| Mistake | What to do instead |
| --- | --- |
| Writing code before reading `docs/DESIGN.md` | Read sections 1 to 4 first. You cannot implement a design you have not read, and nothing in the build is guesswork. |
| Starting with whichever section looks most interesting | Go 1, 2, 3, 4, 5. Section 4 calls the code you write in Sections 1 and 3. |
| In `session_report()`, asking **which kind** of session you are holding — `if isinstance(session, OneToOne): ... elif isinstance(session, SmallGroup): ...` | Just call `session.description()`. `OneToOne` and `SmallGroup` each have their own version, so each one answers correctly without being asked what it is. If you are checking the type, Section 1 was wasted. |
| A refusal that prints a message and then does the thing anyway | Check the rule **first**, change the data **second**. After a refusal, every value must be exactly what it was before. |
| Changing a status by assigning to it — `placement._status = "held"` | Call `placement.mark_held()`. Statuses change through methods so the rule runs every time. That is also why `status` has no setter. |
| Spending an hour on the first thing that broke | Past the time written on the file, note where you got to and move to the next section. |
