# Mod 2 Project: The Library of Things

**Four hours. On your own. No AI.**

## The situation

**The Library of Things** lends more than books. It lends power tools, computers, and musical instruments to the members of its neighborhood.

You have just joined the team that builds the library's lending system. The system already works: the desk can register members, check items out, take them back, and mark them lost. The code is in `src/`, its tests are in `tests/`, and its design is written down in [`docs/DESIGN.md`](docs/DESIGN.md).

**What the library is asking for now.** The director has sent the team four complaints:

> "Every item goes out for seven days, and that is wrong. A drill should be back in two days because someone else is waiting for it. A trumpet needs two weeks, because nobody learns a song in two days."
>
> "I cannot see everything we own in one place. The screen only shows me what is on the shelf."
>
> "Last week the desk marked the same loan returned twice, and then marked a returned item lost. Our records said a hammer was lost while I was looking at it."
>
> "We lent out a sander that we knew was broken."

A teammate has turned those complaints into the seven tickets below.

**Your job.** Complete the tickets in the existing code, and then update the design document so that it describes the system after your changes. You are joining a codebase that other people wrote, so read it before you change it, and follow the patterns it already uses.

## Setup steps (about 15 minutes)

1. Go to the template repository and click **"Use this template"**. Set yourself as the owner and give the repository a descriptive name. This makes your own copy.
2. Clone **your** copy to your computer.
3. Create and activate a virtual environment:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Run `pip install pytest`.
5. Run `pytest` from the project root. You should see **15 passed, 2 skipped**.
6. Run `python src/main.py`. The menu should appear, and option 1 should list five items on the shelf.

If any of those six steps fails, raise your hand now. Do not start the tickets until all six steps work.

## Read before you type (about 20 minutes)

Read `docs/DESIGN.md` first, and then read the code in this order: `src/member.py`, `src/item.py`, `src/loan.py`, `src/library.py`, `src/menu.py`, `src/sample_data.py`.

Then run `python src/main.py`, choose option 3, and check an item out as `maya@example.com`. Follow what happened in the code: `menu.py` called `Library.check_out()`, which created a `Loan`, which asked the item for its `loan_days()`.

Two files are finished examples of things the tickets ask you to write:

- `src/member.py` is a finished **validating property**. Its setter refuses a bad value by raising `ValueError`.
- `Library.check_out()` in `src/library.py` is a finished **refusal**. It checks its rules first and changes the data second, and `check_out()` in `src/menu.py` shows how the menu catches the error and prints its message.

**Every refusal in this system raises `ValueError` with a message that says why.** Your refusals must do the same.

## The tickets

Do the tickets in order. Each ticket names the time it should take. **When you pass the time on a ticket, commit what you have and move to the next ticket.** Three finished tickets score better than six half-finished tickets.

**Commit after every ticket.** If a change breaks the app and you cannot find the cause, `git restore src/` returns `src/` to your last commit.

The names in each ticket are exact. Use the same class names, method names, and parameter names, in the same order.

| # | Ticket | About | Points |
| --- | --- | --- | --- |
| 1 | Three kinds of item | 45 min | 8 |
| 2 | An instrument's family | 20 min | 4 |
| 3 | The inventory report | 30 min | 5 |
| 4 | Loans that refuse | 45 min | 6 |
| 5 | Broken items stay on the shelf | 15 min | 2 |
| 6 | Two tests | 25 min | 3 |
| 7 | Update the design document | 20 min | 2 |
| | `README.md` | | 2 |

### Ticket 1: Three kinds of item (about 45 minutes)

The library lends three kinds of item, and each kind is lent for a different number of days. Each kind also has one fact that the other kinds do not have.

In `src/item.py`, write three subclasses of `Item`:

