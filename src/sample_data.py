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

    drill = Item('Cordless Drill', 'good')
    hammer = Item('Claw Hammer', 'new')
    sander = Item('Electric Sander', 'broken')
    laptop = Item('ThinkPad Laptop', 'good')
    tablet = Item('Drawing Tablet', 'new')
    trumpet = Item('Trumpet', 'good')
    snare = Item('Snare Drum', 'good')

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
