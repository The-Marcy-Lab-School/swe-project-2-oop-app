# The Homework Hub

**Four hours. On your own. No AI.**

A product developer has already talked to the Homework Hub's director, written
up what she needs, and drawn the class diagram. All of it is in
[`docs/DESIGN.md`](docs/DESIGN.md). Your job is to build it, and at the end to
say where your code turned out different from the diagram you were handed.

You are not designing this system. You are implementing a design, which is most
of what the job actually is.

## Before the clock starts

1. Clone your repo.
2. `python3 -m venv .venv` and activate it.
3. `pip install pytest`
4. Run `pytest`. You should see **2 passed, 2 skipped**.
5. Run `python src/cli.py`. The menu should appear and the volunteers should
   list. Most options will say "not written yet" — that is correct.

If any of those five steps fails, put your hand up now. Do not start until they
all work.

## The first fifteen minutes: do not type

Read `docs/DESIGN.md` sections 1 to 4. Then run `python src/cli.py`, choose
option 5, and follow what happened in the code: `cli.py` called `Program`, which
read the volunteers that `seed.py` made out of `volunteer.py`.

Fellows who start typing at minute one are the ones who run out of time at
minute 200. The design is already written; your advantage is understanding it
before you touch anything.

## What to build, in this order

Each file you open tells you how long it should take and what to do if you run
over. **Work in the order the sections are numbered.** They are ordered so that
if you run out of time, what you did finish still counts.

| # | File | About | What |
| --- | --- | --- | --- |
| 1 | `src/session.py` | 50 min | `Session`, `OneToOne`, `SmallGroup` |
| 2 | `src/session.py` | 25 min | The `volunteer` property, with rule R3 |
| 3 | `src/placement.py` | 50 min | `Placement` and its three transitions |
| 4 | `src/program.py` | 50 min | Four methods, in the order given |
| 5 | `tests/test_program.py` | 25 min | Two tests |

Then **fifteen minutes** on `docs/DESIGN.md` section 5 — where you **redraw the
class diagram as your code actually is** and say what changed — and commit.

### Files you must not edit

`src/volunteer.py` · `src/cli.py` · `src/seed.py` · `tests/test_example.py` ·
`pytest.ini` · `docs/DESIGN.md` sections 1–4

`src/volunteer.py` is worth reading twice. It is the only finished example of a
validating `@property` here, and Section 2 asks you to write one of your own.

## If you get stuck

**Work on paper for two minutes before you work on the screen.** Most of what
feels like a Python problem is a "what is supposed to happen" problem, and
`docs/DESIGN.md` answers that.

**Run the program.** `python src/cli.py` works at every stage. Anything
unwritten says so and hands you back the menu.

**Past the time on the file, move on.** A half-finished Section 3 and a finished
Section 4 beats a perfect Section 3 and nothing else. You are not marked on
finishing; you are marked on each piece you got working.

**`reference/placement.py`.** Section 3 is the one part that everything else
needs, so there is a finished copy of it in the repo. If you are more than 60
minutes into Section 3 and still stuck, copy it into `src/placement.py` and keep
going. **Using it costs you the points for Section 3 and nothing else** — every
later section still scores in full. Say so in `README.md`, in the line that asks.

Taking it when you are stuck is the right call, not a failure. Spending three
hours on one file is the failure.

## What you hand in

1. **The code**, pushed to `main`, running from a fresh clone.
2. **`pytest` passing.** The two given tests must still pass. They cover
   `volunteer.py`, which you do not touch, so if they ever go red something is
   wrong with your setup rather than your code.
3. **`docs/DESIGN.md` section 5**, filled in — including the **updated
   diagram**. Copy the one from section 4 and change it to match your code.
   Leave section 4's copy alone, so the two can be read side by side.
4. **`README.md`**, answered. Two questions, including whether you used the
   reference file.
5. **Delete `RUBRIC.md`** before you submit.

## If you finish early

Not graded. Do not start any of these until everything above is done and
committed.

1. **Add a menu command** to `src/cli.py` that calls a method you wrote, and
   check its input the way the other options do.
2. **Write a decorator.** All three methods in `placement.py` start with the
   same status check. Replace it with one decorator that refuses the call from
   the wrong status.
3. **Propose a sixth feature.** The director asked for five. Write up a sixth
   she did not ask for but would want, in the style of section 2, and show
   where it would sit in your diagram.

## Common ways this goes wrong

| Mistake | Instead |
| --- | --- |
| Typing before reading `docs/DESIGN.md` | Fifteen minutes reading saves an hour of rework |
| Working on whichever part looks interesting | Go in section order. Later sections depend on earlier ones. |
| Checking what kind of session you are holding | Each kind answers `description()` its own way. No `isinstance()`, no `type()`. |
| A refusal that prints a message and then does the thing anyway | Check first, change second. A refusal must leave everything as it was. |
| Changing a status by assigning to it | Statuses change through methods, so the rules run every time. |
| Spending an hour on the first thing that broke | Past the file's time, move on. |
| Writing all five sections, then running it | Run `python src/cli.py` after every section. |