| Class | Created with | Lent for |
| --- | --- | --- |
| `Tool` | `Tool(name, condition, is_powered)`, where `is_powered` is `True` or `False` | 2 days |
| `Computer` | `Computer(name, condition, storage_capacity)`, where `storage_capacity` is a string such as `'256 GB'` | 7 days |
| `Instrument` | `Instrument(name, condition, family)`, where `family` is `'wind'`, `'brass'`, `'percussion'`, or `'string'` | 14 days |

**Requirements:**

- Each subclass calls `super().__init__()` and stores its own attribute under the name in the table: `is_powered`, `storage_capacity`, or `family`.
- `loan_days()` returns the right number of days for each kind.
- Each subclass has its own `description()`. It returns everything `Item.description()` returns, followed by that kind's own fact. It must use the result of `Item`'s `description()` and not build the first part again.

```python
Tool('Cordless Drill', 'good', is_powered=True).description()
# Returns 'Cordless Drill (good), lent for 2 days, powered'

Tool('Claw Hammer', 'new', is_powered=False).description()
# Returns 'Claw Hammer (new), lent for 2 days, not powered'

Computer('ThinkPad Laptop', 'good', storage_capacity='256 GB').description()
# Returns 'ThinkPad Laptop (good), lent for 7 days, 256 GB storage'

Instrument('Trumpet', 'good', family='brass').description()
# Returns 'Trumpet (good), lent for 14 days, brass instrument'
```

Then, in `src/sample_data.py`, replace the seven `Item(...)` lines so that each item is created as its own kind. Keep every name and condition as it is.

- `Cordless Drill` and `Electric Sander` are powered tools, and `Claw Hammer` is a tool that is not powered.
- `ThinkPad Laptop` is a computer with `'256 GB'` of storage, and `Drawing Tablet` is a computer with `'64 GB'`.
- `Trumpet` is a `'brass'` instrument, and `Snare Drum` is a `'percussion'` instrument.

**Check your work.** Run `pytest`: the 15 given tests must still pass. Then run the app and check the trumpet out as `maya@example.com`. Its due date should now be 14 days from today, although you changed nothing in `src/loan.py`.

### Ticket 2: An instrument's family (about 20 minutes)

An instrument's family must be one of `'wind'`, `'brass'`, `'percussion'`, or `'string'`. Today, `Instrument('Kazoo', 'good', family='plastic')` would be stored without complaint.

Make `family` a validating property on `Instrument`.

**Requirements:**

- The value is stored in a non-public attribute and read through a property named `family`.
- The setter raises `ValueError`, with a message that names the bad value, for any family that is not one of the four.
- The rule is checked when an instrument is created, as well as when `family` is assigned later.
- After a refused assignment, the instrument's family is what it was before.

### Ticket 3: The inventory report (about 30 minutes)

The director wants to see everything the library owns in one place, whether or not it is on the shelf.

In `src/library.py`, write a method `inventory_report()` on `Library`. Then add a menu option named `Inventory report` to `src/menu.py` that prints each line of the report.

**Requirements:**

- `inventory_report()` takes no arguments and **returns a list of strings**, one for each item in the catalog, in catalog order. It does not print.
- Each string is the item's description, followed by ` -- on loan` or ` -- on the shelf`.
- The method works for every kind of item without checking which kind it has. It contains no `isinstance()` and no `type()`.
- The new menu option calls `inventory_report()` and prints each line. `Exit` stays the last option.

```python
library.inventory_report()[0]
# Returns 'Cordless Drill (good), lent for 2 days, powered -- on loan'
```

This ticket does not need tickets 1 and 2. If your subclasses are not finished, the report still works for plain `Item` objects.

### Ticket 4: Loans that refuse (about 45 minutes)

A loan's status should only ever change once: from `'checked_out'` to `'returned'`, or from `'checked_out'` to `'lost'`. Today nothing stops `return_item()` or `mark_lost()` from running on a loan that is already returned or already lost. The status-by-method table in `docs/DESIGN.md` section 4 shows each case that needs to change.

This ticket has two parts. Finish and commit part A before you start part B.

