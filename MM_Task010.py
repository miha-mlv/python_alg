class Device:
    discount = 0

    def __init__(self, name, brand, price, quantity=1):
        self.name = name
        self.brand = brand
        self.price = price
        self.quantity = quantity

    def final_price(self):
        return self.price * (100 - Device.discount) // 100

    def __str__(self):
        return (
            f"{self.name} {self.brand} — "
            f"{self.final_price()} руб., {self.quantity} шт."
        )


class Store:
    def __init__(self, name):
        self.name = name
        self.devices = []

    def add(self, device):
        self.devices.append(device)

    def find(self, name):
        for device in self.devices:
            if device.name == name:
                return device
        return None

    def sell(self, name, count=1):
        device = self.find(name)
        if device is None:
            raise ValueError(f"товара «{name}» нет в магазине")
        if type(count) is not int or count < 1:
            raise ValueError("количество должно быть целым числом больше нуля")
        if device.quantity < count:
            raise ValueError(f"«{name}»: в наличии только {device.quantity} шт.")

        device.quantity -= count
        return device.final_price() * count

    def in_stock(self):
        return [device for device in self.devices if device.quantity > 0]

    def transfer(self, name, other):
        device = self.find(name)
        if device is None:
            raise ValueError(f"товара «{name}» нет в магазине")

        self.devices.remove(device)
        other.add(device)

    def __str__(self):
        return f"{self.name}: товаров {len(self.devices)}"


def main():
    store = Store("ТехноМир")
    store.add(Device("Смартфон", "Samsung", 30000, 5))
    store.add(Device("Ноутбук", "Lenovo", 65000, 2))
    store.add(Device("Наушники", "Sony", 8000, 10))
    store.add(Device("Телевизор", "LG", 45000, 3))
    store.add(Device("Планшет", "Apple", 55000))

    print(store)

    print("\nТовары по цене:")
    for device in sorted(store.devices, key=lambda device: device.final_price()):
        print(f"  {device}")

    print("\nТовары по бренду:")
    for device in sorted(store.devices, key=lambda device: device.brand):
        print(f"  {device}")

    headphones_total = store.sell("Наушники", 3)
    tablet_total = store.sell("Планшет")
    print(f"\nПродали наушники, к оплате: {headphones_total} руб.")
    print(f"Продали планшет, к оплате: {tablet_total} руб.")

    print()
    for name in ("Планшет", "Фотоаппарат"):
        try:
            store.sell(name)
        except ValueError as error:
            print(f"Ошибка: {error}")

    print("\nВ наличии:")
    for device in sorted(store.in_stock(), key=lambda device: device.name):
        print(f"  {device}")

    Device.discount = 20
    print(f"\nЧёрная пятница, скидка {Device.discount}%")
    phones_total = store.sell("Смартфон", 2)
    print(f"Продали два смартфона, к оплате: {phones_total} руб.")

    branch = Store("ТехноМир на Ленина")
    store.transfer("Телевизор", branch)
    print()
    print(store)
    print(branch)
    for device in branch.devices:
        print(f"  {device}")


if __name__ == "__main__":
    main()
