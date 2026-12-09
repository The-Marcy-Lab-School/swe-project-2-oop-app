"""An item in the library's catalog: something a member can borrow."""


class Item:
    def __init__(self, name, condition):
        self.name = name
        # condition must be one of 'new', 'good', or 'broken'
        self.condition = condition

    # How many days a member may keep this item
    def loan_days(self):
        return 5

    def description(self):
        return f'{self.name} ({self.condition}), loan period: {self.loan_days()} days'

    def __repr__(self):
        return f'{type(self).__name__}({self.name!r}, {self.condition!r})'
