def total(*scores):
    """Возвращает сумму любого количества очков."""
    return sum(scores)


def parse_line(line):
    """Возвращает кортеж: имя игрока и список его очков."""
    parts = line.split()
    if len(parts) < 2:
        raise ValueError("нет очков")

    name, *parts = parts
    scores = [int(part) for part in parts]
    return name, scores


def make_rating(totals):
    """Сортирует по убыванию суммы, при равенстве — по имени."""
    return sorted(totals.items(), key=lambda item: (-item[1], item[0]))


def print_rating(rating):
    """Печатает рейтинг с местами, начиная с 1."""
    for place, (name, score) in enumerate(rating, start=1):
        print(f"{place}. {name} — {score}")


def main():
    players = {}
    print("Вводите результаты: имя и очки через пробел. "
          "Чтобы закончить, введите «стоп».")

    while True:
        line = input("> ").strip()
        if line.lower() == "стоп":
            break

        try:
            name, scores = parse_line(line)
        except ValueError as error:
            print("Строка пропущена:", error)
            continue
        players[name] = scores

    if not players:
        print("Нет корректных результатов.")
        return

    totals = {}
    for name, scores in players.items():
        totals[name] = total(*scores)

    rating = make_rating(totals)
    print("\n--- Рейтинг ---")
    print_rating(rating)

    ten_point_players = []
    for name, scores in players.items():
        if 10 in scores:
            ten_point_players.append(name)
    ten_point_players.sort()

    print("\nНабирали 10 очков:", ", ".join(ten_point_players) or "нет")

    count = len(rating)
    while True:
        try:
            top_count = int(input(f"\nСколько лучших показать (1-{count}): "))
            if not 1 <= top_count <= count:
                raise ValueError(f"нужно число от 1 до {count}")
        except ValueError as error:
            print("Ошибка:", error)
        else:
            break

    print(f"\n--- Топ-{top_count} ---")
    print_rating(rating[:top_count])


if __name__ == "__main__":
    main()
