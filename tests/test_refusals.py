"""TICKET 6: two tests that you write. About 25 minutes.

Test a refusal that YOU wrote in ticket 2, 4 or 5. The tests in
tests/test_member.py show the pattern, and tests/conftest.py lists the
fixtures you can use, such as library, maya, and today.

Delete the pytest.skip line in each test when you write it. Until then the
test is reported as skipped, so the rest of the test results stay readable.
"""

import pytest


def test_a_refusal_raises():
    """Prove that one thing you wrote refuses something it should refuse.

    Rename this test so its name says what is refused.
    """
    pytest.skip('Write this test.')


def test_the_refusal_changed_nothing():
    """Prove that after the same refusal, the data is what it was before.

    Check the thing that should not have changed: a status, an attribute's
    value, or the length of a list. Rename this test so its name says what
    stayed the same.
    """
    pytest.skip('Write this test.')
