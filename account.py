class Account:
    usd_rate = 80

    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance
        self.id = None

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError('Баланс должен быть числом')
        if value < 0:
            raise ValueError('Баланс не может быть отрицательным')
        self.__balance = value

    @property
    def balance_usd(self):
        return round(self.__balance / Account.usd_rate, 2)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("сумма должна быть больше нуля")
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError(f'недостаточно средств: на счете {self.__balance}')
        self.__balance -= amount

    def __str__(self):
        return f'Cчёт {self.owner}: {self.__balance} руб.'

    def month_end(self):
        """Конец месяца: на обычном счете ничего не происходит"""

    def to_dict(self):
        return {'id': self.id, 'type': 'account', 'owner': self.owner, 'balance': self.balance, 'balance_usd': self.balance_usd}

if __name__ == '__main__':
    anna = Account('Аня', 25000)
    print(anna.balance_usd)
    anna.balance += 100
    print(anna)

    try:
        anna.balance = -5000
    except ValueError as e:
        print(e)

    try:
        anna.balance = 'миллион'
    except ValueError as e:
        print(e)

    print(anna)