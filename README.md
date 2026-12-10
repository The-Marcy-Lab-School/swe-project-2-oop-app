# Mod 2 Object-Oriented Programming Project: The Library of Things

**Four hours. On your own. No third-party AI but you can use the GitBook / Lessons in the LMS + Tutor Mode**

Welcome to your Object-Oriented Programming Project! You've learned how to create and design class systems, enforce rules through refusals, and write sophisticated re-usable logic with higher-order functions and decorators. Now it is time to apply those skill to build a new project!

Unlike your Mod 1 Project, you will not be building this from scratch. Once you land your first job, you will almost certainly be dropped into a codebase, be asked to understand it, and then be tasked with adding to it. That is what you will be doing here today. In this repository is an existing and functional "Library of Things" CLI application and you will have 5 hours to add new features as requested by the stakeholder.

This is Part 1 of your assessment for Module 2. After completing this project you will complete a Yoodli Interview with three parts:

1. Explain core concepts about Object-Oriented Programming
2. Explain elements of the project you are building here
3. Reason about code that you haven't seen before

You can do this!

**Table of Contents:**

- [The situation](#the-situation)
- [Setup steps (about 15 minutes)](#setup-steps-about-15-minutes)
- [Read before you type (about 20 minutes)](#read-before-you-type-about-20-minutes)
  - [Files you must not edit](#files-you-must-not-edit)
  - [If you get stuck](#if-you-get-stuck)
  - [What you hand in](#what-you-hand-in)
  - [If you finish early (OPTIONAL)](#if-you-finish-early-optional)
  - [Common ways this goes wrong](#common-ways-this-goes-wrong)
- [The tickets](#the-tickets)
  - [Ticket 1: Three kinds of item (about 45 minutes)](#ticket-1-three-kinds-of-item-about-45-minutes)
  - [Ticket 2: An instrument's family (about 20 minutes)](#ticket-2-an-instruments-family-about-20-minutes)
  - [Ticket 3: The inventory report (about 30 minutes)](#ticket-3-the-inventory-report-about-30-minutes)
  - [Ticket 4: Loans that refuse (about 45 minutes)](#ticket-4-loans-that-refuse-about-45-minutes)
  - [Ticket 5: Broken items stay on the shelf (about 15 minutes)](#ticket-5-broken-items-stay-on-the-shelf-about-15-minutes)
  - [Ticket 6: Two tests (about 25 minutes)](#ticket-6-two-tests-about-25-minutes)
  - [Ticket 7: Update the design document (about 20 minutes)](#ticket-7-update-the-design-document-about-20-minutes)
- [Rubric: 40 points](#rubric-40-points)
  - [Ticket 1: three kinds of item (10 points)](#ticket-1-three-kinds-of-item-10-points)
  - [Ticket 2: an instrument's family (5 points)](#ticket-2-an-instruments-family-5-points)
  - [Ticket 3: the inventory report (6 points)](#ticket-3-the-inventory-report-6-points)
  - [Ticket 4: loans that refuse (8 points)](#ticket-4-loans-that-refuse-8-points)
  - [Ticket 5: broken items stay on the shelf (3 points)](#ticket-5-broken-items-stay-on-the-shelf-3-points)
  - [Ticket 6: two tests (4 points)](#ticket-6-two-tests-4-points)
  - [Ticket 7: the design document (4 points)](#ticket-7-the-design-document-4-points)
  - [Craft (applied across the whole project)](#craft-applied-across-the-whole-project)
  - [What is not marked](#what-is-not-marked)

## The situation

**The Library of Things** lends more than books. It lends power tools, computers, and musical instruments to the members of its neighborhood.

You have just joined the team that builds the library's lending system. The system already works: the desk can register members, check items out, take them back, and mark them lost. The code is in `src/`, its tests are in `tests/`, and its design is written down in [`docs/DESIGN.md`](docs/DESIGN.md).

**What the library is asking for now.** The director has sent the team four complaints:

> "Every item goes out for five days, and that is wrong. A drill should be back in two days because someone else is waiting for it. A trumpet needs two weeks, because nobody learns a song in two days."
>
> "I cannot see everything we own in one place. The screen only shows me what is on the shelf."
>
> "Last week the desk marked the same loan returned twice, and then marked a returned item lost. Our records said a hammer was lost while I was looking at it."
>
> "We lent out a sander that we knew was broken."

A teammate has turned those complaints into the seven tickets below.

**Your job.** Complete the tickets in the existing code, and then update the design document so that it describes the system after your changes. You are joining a codebase that other people wrote, so read it before you change it, and follow the patterns it already uses.

## Setup steps (about 15 minutes)

1. Accept this project in the LMS, the same way you accept an assignment.
2. Clone your repository in `development/mod-2` and then `cd` into it. Set up your virtual environment and make a draft branch before you start.

   ```sh
   git clone [your_repo]
   cd [your_repo]
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   git checkout -b draft
   ```

3. Run `pytest`. You should see **41 failed, 22 passed**. The 41 failing tests are the tests for tickets 1 to 5, which you have not started. The 22 passing tests check what the system already does.
4. Run `python src/main.py`. The menu should appear, and option 1 should list five items on the shelf.

If any of those four steps fails, raise your hand now. Do not start the tickets until all four steps work.

**Every test is yours to run.** `pytest` runs all of them. To run the tests for one ticket, pass its number: `pytest -k t1` runs the tests for ticket 1.

## Read before you type (about 20 minutes)

Read `docs/DESIGN.md` first, and then read the code in this order:

1. `src/member.py`
2. `src/item.py`
3. `src/loan.py`
4. `src/library.py`
5. `src/menu.py`
6. `src/sample_data.py`.

Then run `python src/main.py`, choose option 3, and check an item out as `maya@example.com`. Follow what happened in the code: `menu.py` called `Library.check_out()`, which created a `Loan`, which asked the item for its `loan_days()`.

Two files are finished examples of things the tickets ask you to write:

- `src/member.py` is a finished **validating property**. Its setter refuses a bad value by raising `ValueError`.
- `Library.check_out()` in `src/library.py` is a finished **refusal**. It checks its rules first and changes the data second, and `check_out()` in `src/menu.py` shows how the menu catches the error and prints its message.

**Every refusal in this system raises `ValueError` with a message that says why.** Your refusals must do the same.

### Files you must not edit

Everything in `tests/`, and `conftest.py`, `pytest.ini`, and `requirements.txt`.

`tests/` is replaced with the project's own copy when your work is graded, so a change you make there is lost. The 22 tests that pass now check that the system still does what it did before your tickets, and they must still pass when you submit. If one of them fails after a change, your change broke something that used to work.

### If you get stuck

**Work on paper for two minutes before you work on the screen.** A problem that looks like a Python problem is often a question about what is supposed to happen, and the ticket or `docs/DESIGN.md` answers that question.

**Run `pytest` and `python src/main.py` after every ticket.** A mistake is easiest to find while you still remember what you changed. While you work on one ticket, `pytest -k t3` runs only the tests for ticket 3.

**Read the error from the bottom up.** The last line says what went wrong, and the lines above it say where.

**Read a failing test by its name and its sentence.** The test's name says what should be true. Under the name, a ticket test prints one sentence that says what was expected and what happened instead. In the other tests, the line that starts with `E` says what happened, and `DID NOT RAISE ValueError` means the test expected your code to refuse something and your code did not refuse it.

**Tickets 3, 4, and 5 do not need tickets 1 and 2.** If the subclasses are taking too long, commit what you have and move on.

### What you hand in

1. **The code**, committed and pushed on your `draft` branch:

   ```sh
   git add -A
   git commit -m "your message"
   git push
   ```

2. **A pull request** from `draft` into `main`, opened to your instructor.
3. **Your two tests** in `my_tests/`, as ticket 6 describes.
4. **`docs/DESIGN.md`**, updated as ticket 7 describes.

### If you finish early (OPTIONAL)

**None of this is graded.** Do not start it until every ticket is done and committed.

1. **Add an instrument from the menu.** Add a menu option that asks for a name, a condition, and a family, and adds the instrument to the catalog. When the family is refused, print the reason and keep the menu running.
2. **One decorator for any status.** Write a decorator that takes the required status as an argument, such as `@requires_status('checked_out')`.
3. **Propose a next request.** Write up one request the director has not made but would want, in the style of the requests at the top of `docs/DESIGN.md`, and say which classes it would change.

### Common ways this goes wrong

| Mistake                                                                 | What to do instead                                                                                                 |
| ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Changing code before reading it                                         | Read `docs/DESIGN.md` and the six source files first. Every ticket changes code that other code depends on.        |
| Using different names from the ticket                                   | Copy each class, method, and parameter name exactly. Other code calls these names.                                 |
| A refusal that prints a message and returns                             | Raise `ValueError` with the message. The menu already catches it and prints it.                                    |
| A refusal that changes the data and then raises                         | Check the rule **first**, and change the data **second**. After a refusal, every value must be what it was before. |
| Changing a status by assigning to it, as in `loan._status = 'returned'` | Call `loan.return_item()`. A status changes through its methods so that the rule runs every time.                  |
| Spending an hour on the first thing that broke                          | When you pass the time on a ticket, commit what you have and move to the next ticket.                              |

## The tickets

Do the tickets in order. Each ticket names the time it should take. **When you pass the time on a ticket, commit what you have and move to the next ticket.**

**Commit after every ticket.** If a change breaks the app and you cannot find the cause, `git restore src/` returns `src/` to your last commit.

The names in each ticket are exact. Use the same class names, method names, and parameter names, in the same order.

| #   | Ticket                         | About  | Points |
| --- | ------------------------------ | ------ | ------ |
| 1   | Three kinds of item            | 45 min | 10     |
| 2   | An instrument's family         | 20 min | 5      |
| 3   | The inventory report           | 30 min | 6      |
| 4   | Loans that refuse              | 45 min | 8      |
| 5   | Broken items stay on the shelf | 15 min | 3      |
| 6   | Two tests                      | 25 min | 4      |
| 7   | Update the design document     | 20 min | 4      |

### Ticket 1: Three kinds of item (about 45 minutes)

**Skills Assessed:**

- Writing a subclass
- Reusing the parent class's methods
- Overriding a method
- Creating instances of a subclass

The library lends three kinds of item, and each kind is lent for a different number of days. Each kind also has one fact that the other kinds do not have.

In `src/item.py`, write three subclasses of `Item`:

| Class        | Created with                                                                                                | Lent for |
| ------------ | ----------------------------------------------------------------------------------------------------------- | -------- |
| `Tool`       | `Tool(name, condition, is_powered)`, where `is_powered` is `True` or `False`                                | 2 days   |
| `Computer`   | `Computer(name, condition, storage_capacity)`, where `storage_capacity` is a string such as `'256 GB'`      | 7 days   |
| `Instrument` | `Instrument(name, condition, family)`, where `family` is `'wind'`, `'brass'`, `'percussion'`, or `'string'` | 14 days  |

**Requirements:**

- Each subclass stores `name` and `condition` without repeating the assignments that `Item.__init__()` already makes
- Each subclass stores its own attribute using the exact names listed in the table: `is_powered`, `storage_capacity`, or `family`.
- `loan_days()` returns the right number of days for each kind.
- Each subclass has its own `description()`. It returns everything `Item.description()` returns, followed by that kind's own fact. It must use the result of `Item`'s `description()` and not build the first part again.

```python
Tool('Cordless Drill', 'good', is_powered=True).description()
# Returns 'Cordless Drill (good), loan period: 2 days, powered'

Tool('Claw Hammer', 'new', is_powered=False).description()
# Returns 'Claw Hammer (new), loan period: 2 days, not powered'

Computer('ThinkPad Laptop', 'good', storage_capacity='256 GB').description()
# Returns 'ThinkPad Laptop (good), loan period: 7 days, 256 GB storage'

Instrument('Trumpet', 'good', family='brass').description()
# Returns 'Trumpet (good), loan period: 14 days, brass instrument'
```

Then, in `src/sample_data.py`, replace the seven `Item(...)` lines so that each item is created as its own kind. Keep every name and condition as it is. Use the following subclasses:

- `Cordless Drill` and `Electric Sander` are powered tools, and `Claw Hammer` is a tool that is not powered.
- `ThinkPad Laptop` is a computer with `'256 GB'` of storage, and `Drawing Tablet` is a computer with `'64 GB'`.
- `Trumpet` is a `'brass'` instrument, and `Snare Drum` is a `'percussion'` instrument.

**Check your work.** Run `pytest -k t1`: every ticket 1 test should pass. Then run `pytest`: the 22 tests that passed before you started must still pass. Then run the app and check the trumpet out as `maya@example.com`. Its due date should now be 14 days from today, although you changed nothing in `src/loan.py`.

---

### Ticket 2: An instrument's family (about 20 minutes)

**Skills Assessed:**

- Writing a property
- Refusing a value that breaks a rule
- Writing an error message that says why
- Enforcing a rule when an object is created
- Leaving the data unchanged after a refusal

An instrument's family must be one of `'wind'`, `'brass'`, `'percussion'`, or `'string'`. Today, `Instrument('Kazoo', 'good', family='plastic')` would be stored without complaint.

Make `family` a validating property on `Instrument`.

**Requirements:**

- The value is stored in a non-public attribute and read through a property named `family`.
- The setter raises `ValueError`, with a message that names the bad value, for any family that is not one of the four.
- The rule is checked when an instrument is created, as well as when `family` is assigned later.
- After a refused assignment, the instrument's family is what it was before.

**Check your work.** Run `pytest -k t2`.

---

### Ticket 3: The inventory report (about 30 minutes)

**Skills Assessed:**

- Returning data instead of printing it
- Reusing existing code
- Using polymorphism
- Adding a feature to existing code
- Keeping existing behavior working

The director wants to see everything the library owns in one place, whether or not it is on the shelf.

In `src/library.py`, write a method `inventory_report()` on `Library`. Then add a menu option named `Inventory report` to `src/menu.py` that prints each line of the report.

**Requirements:**

- `inventory_report()` takes no arguments and **returns a list of strings**, one for each item in the catalog, in catalog order. It does not print.
- Each string is the item's description, followed by ` -- on loan` or ` -- on the shelf`.
- The method works for every kind of item without checking which kind it has. It contains no `isinstance()` and no `type()`.
- The new menu option calls `inventory_report()` and prints each line. `Exit` stays the last option.

```python
library.inventory_report()[0]
# Returns 'Cordless Drill (good), loan period: 2 days, powered -- on loan'
```

**Check your work.** Run `pytest -k t3`, and then run the app and choose your new option.

This ticket does not need tickets 1 and 2. If your subclasses are not finished, the report still works for plain `Item` objects.

---

### Ticket 4: Loans that refuse (about 45 minutes)

**Skills Assessed:**

- Refusing an action that breaks a rule
- Writing an error message that says why
- Leaving the data unchanged after a refusal
- Keeping existing behavior working
- Writing a decorator
- Applying a decorator
- Removing repeated code

A loan's status should only ever change once: from `'checked_out'` to `'returned'`, or from `'checked_out'` to `'lost'`. Today nothing stops `return_item()` or `mark_lost()` from running on a loan that is already returned or already lost.

This ticket has two parts. Finish and commit part A before you start part B.

**Part A (about 25 minutes, 5 points).** In `src/loan.py`, make `return_item()` and `mark_lost()` refuse unless the loan's status is `'checked_out'`.

**Requirements:**

- Each method raises `ValueError` when the status is not `'checked_out'`, with a message that says what the loan's status already is.
- After a refusal, the status is what it was before.
- Both methods still work on a loan that is `'checked_out'`.

**Check your work.** Run `pytest -k t4`: every test should pass except the one about the decorator, which is part B. Then run the app, choose `Return an item`, and return loan `501`, which is already returned. The menu should print your message and keep running, because `menu.py` already catches `ValueError`.

**Part B (about 20 minutes, 3 points).** Both methods now begin with the same check. Write one decorator named `requires_checked_out` in `src/loan.py` that performs the check, apply it to both methods, and remove the repeated check from inside them. The behavior from part A must not change.

**Check your work.** Run `pytest -k t4` after part B. If a test that passed after part A fails now and you cannot find the cause, `git restore src/loan.py` returns the file to your part A commit, and part A still earns its points.

---

### Ticket 5: Broken items stay on the shelf (about 15 minutes)

**Skills Assessed:**

- Refusing an action that breaks a rule
- Writing an error message that says why
- Leaving the data unchanged after a refusal

The library must never lend an item whose condition is `'broken'`. Today the Electric Sander is broken and can be checked out.

In `src/library.py`, make `Library.check_out()` refuse a broken item.

**Requirements:**

- `check_out()` raises `ValueError` for an item whose condition is `'broken'`, with a message that names the broken item.
- A refused checkout creates no loan, and the item stays on the shelf.
- Items in any other condition are lent as before.

**Check your work.** Run `pytest -k t5`.

---

### Ticket 6: Two tests (about 25 minutes)

**Skills Assessed:**

- Testing that code raises an error
- Testing that a refusal changed nothing
- Testing your own code
- Naming a test for what it proves

In `my_tests/test_refusals.py`, write the two tests that are named there. Both tests are about **one refusal that you wrote** in ticket 2, 4, or 5. You choose which refusal to test!

**Requirements:**

- The first test uses `pytest.raises(ValueError)` to prove that the refusal raises `ValueError`.
- The second test proves that the refusal changed nothing.
- Both tests pass, and each test's name says what it proves.

`tests/test_member.py` shows the pattern, and `conftest.py` lists the fixtures you can use.

Run your tests with:

```sh
pytest my_tests
```

> Your tests go in `my_tests/` rather than `tests/` because `tests/` is replaced with the project's own tests when your work is graded, so anything you write there is lost.

---

### Ticket 7: Update the design document (about 20 minutes)

**Skills Assessed:**

- Updating a class diagram
- Describing what each class owns and does
- Documenting the rules the code enforces
- Critiquing a design

`docs/DESIGN.md` describes the system before your tickets. Update it so that a new teammate could read it and trust it.

**Requirements:**

- **Sections 1 to 4 match the code you wrote.** Edit them in place. At the least, the class diagram and section 2 need your new classes and your new method. If you did not finish a ticket, leave its part of the document as it was.
- **The status-by-method table in section 4 is corrected.** After ticket 4, that table is wrong: it says that nothing refuses `return_item()` or `mark_lost()` on a loan that is already `'returned'` or `'lost'`. Rewrite each entry so that it says what your code does now.
- **Section 5 names one thing about the design that you think is wrong**, what could go wrong because of it, and what you would change.

## Rubric: 40 points

**Each row is one point, and each ticket is marked on its own.** A row earns its point when the code does what the row says. The tests in `tests/` check most rows of tickets 1 to 5, so a passing ticket test is a row earned. The rows about how the code is written, such as reusing `Item.__init__()`, are marked by reading your code, and so are tickets 6 and 7. No points are withheld from one ticket because another ticket is unfinished. Nothing is marked that is not on this list.

### Ticket 1: three kinds of item (10 points)

| Point | For                                                                                                                 | Skills                             |
| ----- | ------------------------------------------------------------------------------------------------------------------- | ---------------------------------- |
| 1     | `Tool` is a subclass of `Item` and stores `is_powered`                                                              | Writing a subclass                 |
| 1     | `Computer` is a subclass of `Item` and stores `storage_capacity`                                                    | Writing a subclass                 |
| 1     | `Instrument` is a subclass of `Item` and stores `family`                                                            | Writing a subclass                 |
| 1     | All three subclasses store `name` and `condition` by reusing `Item.__init__()`, and none repeats its assignments    | Reusing the parent class's methods |
| 1     | `loan_days()` returns 2 for a tool                                                                                  | Overriding a method                |
| 1     | `loan_days()` returns 7 for a computer                                                                              | Overriding a method                |
| 1     | `loan_days()` returns 14 for an instrument                                                                          | Overriding a method                |
| 1     | Each subclass's `description()` includes the name, the condition, the loan period, and that kind's own fact         | Overriding a method                |
| 1     | Each subclass's `description()` uses the result of `Item`'s `description()` and does not build the first part again | Reusing the parent class's methods |
| 1     | `sample_data.py` creates each of the seven items as its own kind, with the values the ticket gives                  | Creating instances of a subclass   |

### Ticket 2: an instrument's family (5 points)

| Point | For                                                                                                   | Skills                                     |
| ----- | ----------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| 1     | `family` is a property that reads a non-public attribute                                              | Writing a property                         |
| 1     | The setter raises `ValueError` for a family that is not one of the four, and accepts each of the four | Refusing a value that breaks a rule        |
| 1     | The message names the bad value                                                                       | Writing an error message that says why     |
| 1     | The rule is checked when an instrument is created                                                     | Enforcing a rule when an object is created |
| 1     | After a refused assignment, the family is what it was before                                          | Leaving the data unchanged after a refusal |

### Ticket 3: the inventory report (6 points)

| Point | For                                                                                                                                   | Skills                                |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------- |
| 1     | `inventory_report()` returns a list with one string for each item, in catalog order, and each string contains that item's description | Returning data instead of printing it |
| 1     | Each string ends with ` -- on loan` or ` -- on the shelf`, and the ending is correct for that item                                    | Reusing existing code                 |
| 1     | `inventory_report()` contains no `isinstance()` and no `type()`                                                                       | Using polymorphism                    |
| 1     | The menu has an option named `Inventory report`                                                                                       | Adding a feature to existing code     |
| 1     | Choosing that option prints every line of the report                                                                                  | Adding a feature to existing code     |
| 1     | `Exit` is still the last option, and it still ends the program                                                                        | Keeping existing behavior working     |

### Ticket 4: loans that refuse (8 points)

| Point | For                                                                                    | Skills                                     |
| ----- | -------------------------------------------------------------------------------------- | ------------------------------------------ |
| 1     | Part A: `return_item()` raises `ValueError` on a loan that is `'returned'` or `'lost'` | Refusing an action that breaks a rule      |
| 1     | Part A: `mark_lost()` raises `ValueError` on a loan that is `'returned'` or `'lost'`   | Refusing an action that breaks a rule      |
| 1     | Part A: each message says what the loan's status already is                            | Writing an error message that says why     |
| 1     | Part A: after a refusal, the status is what it was before                              | Leaving the data unchanged after a refusal |
| 1     | Part A: both methods still work on a loan that is `'checked_out'`                      | Keeping existing behavior working          |
| 1     | Part B: a decorator named `requires_checked_out` performs the check                    | Writing a decorator                        |
| 1     | Part B: the decorator is applied to both `return_item()` and `mark_lost()`             | Applying a decorator                       |
| 1     | Part B: neither method repeats the check inside its own body                           | Removing repeated code                     |

### Ticket 5: broken items stay on the shelf (3 points)

| Point | For                                                                                                                       | Skills                                     |
| ----- | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| 1     | `check_out()` raises `ValueError` for an item whose condition is `'broken'`, and still lends items in any other condition | Refusing an action that breaks a rule      |
| 1     | The message names the broken item                                                                                         | Writing an error message that says why     |
| 1     | A refused checkout creates no loan, and the item stays on the shelf                                                       | Leaving the data unchanged after a refusal |

### Ticket 6: two tests (4 points)

| Point | For                                                                                           | Skills                                 |
| ----- | --------------------------------------------------------------------------------------------- | -------------------------------------- |
| 1     | The first test passes, and it uses `pytest.raises(ValueError)` to prove that a refusal raises | Testing that code raises an error      |
| 1     | The second test passes, and it proves that the same refusal changed nothing                   | Testing that a refusal changed nothing |
| 1     | Both tests are about a refusal that you wrote in ticket 2, 4, or 5                            | Testing your own code                  |
| 1     | Each test's name says what the test proves                                                    | Naming a test for what it proves       |

### Ticket 7: the design document (4 points)

| Point | For                                                                                                                              | Skills                                   |
| ----- | -------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| 1     | The class diagram in section 1 shows the classes and the method you added, and how the new classes relate to `Item`              | Updating a class diagram                 |
| 1     | Section 2 says what each class you added owns and can do, and lists what you added to `Library`                                  | Describing what each class owns and does |
| 1     | The status-by-method table in section 4 says what your code does now for every status and method                                 | Documenting the rules the code enforces  |
| 1     | Section 5 names one thing about the design that you think is wrong, what could go wrong because of it, and what you would change | Critiquing a design                      |

### Craft (applied across the whole project)

Each fault below takes 1 point off the total, and craft takes off 3 points at most.

| Points | For                                                                                           | Skills                            |
| ------ | --------------------------------------------------------------------------------------------- | --------------------------------- |
| −1     | One or more of the 22 tests that passed before you started now fails                          | Keeping existing behavior working |
| −1     | `python src/main.py` does not run from a fresh clone of your `draft` branch                   | Committing working code           |
| −1     | A refusal message that a user could not understand, or a name that does not say what it holds | Writing clear messages and names  |

### What is not marked

- **Unfinished tickets, beyond their own points.** A ticket you did not reach costs only the points in its own table.
- **Style beyond readability.** A long, obvious method is as good as a short one.
- **The "If you finish early" list.**
