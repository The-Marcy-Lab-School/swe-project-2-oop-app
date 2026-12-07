# ============================================================
#  REFERENCE — Section 2: Session, OneToOne, SmallGroup
#
#  Copy the contents of this file into src/session.py only if
#  you are past 60 minutes on Section 2 and still stuck. Then
#  write one line in your README.md saying you used it.
#
#  Using this costs you the points for Section 2. Every later
#  section still scores normally.
#
#  NOTE: this file does NOT include the @property from
#  Section 3. The line marked below is where it goes, and you
#  still have to write it yourself.
# ============================================================


class Session:
    """A slot at a site where a volunteer can be placed."""

    def __init__(self, site, day, start_hour):
        self.site = site
        self.day = day
        self.start_hour = start_hour
        self._volunteer = None  # Section 3 wraps this in a @property

    def hours_for_volunteer(self):
        """How many hours a volunteer commits by taking this session."""
        raise NotImplementedError("Each kind of session answers this itself.")

    def description(self):
        """One line naming what this session is."""
        raise NotImplementedError("Each kind of session answers this itself.")

    def __repr__(self):
        return f"Session({self.site!r}, {self.day!r}, {self.start_hour})"


class OneToOne(Session):
    """One volunteer, one named student."""

    def __init__(self, site, day, start_hour, student_name):
        super().__init__(site, day, start_hour)
        self.student_name = student_name

    def hours_for_volunteer(self):
        return 1

    def description(self):
        return f"One-to-one with {self.student_name}"

    def __repr__(self):
        return (
            f"OneToOne({self.site!r}, {self.day!r}, "
            f"{self.start_hour}, {self.student_name!r})"
        )


class SmallGroup(Session):
    """One volunteer, a subject, and a cap on how many students turn up."""

    def __init__(self, site, day, start_hour, subject, capacity):
        super().__init__(site, day, start_hour)
        self.subject = subject
        self.capacity = capacity

    def hours_for_volunteer(self):
        return 2

    def description(self):
        return f"{self.subject} group, up to {self.capacity} students"

    def __repr__(self):
        return (
            f"SmallGroup({self.site!r}, {self.day!r}, {self.start_hour}, "
            f"{self.subject!r}, {self.capacity})"
        )
