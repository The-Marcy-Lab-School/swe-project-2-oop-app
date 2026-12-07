# ============================================================
#  SECTION 3 of 5  —  about 50 minutes
#
#  The status of a placement belongs to the pairing of one
#  volunteer and one session, not to either of them. That is
#  why this class exists. docs/DESIGN.md section 4 explains it.
#
#  Rules R6 and R7 are in docs/DESIGN.md section 3.
#
#  If you pass 60 minutes here, copy reference/placement.py in
#  and move on. Three of the four Program methods need this, so
#  do not leave it empty. Note in README.md that you used it.
# ============================================================

STATUSES = ("scheduled", "held", "missed", "cancelled")


class Placement:
    """One volunteer placed on one session, and how it turned out."""

    def __init__(self, volunteer, session):
        """Store the volunteer and the session, and start at "scheduled"."""
        raise NotImplementedError("Write this method.")

    @property
    def status(self):
        """Return the current status. There is deliberately no setter:
        the only way to change a status is through the three methods
        below, so their rules always run."""
        raise NotImplementedError("Write this method.")

    def mark_held(self):
        """The volunteer turned up and the session ran.

        Rule R7: allowed only from "scheduled". From any other status,
        print why it is refused, return False, and leave the status
        exactly as it was. Return True when it works.
        """
        raise NotImplementedError("Write this method.")

    def mark_missed(self):
        """Nobody turned up. Same rule as mark_held."""
        raise NotImplementedError("Write this method.")

    def cancel(self):
        """Called off before the day. Same rule as mark_held."""
        raise NotImplementedError("Write this method.")

    def __repr__(self):
        """Something you would want to see in a traceback: at least the
        volunteer's name and the status."""
        raise NotImplementedError("Write this method.")
