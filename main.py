from ExpenseTracker import *

def print_expenses(tracker: ExpenseTracker) -> None:
    print('Select variant of displaying Expenses:\n'
          '1 - All saved expenses\n'
          '2 - Expenses at exact date\n'
          '3 - Expenses at exact month\n')
    user_input = input('> ')
    match user_input:
        case '1':
            print(tracker.get_expenses())
        case '2':
            try:
                target_date = datetime(
                    int(input('Input target year: ')),
                    int(input('Input target month: ')),
                    int(input('Input target day'))
                )
                print(tracker.get_expenses_by_date(target_date))
            except ValueError as error:
                print(error)
        case '3':
            try:
                target_month = int(input('Input target month: '))
                print(tracker.get_expenses_by_month(target_month))
            except ValueError as error:
                print(error)
        case _:
            print('Invalid input')
def main() -> int:
    print('Welcome to the Expense Tracker!')
    tracker = ExpenseTracker()
    while True:
        print('Available options:\n'
              '1 - Print expenses\n'
              '2 - Add new expense\n'
              '3 - Update existing expense\n'
              '4 - Delete existing expense\n'
              'Type \'q\' to quit\n')
        user_input = (input('> '))
        match user_input:
            case '1':
                print_expenses(tracker)
            case '2':
                tracker.add_expense()
            case '3':
                print('Input description for task you want to change')
                user_input = input('> ')
                tracker.update_expense(user_input)
            case '4':
                print('Input description for task you want to delete')
                user_input = input('> ')
                tracker.delete_expense(user_input)
            case 'q':
                print('Quitting...')
                break
            case _:
                print('Invalid input')
    return 0

if __name__ == '__main__':
    main()