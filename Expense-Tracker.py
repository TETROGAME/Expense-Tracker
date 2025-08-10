from datetime import datetime
from unittest import case


class ExpenseError(Exception):
    def __init__(self, message):
        super().__init__(message)

class Expense:
    _description: str
    _amount: float
    _date: datetime
    def __init__(self, description: str = '', amount: float = 0,
                 date: datetime = datetime.now()) -> None:
        if description:
            self._description = description
        else:
            raise ExpenseError('Description cannot be empty')
        if amount > 0:
            self._amount = amount
        else:
            raise ExpenseError('Amount must be positive')
        self._date = date
    def __repr__(self) -> str:
        return f'Description: {self._description}, Amount: {self._amount}'

    def get_description(self) -> str:
        return self._description
    def get_amount(self) -> float:
        return self._amount
    def get_date(self) -> datetime:
        return self._date

    def set_description(self, description: str) -> None:
        try:
            if not description:
                raise ExpenseError('Description cannot be empty')
            self._description = description
        except ExpenseError as error:
            print(error)
    def set_amount(self, amount: float) -> None:
        try:
            if amount < 0:
                raise ExpenseError('Amount must be positive')
            self._amount = amount
        except ExpenseError as error:
            print(error)
    def set_date(self, date: datetime) -> None:
        self._date = date

class ExpenseTracker:
    _expenses: list[Expense]
    def __init__(self, expenses: list[Expense] = None) -> None:
        if expenses is None:
            self._expenses = []
        else:
            self._expenses = expenses
    def __repr__(self) -> str:
        return f'Expenses:\n{self._expenses}'

    def get_expenses(self) -> list[Expense]:
        return self._expenses
    def add_expense(self, expense: Expense = None) -> None:
        description_done, amount_done, date_done = False
        if expense is None:
            while not description_done and not amount_done and not date_done:
                print('Enter required information:')
                if not description_done: print('1 - Description')
                if not amount_done: print('2 - Amount')
                if not date_done: print('3 - Date')
                user_input = input('> ')
                match user_input:
                    case '1':
                        if description_done: print('Description is already done')
                        else:
                            try:
                                new_description = input('Description: ')
                                if new_description:
                                    description_done = True
                                else:
                                    raise ExpenseError('Description cannot be empty')
                            except ExpenseError as error:
                                print(error)
                    case '2':
                        if amount_done: print('Amount is already done')
                        else:
                            try:
                                new_amount = int(input('Amount: '))
                                amount_done = True
                            except ValueError as error:
                                print(error)
                    case '3':
                        if date_done: print('Date is already done')
                        else:
                            try:
                                new_date = datetime(
                                    int(input('Year: ')),
                                    int(input('Month: ')),
                                    int(input('Day: ')),
                                )
                            except ValueError as error:
                                print(error)
                    case 'q':
                        print('Quitting...')
                        return
            self._expenses.append(Expense(
                new_description, new_amount, new_date,
            ))
        else:
            self._expenses.append(expense)
    def update_expense(self, description: str) -> None:
        target_expense = next((expense for expense in self._expenses if expense.get_description() == description), None)
        if target_expense:
            print('Information to update:\n'
                  '1 - Description\n'
                  '2 - Amount\n'
                  '3 - Date\n'
                  'To exit type \'q\'')
            user_input = input('> ')
            while True:
                match user_input:
                    case '1':
                            target_expense.set_description(input('Enter new description: '))
                    case '2':
                        try:
                            target_expense.set_amount(float(input('Enter new amount: ')))
                        except ValueError as error:
                            print(error)
                    case '3':
                        try:
                            target_expense.set_date(datetime(
                                int(input('Enter new year: ')),
                                int(input('Enter new month: ')),
                                int(input('Enter new day: ')))
                            )
                        except ValueError as error:
                            print(error)
                    case 'q':
                        print('Quitting...')
                        break
                    case _:
                        print('Invalid input')
            print('Done updating')

        else:
            raise ExpenseError('Expense with given description not found')
    def delete_expense(self, description: str) -> None:
        target_expense = next((expense for expense in self._expenses if expense.get_description() == description), None)
        if target_expense:
            self._expenses.remove(target_expense)
            print('Expense deleted')
        else:
            raise ExpenseError('Expense with given description not found')