**Part A (about 25 minutes, 4 points).** In `src/loan.py`, make `return_item()` and `mark_lost()` refuse unless the loan's status is `'checked_out'`.

**Requirements:**

- Each method raises `ValueError` when the status is not `'checked_out'`, with a message that says what the loan's status already is.
- After a refusal, the status is what it was before.
- Both methods still work on a loan that is `'checked_out'`.

**Check your work.** Run the app, choose `Return an item`, and return loan `501`, which is already returned. The menu should print your message and keep running, because `menu.py` already catches `ValueError`.

**Part B (about 20 minutes, 2 points).** Both methods now begin with the same check. Write one decorator named `requires_checked_out` in `src/loan.py` that performs the check, apply it to both methods, and remove the repeated check from inside them. The behavior from part A must not change.

### Ticket 5: Broken items stay on the shelf (about 15 minutes)

The library must never lend an item whose condition is `'broken'`. Today the Electric Sander is broken and can be checked out.

In `src/library.py`, make `Library.check_out()` refuse a broken item.

**Requirements:**

- `check_out()` raises `ValueError` for an item whose condition is `'broken'`, with a message that names the item.
- A refused checkout creates no loan, and the item stays on the shelf.
- Items in any other condition are lent as before.

### Ticket 6: Two tests (about 25 minutes)

In `tests/test_refusals.py`, write the two tests that are named there. Both tests are about **one refusal that you wrote** in ticket 2, 4, or 5.

**Requirements:**

- The first test proves that the refusal raises `ValueError`.
- The second test proves that the refusal changed nothing.
- Both tests pass, and each test's name says what it proves.

`tests/test_member.py` shows the pattern, and `tests/conftest.py` lists the fixtures you can use.

### Ticket 7: Update the design document (about 20 minutes)

`docs/DESIGN.md` describes the system before your tickets. Update it so that a new teammate could read it and trust it.

**Requirements:**

- **Sections 1 to 4 match the code you wrote.** Edit them in place. At the least, the class diagram and section 2 need your new classes and your new method, and the status-by-method table needs your refusals. If you did not finish a ticket, leave its part of the document as it was.
- **Section 5 names one thing about the design that you think is wrong**, what could go wrong because of it, and what you would change.

## Files you must not edit

`tests/conftest.py` · `tests/test_member.py` · `tests/test_item.py` · `tests/test_loan.py` · `tests/test_library.py` · `pytest.ini`

The given tests check that the system still does what it did before your tickets. They pass now, and they must pass when you submit. If one of them fails after a change, your change broke something that used to work.

## If you get stuck

**Work on paper for two minutes before you work on the screen.** A problem that looks like a Python problem is often a question about what is supposed to happen, and the ticket or `docs/DESIGN.md` answers that question.

**Run `pytest` and `python src/main.py` after every ticket.** A mistake is easiest to find while you still remember what you changed.

**Read the error from the bottom up.** The last line says what went wrong, and the lines above it say where.

**Tickets 3, 4, and 5 do not need tickets 1 and 2.** If the subclasses are taking too long, commit what you have and move on.

## What you hand in

1. **The code**, pushed to `main` in your own copy of the repository, and working from a fresh clone.
2. **`pytest` passing**: the 15 given tests and your 2 tests.
3. **`docs/DESIGN.md`**, updated as ticket 7 describes.
4. **`README.md`**, with all four answers filled in. The headings are already in the file. Questions 3 and 4 are the only record of how you worked, so answer them with specifics.

## If you finish early (OPTIONAL)

**None of this is graded.** Do not start it until every ticket is done and committed.

1. **Add an instrument from the menu.** Add a menu option that asks for a name, a condition, and a family, and adds the instrument to the catalog. When the family is refused, print the reason and keep the menu running.
2. **One decorator for any status.** Write a decorator that takes the required status as an argument, such as `@requires_status('checked_out')`.
3. **Propose a next request.** Write up one request the director has not made but would want, in the style of the requests at the top of `docs/DESIGN.md`, and say which classes it would change.

