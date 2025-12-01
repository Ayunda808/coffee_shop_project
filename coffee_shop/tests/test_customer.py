import pytest
from coffee_shop.customer import Customer
from coffee_shop.coffee import Coffee
from coffee_shop.order import Order

def setup_function():
    Customer.all_customers.clear()
    Coffee.all_coffees.clear()
    Order.all_orders.clear()

def test_customer_name_validation():
    with pytest.raises(ValueError):
        Customer("")
    with pytest.raises(ValueError):
        Customer("a"*16)
    c = Customer("Ryan")
    assert c.name == "Ryan"

def test_create_order_and_orders_method():
    c = Customer("Ryan")
    coffee = Coffee("Latte")
    c.create_order(coffee, 5.0)
    orders = c.orders()
    assert len(orders) == 1
    assert orders[0].coffee == coffee
    assert orders[0].price == 5.0

def test_coffees_method_returns_unique():
    c = Customer("Ryan")
    coffee1 = Coffee("Latte")
    coffee2 = Coffee("Espresso")
    c.create_order(coffee1, 5.0)
    c.create_order(coffee1, 6.0)
    c.create_order(coffee2, 7.0)
    coffees = c.coffees()
    assert coffee1 in coffees
    assert coffee2 in coffees
    assert len(coffees) == 2

def test_most_aficionado():
    c1 = Customer("Ryan")
    c2 = Customer("Alice")
    coffee = Coffee("Latte")
    c1.create_order(coffee, 5.0)
    c1.create_order(coffee, 3.0)
    c2.create_order(coffee, 6.0)
    top = Customer.most_aficionado(coffee)
    assert top == c1

def test_most_aficionado_no_orders():
    coffee = Coffee("Latte")
    assert Customer.most_aficionado(coffee) is None
