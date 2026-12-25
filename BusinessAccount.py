from account import Account


class BusinessAccount(Account):

    fee_percent = 1
    service_fee = 500

    def withdraw(self, amount):
        fee = round(amount * BusinessAccount.fee_percent / 100)
        super().withdraw(amount + fee)

    def __str__(self):
        return f'Cчёт Компании {self.owner}: {self.balance} руб.'

    def month_end(self):
        self.balance -= BusinessAccount.service_fee

    def to_dict(self):
        data = super().to_dict()
        data['type'] = 'buisness'
        return data