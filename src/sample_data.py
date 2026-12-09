"""Sample data, so there is something on screen the first time you run the app
and the tests have data to test on."""

from datetime import timedelta

from item import Item
from library import Library
from member import Member


# `today` is passed in, so the tests can use a fixed date and give the same
# result whatever day they run on.
def build_sample_library(today):
    library = Library('The Library of Things')

    # TICKET 1: once you have written Tool, Computer, and Instrument, create
    # each item below as its own kind. The comment on each line names the
    # class to use and the value of that kind's own attribute. Keep every
    # name and condition as it is.
    drill = Item('Cordless Drill', 'good')      # Tool, is_powered=True
    hammer = Item('Claw Hammer', 'new')         # Tool, is_powered=False
    sander = Item('Electric Sander', 'broken')  # Tool, is_powered=True
    laptop = Item('ThinkPad Laptop', 'good')    # Computer, storage_capacity='256 GB'
    tablet = Item('Drawing Tablet', 'new')      # Computer, storage_capacity='64 GB'
    trumpet = Item('Trumpet', 'good')           # Instrument, family='brass'
    snare = Item('Snare Drum', 'good')          # Instrument, family='percussion'

    for item in (drill, hammer, sander, laptop, tablet, trumpet, snare):
        library.add_item(item)

    maya = Member('Maya Rodriguez', 'maya@example.com', borrowing_limit=3)
    jordan = Member('Jordan Lee', 'jordan@example.com', borrowing_limit=1)
    library.add_member(maya)
    library.add_member(jordan)

    # Maya borrowed the hammer last week and has brought it back
    last_week = today - timedelta(days=7)
    maya_hammer = library.check_out(maya, hammer, last_week)
    maya_hammer.return_item()

    # Maya is holding the drill
    library.check_out(maya, drill, today)

    # Jordan's limit is 1 and he is holding the laptop, so he is at his limit
    library.check_out(jordan, laptop, today)

    return library
