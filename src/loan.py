"""A loan connects one member to one item.

A loan moves through these statuses:
    checked_out -> returned
    checked_out -> lost
"""

from datetime import timedelta


class Loan:
    def __init__(self, loan_id, member, item, checkout_date):
        self.loan_id = loan_id
        self.member = member
        self.item = item
        self.checkout_date = checkout_date
        # The due date belongs to this pairing of member and item. It is worked
        # out now, from the day this member took this item.
        self.due_date = checkout_date + timedelta(days=item.loan_days())
        self._status = 'checked_out'

    # status has a getter and no setter. Assigning to loan.status raises an
    # error, so the status can only change through the methods below.
    @property
    def status(self):
        return self._status

    # A loan is open while the item is still with the member
    def is_open(self):
        return self._status == 'checked_out'

    def return_item(self):
        self._status = 'returned'

    def mark_lost(self):
        self._status = 'lost'

    def __repr__(self):
        return f'Loan(#{self.loan_id}, {self.member.name!r}, {self.item.name!r}, {self.status!r})'
