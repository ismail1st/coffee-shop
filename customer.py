class Customer:
    

    all = []

    def __init__(self, name):
        self._name = None
        self.name = name
        Customer.all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Customer name must be a string")
        value = value.strip()
        if not (1 <= len(value) <= 15):
            raise ValueError("Customer name must be between 1 and 15 characters")
        self._name = value

    def orders(self):
        """Return all orders placed by this customer."""
        from order import Order
        return [order for order in Order.all if order.customer is self]

    def coffees(self):
        """Return all unique coffees this customer has ordered."""
        return list({order.coffee for order in self.orders()})

    def create_order(self, coffee, price):
        """Create a new order for this customer."""
        from order import Order
        return Order(self, coffee, price)

    @classmethod
    def most_aficionado(cls, coffee):
        """Return the customer who spent the most on a specific coffee."""
        from order import Order
        totals = {}
        for order in Order.all:
            if order.coffee is coffee:
                totals[order.customer] = totals.get(order.customer, 0) + order.price
        if not totals:
            return None
        return max(totals.items(), key=lambda x: x[1])[0]

    def __repr__(self):
        return f"<Customer {self.name}>"
