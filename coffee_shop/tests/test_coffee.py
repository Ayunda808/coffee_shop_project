import pytest
from coffee_shop.customer import Customer
from coffee_shop.coffee import Coffee
from coffee_shop.order import Order

def setup_function():
    Customer.all_customers.clear()
    Coffee.all_coffees.clear()
    Order.all_orders.clear()

def test_coffee_name_validation():
    with pytest.raises(ValueError):
        Coffee("ab")
    coffee = Coffee("Latte")
    assert coffee.name == "Latte"

def test_orders_and_customers_methods():
    c1 = Customer("Ryan")
    c2 = Customer("Alice")
    coffee = Coffee("Latte")
    c1.create_order(coffee, 5.0)
    c2.create_order(coffee, 6.0)
    orders = coffee.orders()
    customers = coffee.customers()
    assert len(orders) == 2
    assert c1 in customers and c2 in customers

def test_num_orders_and_average_price():
    c1 = Customer("Ryan")
    c2 = Customer("Alice")
    coffee = Coffee("Latte")
    c1.create_order(coffee, 4.0)
    c2.create_order(coffee, 6.0)
    assert coffee.num_orders() == 2
    assert coffee.average_price() == 5.0

def test_average_price_no_orders():
    coffee = Coffee("Latte")
    assert coffee.average_price() == 0
