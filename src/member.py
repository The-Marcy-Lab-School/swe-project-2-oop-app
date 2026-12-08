"""A member of the library: someone who borrows items."""


class Member:
    def __init__(self, name, email, borrowing_limit):
        self.name = name
        self.email = email
        # This assignment goes through the setter below, so the rule is checked
        # even when the member is first created.
        self.borrowing_limit = borrowing_limit

    # The real value lives in self._borrowing_limit. The rest of the program
    # reads and assigns member.borrowing_limit, which runs these two methods.
    @property
    def borrowing_limit(self):
        return self._borrowing_limit

    @borrowing_limit.setter
    def borrowing_limit(self, limit):
        # Check the rule first, and store the value only if it passes. A refused
        # value never reaches self._borrowing_limit, so the old value stays.
        if limit < 1:
            raise ValueError(f'A borrowing limit must be at least 1, and {limit} is not.')
        self._borrowing_limit = limit

    def __repr__(self):
        return f'Member({self.name!r}, {self.email!r}, limit={self.borrowing_limit})'
