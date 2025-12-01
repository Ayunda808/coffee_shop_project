from coffee_shop.order import Order
from coffee_shop.coffee import Coffee

class Customer:
    all_customers = []

    def __init__(self, name: str):
        self.name = name
        Customer.all_customers.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not (1 <= len(value) <= 15):
            raise ValueError("Customer name must be 1-15 characters")
        self._name = value

    def orders(self):
        return [order for order in Order.all_orders if order.customer == self]

    def coffees(self):
        return list({order.coffee for order in self.orders()})

    def create_order(self, coffee, price):
        if not isinstance(coffee, Coffee):
            raise ValueError("Must provide a Coffee instance")
        Order(self, coffee, price)

    @classmethod
    def most_aficionado(cls, coffee):
        max_spent = 0
        top_customer = None
        for customer in cls.all_customers:
            total = sum(order.price for order in customer.orders() if order.coffee == coffee)
            if total > max_spent:
                max_spent = total
                top_customer = customer
        return top_customer
