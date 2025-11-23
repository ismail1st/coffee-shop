class Coffee:
                 

    all = []

    def __init__(self, name):
        self._name = None
        self.name = name
        Coffee.all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Coffee name must be a string")
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Coffee name must be at least 3 characters long")
        self._name = value

    def orders(self):
        """Return orders containing this coffee."""
        from order import Order
        return [order for order in Order.all if order.coffee is self]

    def customers(self):
        """Return who ordered this coffee."""
        return list({order.customer for order in self.orders()})

    def num_orders(self):
        return len(self.orders())

    def average_price(self):
        orders = self.orders()
        return sum(order.price for order in orders) / len(orders) if orders else 0.0

    def __repr__(self):
        return f"<Coffee {self.name}>"
