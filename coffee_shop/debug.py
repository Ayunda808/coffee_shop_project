from coffee_shop.customer import Customer
from coffee_shop.coffee import Coffee

# Create customers
c1 = Customer("Ryan")
c2 = Customer("Alice")

# Create coffees
coffee1 = Coffee("Latte")
coffee2 = Coffee("Espresso")

# Create orders
c1.create_order(coffee1, 5.0)
c1.create_order(coffee2, 6.0)
c2.create_order(coffee1, 4.0)

# Test relationships
print("Customers who ordered Latte:", [c.name for c in coffee1.customers()])
print("Average price of Latte:", coffee1.average_price())
print("Most aficionado of Latte:", Customer.most_aficionado(coffee1).name)
