# ============================================================
#  SECTION 4 of 5  —  about 50 minutes
#
#  The coordinator. It owns the three lists and enforces the
#  rules. __init__, add_volunteer and add_session are written
#  for you. You write the four below, IN THIS ORDER.
#
#  They are ordered on purpose: the first needs only Section 1,
#  the second and third need only Section 3, and place() needs
#  everything. If you are running out of time, you still score
#  for each one you finish.
#
#  There is no reference file for this section.
# ============================================================

from placement import Placement


class Program:
    """The Homework Hub's desk: every volunteer, session and placement."""

    def __init__(self):
        self.volunteers = []
        self.sessions = []
        self.placements = []

    def add_volunteer(self, volunteer):
        self.volunteers.append(volunteer)
        return volunteer

    def add_session(self, session):
        self.sessions.append(session)
        return session

    # ---- 4a. needs Section 1 only --------------------------------
    def session_report(self):
        """Return a list of one-line strings, one per session.

        Each line should say what the session is and who is on it, for
        example:
            "Mon 16:00  Hillside  One-to-one with Dania  -- Ada"
            "Wed 15:00  PS 118    Algebra group, up to 6 students  -- unstaffed"

        Every kind of session answers description() its own way, so this
        loop must NOT check what kind of session it is holding. No
        isinstance(), no type().
        """
        raise NotImplementedError("Write this method.")

    # ---- 4b. needs Section 3 only --------------------------------
    def missed_report(self):
        """Return a list of one-line strings, one per placement whose
        status is "missed", naming the volunteer it belonged to."""
        raise NotImplementedError("Write this method.")

    # ---- 4c. needs Section 3 only --------------------------------
    def settle(self, placement, outcome):
        """Record how a placement turned out.

        outcome is "held", "missed" or "cancelled". Call the matching
        method on the placement and return what it returns, so a refusal
        here is the placement's refusal and not a second set of rules.
        """
        raise NotImplementedError("Write this method.")

    # ---- 4d. needs Sections 1, 2 and 3 ---------------------------
    def place(self, volunteer, session):
        """Place a volunteer on a session.

        Two refusals, from docs/DESIGN.md section 3:

          R3  The session already has a volunteer.
          R4  The placement would take the volunteer past their
              weekly limit. The hours this session costs come from
              session.hours_for_volunteer().

        On a refusal: print why, return None, and change nothing -- no
        placement created, no hours added, no volunteer assigned.

        When it works: assign the volunteer to the session, add the
        hours to volunteer.hours_committed, create a Placement, add it
        to self.placements, and return it.
        """
        raise NotImplementedError("Write this method.")
