# The Library of Things: Design Document

This document describes the system as it is today, before your tickets. **Sections 1 to 4 are written for you, and ticket 7 asks you to update them** so that they describe the system after your changes. **Section 5 is yours to write.**

The Library of Things lends tools, computers, and musical instruments to its members. Its first requests, which the current code answers:

> - We need a catalog of every item we lend, with its name and its condition: new, good, or broken.
> - Members register with a name and an email. Each member has a borrowing limit, and nobody can hold more items than their limit at one time.
> - An item can only be lent to one member at a time.
> - Every loan needs a due date, so the desk can tell a member when to bring the item back.
> - When an item comes back, the desk marks the loan returned. When a member reports that an item is gone, the desk marks the loan lost.

## 1. Class diagram

```mermaid
classDiagram
    class Library {
        +name: str
        -_items: list
        -_members: dict
        -_loans: list
        -_next_loan_id: int
        +items: list
        +members: list
        +loans: list
        +add_item(item) Item
        +add_member(member) Member
        +find_member(email) Member
        +find_item(name) Item
        +find_loan(loan_id) Loan
        +is_on_loan(item) bool
        +items_on_shelf() list
        +loans_for(member) list
        +open_loans_for(member) list
        +check_out(member, item, today) Loan
    }
    class Item {
        +name: str
        +condition: str
        +loan_days() int
        +description() str
    }
    class Member {
        +name: str
        +email: str
        -_borrowing_limit: int
        +borrowing_limit: int
    }
    class Loan {
        +loan_id: int
        +member: Member
        +item: Item
        +checkout_date: date
        +due_date: date
        -_status: str
        +status: str
        +is_open() bool
        +return_item() None
        +mark_lost() None
    }
    Library --> Item : holds many
    Library --> Member : holds many
    Library --> Loan : holds many
    Loan --> Member : refers to one
    Loan --> Item : refers to one
```

## 2. What each class owns

**`Library`**

- **Owns:** its name, every item in the catalog, every registered member, every loan, and the next loan ID
- **Can do:** add an item, register a member, find a member, an item, or a loan, say whether an item is on loan, list the items on the shelf, list a member's loans, and check an item out to a member
- **Non-public:**
  - `_items`, `_members`, and `_loans`: each can be read through a property that hands back a new list, so code outside the library cannot add or remove anything. If any code could add a loan to `_loans` directly, an item could be lent to two members at once, because only `check_out()` checks that the item is on the shelf.
  - `_next_loan_id`: if any code could change it, two loans could get the same ID, and the desk could not tell them apart.

**`Item`**

- **Owns:** its name and its condition
- **Can do:** say how many days it is lent for, and describe itself in one line
- **Non-public:** none

**`Member`**

- **Owns:** their name, email, and borrowing limit
- **Can do:** nothing; a member only holds facts
- **Non-public:**
  - `_borrowing_limit`: the `borrowing_limit` setter refuses a limit below 1. If a limit could be 0 or negative, that member could never borrow anything, and `check_out()` would refuse them with a message about a limit that makes no sense.

**`Loan`**

- **Owns:** its loan ID, the member who borrowed, the item they borrowed, the checkout date, the due date, and its status
- **Can do:** say whether it is still open, be returned, and be marked lost
- **Non-public:**
  - `_status`: only `return_item()` and `mark_lost()` may change it, so a status is always one of the three in section 4. `status` is a read-only property, so other code can still read it.

## 3. Relationships

- `Library -> Item`, one-way. It answers "what is in the catalog?" in one step. An item never needs to find its library.
- `Library -> Member`, one-way. It answers "which member has this email?" in one step, because `_members` is a dictionary keyed by email.
- `Library -> Loan`, one-way. It answers "is this item on loan?" and "what is this member holding?" by searching one list.
- `Loan -> Member`, one-way. It answers "who borrowed this?" in one step. The question "what has this member borrowed?" goes the other way, and the library answers it with `loans_for(member)`.
- `Loan -> Item`, one-way. It answers "which item is this loan for?" in one step. The question "is this item on loan?" goes the other way, and the library answers it with `is_on_loan(item)`.

## 4. Design strategies

**Coordinator:** `Library`

- **Collections it owns:** `_items`, `_members`, and `_loans`
- **Rules it enforces:** an item is lent to one member at a time; a member never holds more items than their borrowing limit; and no two members register with the same email

**Status-driven behavior:** `Loan`

- **Statuses:** `'checked_out'`, `'returned'`, and `'lost'`

**Intermediary:** `Loan`

- **Connects:** a member and an item
- **Data that belongs to the pairing:** the checkout date, the due date, and the status. The same drill is lent to many members over time, and one member borrows many items, so a due date is not a fact about the drill alone or about the member alone. It belongs to one member borrowing one item on one day.

**Status-by-method table.**

- **When a loan's status is `'checked_out'`...**
  - `return_item()`: moves to `'returned'`
  - `mark_lost()`: moves to `'lost'`

- **When a loan's status is `'returned'`...**
  - `return_item()`: stays `'returned'`; nothing refuses the call
  - `mark_lost()`: moves to `'lost'`; nothing refuses the call

- **When a loan's status is `'lost'`...**
  - `return_item()`: moves to `'returned'`; nothing refuses the call
  - `mark_lost()`: stays `'lost'`; nothing refuses the call

**Creator.**

- `Library.check_out(member, item, today)` creates each `Loan`. At the library, a member brings an item to the desk, and the desk checks the item and the member's limit before writing the loan down. So the library object creates the loan too, and it can check both rules before the loan exists.

## 5. One thing about this design you would change (FILL IN)

Write a few sentences. Name **one thing in this design that you think is wrong**, say what could go wrong because of it, and say what you would change. Choose something about the design itself, not something you ran out of time to build. Anything in sections 1 to 4 can be your subject, including the parts you did not touch.

(your answer here)
