from math import isfinite

from flask import Flask

from SavingsAccount import SavingsAccount
from storage import load_bank
from flask import request
from storage import save_bank
from storage import account_from_dict

app = Flask(__name__)
app.json.ensure_ascii = False
app.json.sort_keys = False

@app.get('/accounts')
def get_accounts():
    bank = load_bank()
    result = []
    for account in bank.accounts:
        result.append(account.to_dict())
    return result

@app.get('/accounts/<int:account_id>')
def get_account(account_id):
    bank = load_bank()
    account = bank.find_by_id(account_id)
    if account is None:
        return {'error': f'счет {account_id} не найден'}, 404
    return account.to_dict()

@app.post('/accounts')
def create_account():
    data = request.json
    try:
        account = account_from_dict(data)
    except ValueError as e:
        return {'error': str(e)}, 400
    account.id = None
    bank = load_bank()
    bank.open(account)
    save_bank(bank)
    return account.to_dict(), 201

@app.put('/accounts/<int:account_id>')
def replace_account(account_id):
    bank = load_bank()
    old_account = bank.find_by_id(account_id)
    if old_account is None:
        return {'error': f'счет {account_id} не найден'}, 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return {'error': 'ожидается JSON-объект'}, 400

    try:
        account_type = data['type']
        if account_type not in ('account', 'savings', 'business', 'buisness'):
            raise ValueError('неизвестный тип счета')
        owner = data['owner']
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError('имя владельца не может быть пустым')
        balance = data['balance']
        if isinstance(balance, bool) or (isinstance(balance, float) and not isfinite(balance)):
            raise ValueError('Баланс должен быть числом')
        if account_type == 'savings' and 'goal' not in data:
            raise KeyError('goal')
        new_account = account_from_dict(data)
        new_account.id = account_id
        result = new_account.to_dict()
    except KeyError as error:
        return {'error': f'отсутствует поле {error.args[0]}'}, 400
    except (ValueError, OverflowError) as error:
        return {'error': str(error)}, 400

    position = bank.accounts.index(old_account)
    bank.accounts[position] = new_account
    save_bank(bank)
    return result, 200

@app.patch('/accounts/<int:account_id>')
def update_account(account_id):
    bank = load_bank()
    account = bank.find_by_id(account_id)
    if account is None:
        return {'error': f'счет {account_id} не найден'}, 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return {'error': 'ожидается JSON-объект'}, 400

    owner = data.get('owner', account.owner)
    if 'owner' in data and (not isinstance(owner, str) or not owner.strip()):
        return {'error': 'имя владельца не может быть пустым'}, 400

    if 'goal' in data:
        if not isinstance(account, SavingsAccount):
            return {'error': 'цель есть только у накопительного счета'}, 400
        goal = data['goal']
        if type(goal) not in (int, float) or (isinstance(goal, float) and not isfinite(goal)):
            return {'error': 'цель должна быть числом'}, 400
        if goal < 0:
            return {'error': 'цель не может быть отрицательной'}, 400
        account.goal = goal

    account.owner = owner
    try:
        result = account.to_dict()
    except OverflowError as error:
        return {'error': str(error)}, 400
    save_bank(bank)
    return result, 200

@app.delete('/accounts/<int:account_id>')
def delete_account(account_id):
    bank = load_bank()
    account = bank.find_by_id(account_id)
    if account is None:
        return {'error': f'счет {account_id} не найден'}, 404
    if account.balance != 0:
        return {'error': f'на счете остались деньги: {account.balance} руб.'}, 409

    bank.close(account)
    save_bank(bank)
    return '', 204

if __name__ == '__main__':
    app.run(debug=True)