## Common ways this goes wrong

| Mistake | What to do instead |
| --- | --- |
| Changing code before reading it | Read `docs/DESIGN.md` and the six source files first. Every ticket changes code that other code depends on. |
| Using different names from the ticket | Copy each class, method, and parameter name exactly. Other code calls these names. |
| A refusal that prints a message and returns | Raise `ValueError` with the message. The menu already catches it and prints it. |
| A refusal that changes the data and then raises | Check the rule **first**, and change the data **second**. After a refusal, every value must be what it was before. |
| Changing a status by assigning to it, as in `loan._status = 'returned'` | Call `loan.return_item()`. A status changes through its methods so that the rule runs every time. |
| Spending an hour on the first thing that broke | When you pass the time on a ticket, commit what you have and move to the next ticket. |

## Rubric: 32 points

**Each ticket is marked on its own.** No points are withheld from one ticket because another ticket is unfinished. Nothing is marked that is not on this list.

### Ticket 1: three kinds of item (8 points)

| Points | For |
| --- | --- |
| 3 | `Tool`, `Computer`, and `Instrument` each inherit from `Item`, call `super().__init__()`, and store their own attribute |
| 2 | `loan_days()` returns 2 for a tool, 7 for a computer, and 14 for an instrument |
| 2 | Each subclass's `description()` uses the result of `Item`'s `description()` and adds that kind's own fact |
| 1 | `sample_data.py` creates each of the seven items as its own kind, and the given tests still pass |

### Ticket 2: an instrument's family (4 points)

| Points | For |
| --- | --- |
| 1 | `family` is a property over a non-public attribute |
| 3 | The setter raises `ValueError` for a family outside the four, names the bad value, runs when an instrument is created, and leaves the old value in place |

### Ticket 3: the inventory report (5 points)

| Points | For |
| --- | --- |
| 2 | `inventory_report()` returns one string per item, each holding the item's description, **with no `isinstance()` and no `type()`** |
| 1 | Each string says whether the item is on loan or on the shelf |
| 2 | A menu option named `Inventory report` prints the report, and `Exit` still works |

### Ticket 4: loans that refuse (6 points)

| Points | For |
| --- | --- |
| 3 | Part A: `return_item()` and `mark_lost()` each raise `ValueError` from any status other than `'checked_out'`, and the message says what the status already is |
| 1 | Part A: after a refusal, the status is what it was before |
| 2 | Part B: one `requires_checked_out` decorator performs the check for both methods, and neither method repeats it |

### Ticket 5: broken items stay on the shelf (2 points)

| Points | For |
| --- | --- |
| 2 | `check_out()` raises `ValueError` for a broken item, names the item, and creates no loan |

### Ticket 6: two tests (3 points)

| Points | For |
| --- | --- |
| 2 | Two passing tests about a refusal you wrote: one proves it raises, and one proves it changed nothing |
| 1 | The 15 given tests still pass |

### Ticket 7: the design document (2 points)

| Points | For |
| --- | --- |
| 1 | Sections 1 to 4 match the code you wrote |
| 1 | Section 5 names one thing about the design that you think is wrong, what could go wrong because of it, and what you would change |

### `README.md` (2 points)

| Points | For |
| --- | --- |
| 1 | **Questions 1 and 2:** the app runs from the commands you give, and your account of what works matches what we find |
| 1 | **Questions 3 and 4:** a specific answer about how you worked, such as an order you changed and why, or one problem and what you did about it |

### Craft (applied across the whole project)

| Points | For |
| --- | --- |
| −1 to −3 | `main` does not run from a fresh clone; dead or commented-out code left behind; a refusal message a user could not understand; names that do not say what they hold |

### What is not marked

- **How much you finished.** Only what works is marked, ticket by ticket.
- **Style beyond readability.** A long, obvious method is as good as a short one.
- **The "If you finish early" list.**
