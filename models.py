class Product:
    """
    Класс продукта
    """
    def __init__(self, name: str, price: float, description: str, quantity: int):
        self.name = name
        self.price = price
        self.description = description
        self.quantity = quantity

    def __eq__(self, other):
        if isinstance(other, Product):
            return self.name == other.name and self.description == other.description
        return False

    def __hash__(self):
        return hash((self.name, self.description))

    def check_quantity(self, quantity: int) -> bool:
        if not isinstance(quantity, int):
            raise TypeError("Quantity must be an integer")
        return self.quantity >= quantity

    def buy(self, quantity: int):
        if not isinstance(quantity, int):
            raise TypeError("Quantity must be an integer")
        if not self.check_quantity(quantity):
            raise ValueError('Недостаточно продукта на складе.')
        self.quantity -= quantity

    def __repr__(self):
        return f"Product(name={self.name}, price={self.price}, quantity={self.quantity})"


class Cart:
    """
    Класс корзины. В нем хранятся продукты, которые пользователь хочет купить.
    """
    def __init__(self):
        self.products = {}  # {Product: int}

    def add_product(self, product: Product, buy_count: int = 1):
        if not isinstance(buy_count, int) or buy_count <= 0:
            raise ValueError("Количество должно быть положительным целым числом")
        if product not in self.products:
            self.products[product] = buy_count
        else:
            self.products[product] += buy_count

    def remove_product(self, product: Product, remove_count=None):
        if product not in self.products:
            return
        current_amount = self.products[product]
        if remove_count is None:
            # удаляем полностью
            self.products.pop(product)
        else:
            if not isinstance(remove_count, int) or remove_count <= 0:
                raise ValueError("remove_count должно быть положительным целым числом")
            if remove_count >= current_amount:
                self.products.pop(product)
            else:
                self.products[product] -= remove_count

    def clear(self):
        self.products.clear()

    def get_total_price(self) -> float:
        total = 0
        for product, count in self.products.items():
            total += product.price * count
        return total

    def buy(self):
        # Проверяем наличие всех товаров перед покупкой
        for product, quantity in self.products.items():
            if not product.check_quantity(quantity):
                raise ValueError(f"Недостаточно {product.name} на складе.")
        # Совершаем покупку
        for product, quantity in self.products.items():
            product.buy(quantity)
        self.clear()

    def __repr__(self):
        return f"Cart({self.products})"