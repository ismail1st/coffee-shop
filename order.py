class Order:
    

    all = []

    def __init__(self, customer, coffee, price):
        from customer import Customer
        from coffee import Coffee

        if not isinstance(customer, Customer):
            raise TypeError("Order.customer must be a Customer instance")
        if not isinstance(coffee, Coffee):
            raise TypeError("Order.coffee must be a Coffee instance")
        if not isinstance(price, (int, float)) or not (1.0 <= float(price) <= 10.0):
            raise ValueError("Price must be a number between 1.0 and 10.0")

        self.customer = customer
        self.coffee = coffee
        self.price = float(price)

        Order.all.append(self)

    def __repr__(self):
        return f"<Order {self.customer.name} ordered {self.coffee.name} for {self.price}>"
