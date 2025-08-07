from datetime import datetime

class ExpenseError(Exception):
    def __init__(self, message):
        super().__init__(message)
class Expense:
    _description: str
    _amount: float
    _date: datetime
    def __init__(self, description: str = '', amount: float = 0,
                 date: datetime = datetime.now()) -> None:
        self._description = description
        self._amount = amount
        self._date = date
    def __repr__(self) -> str:
        return f'Description: {self._description}, Amount: {self._amount}'

class ExpenseTracker:
    _expenses: list[Expense]
    def __init__(self, expenses: list[Expense] = None) -> None:
        if expenses is None:
            self._expenses = []
        else:
            self._expenses = expenses
    def __repr__(self) -> str:
        return f'Expenses:\n{self._expenses}'