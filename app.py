from flask import Flask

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

if __name__ == '__main__':
    app.run(debug=True)