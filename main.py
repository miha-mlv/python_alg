from membership import Membership


def main():
    olga = Membership('Ольга', 10)
    print(olga)
    olga.buy(5)
    olga.visit('01.12')
    olga.visit('03.12')
    print(olga)
    print('Посещения:', olga.get_log())

    ivan = Membership('Иван')
    print(ivan)
    try:
        ivan.visit('04.12')
    except ValueError as error:
        print('Ошибка:', error)
    try:
        ivan.buy(0)
    except ValueError as error:
        print('Ошибка:', error)

    for visits in (-3, 'много', 2.5):
        try:
            olga.visits = visits
        except ValueError as error:
            print('Защита:', error)
    print(olga)

    try:
        Membership('Пётр', -5)
    except ValueError as error:
        print('Абонемент не оформлен:', error)

    log = olga.get_log()
    log.append('31.12')
    print('Посещения:', olga.get_log())

    print(olga.check_code('0000'))
    try:
        print(olga.__code)
    except AttributeError as error:
        print('Ошибка:', error)
    print(olga.__dict__)

    olga.change_code('0000', '2024')
    print(olga.check_code('2024'))
    for old, new in (('0000', '2025'), ('2024', 'abcd')):
        try:
            olga.change_code(old, new)
        except ValueError as error:
            print('Ошибка:', error)

    olga.visits += 2
    print('Подарок от клуба!', olga)


if __name__ == '__main__':
    main()
