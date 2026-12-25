from account import Account


class GoalError(ValueError):
    """Ошибка в цели накопления"""


class SavingsAccount(Account):
    """Накопительный счет: на остаток начисляются проценты"""
    rate = 10

    def __init__(self, owner, balance, goal=0):
        if goal < 0:
            raise GoalError(f'цель не может быть отрицательной: {goal}')
        super().__init__(owner, balance)
        self.goal = goal

    def add_interest(self):
        interest = round(self.balance * SavingsAccount.rate / 100)
        self.deposit(interest)
        return interest

    @property
    def progress(self):
        if self.goal == 0:
            return 0
        return round(self.balance / self.goal * 100)

    def __str__(self):
        return f'Накопительный счёт {self.owner}: {self.balance} руб.'

    def month_end(self):
        self.add_interest()

    def to_dict(self):
        data = super().to_dict()
        data['type'] = 'savings'
        data['goal'] = self.goal
        data['progress'] = self.progress
        return data