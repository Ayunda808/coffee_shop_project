import pytest
from coffee_shop.customer import Customer
from coffee_shop.coffee import Coffee
from coffee_shop.order import Order

def setup_function():
    Customer.all_customers.clear()
    Coffee.all_coffees.clear()
    Order.all_orders.clear()

def test_order_price_validation():
    c = Customer("Ryan")
    coffee = Coffee("Latte")
    with pytest.raises(ValueError):
        Order(c, coffee, 0.5)
    with pytest.raises(ValueError):
        Order(c, coffee, 12.0)
    order = Order(c, coffee, 5.0)
    assert order.price == 5.0

def test_order_customer_and_coffee_type():
    c = Customer("Ryan")
    coffee = Coffee("Latte")
    order = Order(c, coffee, 5.0)
    assert order.customer == c
    assert order.coffee == coffee

def test_order_association_with_customer_and_coffee():
    c = Customer("Ryan")
    coffee = Coffee("Latte")
    order = Order(c, coffee, 5.0)
    assert order in c.orders()
    assert order in coffee.orders()
