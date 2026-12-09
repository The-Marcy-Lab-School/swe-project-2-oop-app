"""Displays the menu and handles the user's input."""

from datetime import date

from member import Member


def describe(loan):
    day = loan.due_date.strftime('%a %b %d')
    return f'#{loan.loan_id}: {loan.member.name}, {loan.item.name}, due {day}, {loan.status}'


def ask_for_member(library):
    email = input('Enter your email: ').strip()
    member = library.find_member(email)
    if member is None:
        print(f'No one is registered with {email}. Choose "Register" first.')
    return member


def choose_item(library):
    items = library.items_on_shelf()
    for i, item in enumerate(items, start=1):
        print(f'{i}. {item.description()}')
    choice = input(f'Choose an item (1-{len(items)}): ').strip()
    try:
        index = int(choice) - 1
    except ValueError:
        print(f'"{choice}" is not a number.')
        return None
    if index < 0 or index >= len(items):
        print(f'{choice} is not one of the items.')
        return None
    return items[index]


def choose_loan(library):
    choice = input('Enter the loan id: ').strip()
    try:
        loan_id = int(choice)
    except ValueError:
        print(f'"{choice}" is not a number.')
        return None
    loan = library.find_loan(loan_id)
    if loan is None:
        print(f'There is no loan #{loan_id}.')
    return loan


def show_shelf(library):
    for item in library.items_on_shelf():
        print(item.description())


def register(library):
    name = input('Enter your name: ').strip()
    email = input('Enter your email: ').strip()
    try:
        member = library.add_member(Member(name, email, borrowing_limit=3))
    except ValueError as error:
        print(error)
        return
    print(f'Welcome, {member.name}!')


def check_out(library, today):
    member = ask_for_member(library)
    if member is None:
        return
    item = choose_item(library)
    if item is None:
        return
    
    # The library raises a ValueError when it refuses a checkout. Catching it
    # here lets the menu print the reason and keep running.
    try:
        loan = library.check_out(member, item, today)
    except ValueError as error:
        print(error)
        return
    print(describe(loan))


# return_item() and report_lost() each print why a refused action was refused,
# and then print the loan whether or not the action was refused, so the user
# always sees its current status.

def return_item(library):
    loan = choose_loan(library)
    if loan is None:
        return
    try:
        loan.return_item()
    except ValueError as error:
        print(error)
    print(describe(loan))


def report_lost(library):
    loan = choose_loan(library)
    if loan is None:
        return
    try:
        loan.mark_lost()
    except ValueError as error:
        print(error)
    print(describe(loan))


def show_loans(library):
    member = ask_for_member(library)
    if member is None:
        return
    loans = library.loans_for(member)
    if len(loans) == 0:
        print('No loans yet.')
        return
    for loan in loans:
        print(describe(loan))


# TICKET 3: add a menu option named "Inventory report" to show_menu() below.
# The option calls library.inventory_report() and prints each line of the
# list it returns. "Exit" stays the last option.
def show_menu(library):
    is_running = True
    while is_running:
        today = date.today()

        print(f'\n{library.name}')
        print('1. View items on the shelf')
        print('2. Register')
        print('3. Check out an item')
        print('4. Return an item')
        print('5. Report an item lost')
        print('6. View your loans')
        print('7. Exit')

        menu_choice = input('\nChoose an option (1-7): ').strip()

        if menu_choice == '1':
            show_shelf(library)
        elif menu_choice == '2':
            register(library)
        elif menu_choice == '3':
            check_out(library, today)
        elif menu_choice == '4':
            return_item(library)
        elif menu_choice == '5':
            report_lost(library)
        elif menu_choice == '6':
            show_loans(library)
        elif menu_choice == '7':
            is_running = False
        else:
            print('Invalid option. Please choose 1-7.')
