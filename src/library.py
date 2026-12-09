"""The library: the coordinator that owns every collection and enforces the library's rules.

The library refuses an invalid action, such as lending an item that is already
out, by raising a ValueError that says why. The menu catches the error and
prints its message.
"""

from loan import Loan


class Library:
    def __init__(self, name):
        self.name = name
        self._items = []
        # A dictionary, so a member can be looked up by email in one step
        self._members = {}
        self._loans = []
        # The library issues loan numbers, so every library counts from 501
        self._next_loan_id = 501

    # Each collection can be read through a property. The property returns a new
    # list, so code outside the library cannot add or remove anything without
    # going through the methods below, where the rules are checked.
    @property
    def items(self):
        return list(self._items)

    @property
    def members(self):
        return list(self._members.values())

    @property
    def loans(self):
        return list(self._loans)

    def add_item(self, item):
        self._items.append(item)
        return item

    def add_member(self, member):
        if member.email in self._members:
            raise ValueError(f'{member.email} is already registered.')
        self._members[member.email] = member
        return member

    def find_member(self, email):
        return self._members.get(email)

    def find_item(self, name):
        for item in self._items:
            if item.name == name:
                return item
        return None

    def find_loan(self, loan_id):
        for loan in self._loans:
            if loan.loan_id == loan_id:
                return loan
        return None

    def is_on_loan(self, item):
        for loan in self._loans:
            if loan.item is item and loan.is_open():
                return True
        return False

    def items_on_shelf(self):
        return [item for item in self._items if not self.is_on_loan(item)]

    def loans_for(self, member):
        return [loan for loan in self._loans if loan.member is member]

    def open_loans_for(self, member):
        return [loan for loan in self.loans_for(member) if loan.is_open()]

    # TICKET 5: make check_out refuse a broken item
    def check_out(self, member, item, today):
        if self.is_on_loan(item):
            raise ValueError(f'{item.name} is already on loan.')

        if len(self.open_loans_for(member)) >= member.borrowing_limit:
            raise ValueError(f'{member.name} has reached their borrowing limit ({member.borrowing_limit}).')

        # check_out is responsible for creating Loan instances
        loan = Loan(self._next_loan_id, member, item, today)
        self._next_loan_id += 1
        self._loans.append(loan)
        return loan

    # TICKET 3: write the inventory_report method here, as a method of Library.
    # Use exactly that name: inventory_report

