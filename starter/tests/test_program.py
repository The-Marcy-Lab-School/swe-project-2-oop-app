# ============================================================
#  SECTION 5 of 5  —  about 25 minutes
#
#  Two tests, against any part of the system YOU built. They do
#  not have to be about Program -- if you finished Section 1 and
#  nothing else, test Section 1.
#
#  Delete the pytest.skip line in each one when you write it.
#  Until then the suite stays green and the skips show up as
#  work remaining. tests/test_example.py is the pattern.
# ============================================================

import pytest


def test_something_refuses_an_invalid_value():
    """Prove that one thing you wrote REFUSES something it should.

    Use pytest.raises if your code raises, or assert on the False
    that a refusing method returns.
    """
    pytest.skip("Write this test.")


def test_a_refusal_changed_nothing():
    """Prove that after a refusal, nothing moved.

    Check the thing that should not have changed: a status is what it
    was, a list is the length it was, an hours count did not go up.
    """
    pytest.skip("Write this test.")
