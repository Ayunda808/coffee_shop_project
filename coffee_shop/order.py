class Order:
    all_orders = []

    def __init__(self, customer, coffee, price: float):
        if not (1.0 <= price <= 10.0):
            raise ValueError("Price must be between 1.0 and 10.0")
        self._price = price

        self.customer = customer
        self.coffee = coffee

        Order.all_orders.append(self)

    @property
    def customer(self):
        return self._customer

    @customer.setter
    def customer(self, value):
        from coffee_shop.customer import Customer
        if not isinstance(value, Customer):
            raise ValueError("customer must be a Customer instance")
        self._customer = value

    @property
    def coffee(self):
        return self._coffee

    @coffee.setter
    def coffee(self, value):
        from coffee_shop.coffee import Coffee
        if not isinstance(value, Coffee):
            raise ValueError("coffee must be a Coffee instance")
        self._coffee = value

    @property
    def price(self):
        return self._price
