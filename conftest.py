"""Shared setup for every test."""

from datetime import date

import pytest

from sample_data import build_sample_library


# A fixed date, so the tests give the same result whatever day they run on
@pytest.fixture
def today():
    return date(2026, 12, 14)


# A new library for every test, so a change made by one test never reaches the next
@pytest.fixture
def library(today):
    return build_sample_library(today)


@pytest.fixture
def maya(library):
    return library.find_member('maya@example.com')


@pytest.fixture
def jordan(library):
    return library.find_member('jordan@example.com')


# In the sample data, the drill and the laptop are on loan and the others are on the shelf

@pytest.fixture
def drill(library):
    return library.find_item('Cordless Drill')


@pytest.fixture
def hammer(library):
    return library.find_item('Claw Hammer')


@pytest.fixture
def trumpet(library):
    return library.find_item('Trumpet')
