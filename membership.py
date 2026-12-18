class Membership:
    def __init__(self, owner, visits=0):
        self.owner = owner
        self.visits = visits
        self._log = []
        self.__code = '0000'

    @property
    def visits(self):
        return self.__visits

    @visits.setter
    def visits(self, value):
        if type(value) is not int:
            raise ValueError('количество занятий должно быть целым числом')
        if value < 0:
            raise ValueError('количество занятий не может быть отрицательным')
        self.__visits = value

    def buy(self, count):
        if type(count) is not int:
            raise ValueError('количество занятий должно быть целым числом')
        if count <= 0:
            raise ValueError('купить можно только больше нуля занятий')
        self.visits += count

    def visit(self, date):
        if self.visits == 0:
            raise ValueError(f'{self.owner}: занятия закончились')
        self.visits -= 1
        self._log.append(date)

    def get_log(self):
        return self._log.copy()

    def check_code(self, code):
        return self.__code == code

    def change_code(self, old, new):
        if not self.check_code(old):
            raise ValueError('неверный код')
        if not isinstance(new, str) or len(new) != 4 or not new.isdecimal():
            raise ValueError('код должен состоять из четырёх цифр')
        self.__code = new

    def __str__(self):
        return f'Абонемент {self.owner}: осталось занятий {self.visits}'
