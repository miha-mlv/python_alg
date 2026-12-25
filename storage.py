import json
from math import isfinite

from BusinessAccount import BusinessAccount
from SavingsAccount import SavingsAccount
from SavingsAccount import GoalError
from account import Account
from bank import Bank

ACCOUNTS_FILE = 'accounts.json'

def save_bank(bank):
    accounts = []
    if not bank.accounts:
        data = {'next_id': bank.next_id, 'accounts': accounts}
        with open(ACCOUNTS_FILE, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    for account in bank.accounts:
        accounts.append(account.to_dict())
        data = {'next_id': bank.next_id, 'accounts': accounts}
        with open(ACCOUNTS_FILE, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

def account_from_dict(data):
    if data['type'] == 'buisness':
        data = {**data, 'type': 'business'}
    if data['type'] == 'savings':
        account = SavingsAccount(data['owner'], data.get('goal', 0))
        goal = data.get('goal', 0)
        if type(goal) not in (int, float) or (isinstance(goal, float) and not isfinite(goal)):
            raise GoalError('цель должна быть числом')
        if goal < 0:
            raise GoalError(f'цель не может быть отрицательной: {goal}')
        account.goal = goal
    elif data['type'] == 'business':
        account = BusinessAccount(data['owner'], 0)
    else:
        account = Account(data['owner'], 0)
    account.balance = data['balance']
    account.id = data.get('id')
    return account

def load_bank():
    with open(ACCOUNTS_FILE, encoding='utf-8') as file:
        data = json.load(file)
    bank = Bank('ВИШ БАНК')
    for item in data['accounts']:
        bank.open(account_from_dict(item))
    bank.next_id = data['next_id']
    return bank
