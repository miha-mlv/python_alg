class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = []
        self.next_id = 1

    def open(self, account):
        if account.id is None:
            account.id = self.next_id
            self.next_id += 1
        self.accounts.append(account)

    def find_by_id(self, account_id):
        for account in self.accounts:
            if account.id == account_id:
                return account
        return None

    def find(self, owner):
        for account in self.accounts:
            if account.owner == owner:
                return account
        return None

    def transfer(self, from_owner, to_owner, amount):
        sender = self.find(from_owner)
        receiver = self.find(to_owner)

        if sender is None or receiver is None:
            raise ValueError('счет не найден')
        sender.withdraw(amount)
        receiver.deposit(amount)


    def total(self):
        result = 0
        for account in self.accounts:
            result += account.balance
        return result

    def month_fee(self):
        for account in self.accounts:
            account.month_end()

    def close(self, account):
        self.accounts.remove(account)
