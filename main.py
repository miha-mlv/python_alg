from BusinessAccount import BusinessAccount
from SavingsAccount import SavingsAccount, GoalError
from account import Account
from bank import Bank
from storage import save_bank, load_bank


def main():

    nikita_account = Account("Nikita", 10000)

    masha_account = SavingsAccount('Masha', 10000)
    print(masha_account)
    masha_account.deposit(2000)
    masha_account.withdraw(500)
    print(masha_account, '|', masha_account.balance_usd, 'долларов')


    try:
        masha_account.balance = -1
    except ValueError as e:
        print('Защита', e)

    car_fund = SavingsAccount('Маша', 50000, 2000000)
    print(car_fund, ' цель', car_fund.goal, '| собрано: ',  car_fund.progress)

    print(type(masha_account))
    print('Проценты:', masha_account.add_interest())

    shop = BusinessAccount('ООО ВИШ', 1000000)
    shop.withdraw(100000)
    print(shop)

    bank = Bank("ВИШ БАНК")

    bank.open(nikita_account)
    bank.open(masha_account)
    bank.open(car_fund)
    bank.open(shop)

    bank.transfer('ООО ВИШ', 'Masha', 10000)

    bank.month_fee()

    try:
        SavingsAccount('Глеб', 0, goal=-1000)
    except GoalError as e:
        print("Счет не открыт", e)

    print('------REST API--------')
    for account in bank.accounts:
        print(account.id, account)

    print('По имени: ', bank.find('Маша'))
    print('По номеру: ', bank.find_by_id(3))

    for account in bank.accounts:
        print(account.to_dict())

    save_bank(bank)
    loaded = load_bank()
    for account in loaded.accounts:
        print(account.id, account)

    print('Следующий номер:', loaded.next_id)


if __name__ == '__main__':
    main()
