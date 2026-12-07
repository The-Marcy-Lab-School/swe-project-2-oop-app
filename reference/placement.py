# ============================================================
#  REFERENCE — Section 4: Placement
#
#  Copy the contents of this file into src/placement.py only
#  if you are past 60 minutes on Section 4 and still stuck.
#  Then write one line in your README.md saying you used it.
#
#  Using this costs you the points for Section 4. Every later
#  section still scores normally.
# ============================================================

STATUSES = ("scheduled", "held", "missed", "cancelled")


class Placement:
    """One volunteer placed on one session, and how that turned out.

    The status belongs to the pairing, not to the volunteer and not to
    the session, which is why this class exists.
    """

    def __init__(self, volunteer, session):
        self.volunteer = volunteer
        self.session = session
        self._status = "scheduled"

    @property
    def status(self):
        return self._status

    def mark_held(self):
        """The volunteer turned up and the session ran."""
        if self._status != "scheduled":
            print(f"Cannot mark held: this placement is already {self._status}.")
            return False
        self._status = "held"
        return True

    def mark_missed(self):
        """Nobody turned up."""
        if self._status != "scheduled":
            print(f"Cannot mark missed: this placement is already {self._status}.")
            return False
        self._status = "missed"
        return True

    def cancel(self):
        """Called off before the day."""
        if self._status != "scheduled":
            print(f"Cannot cancel: this placement is already {self._status}.")
            return False
        self._status = "cancelled"
        return True

    def __repr__(self):
        return (
            f"Placement({self.volunteer.name!r}, "
            f"{self.session.description()!r}, {self._status!r})"
        )
