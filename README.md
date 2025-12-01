# Coffee Shop Domain Model

## Description
This project is a Python object-oriented program that models a Coffee Shop domain.  
It includes three main entities: `Customer`, `Coffee`, and `Order`, with relationships and aggregation methods implemented.

- A `Customer` can place many `Orders`.
- A `Coffee` can have many `Orders`.
- An `Order` belongs to one `Customer` and one `Coffee`.
- Customers and Coffees have a many-to-many relationship through Orders.

---

## Features Implemented
- **Classes**:
  - `Customer` – validates name, stores orders, returns ordered coffees, can create orders.
  - `Coffee` – validates name, tracks orders, returns customers, calculates number of orders and average price.
  - `Order` – links a customer to a coffee with a price, validates price.

- **Aggregate and Association Methods**:
  - `Customer.create_order(coffee, price)`
  - `Customer.orders()`
  - `Customer.coffees()`
  - `Customer.most_aficionado(coffee)`
  - `Coffee.orders()`
  - `Coffee.customers()`
  - `Coffee.num_orders()`
  - `Coffee.average_price()`

- **Validations**:
  - Customer name must be 1–15 characters.
  - Coffee name must be at least 3 characters.
  - Order price must be between 1.0 and 10.0.

- **Testing**:
  - Full coverage using `pytest` with test files for each class.

---

## Folder Structure

coffee_shop_project/
├── init.py
├── coffee_shop/
│ ├── init.py
│ ├── customer.py
│ ├── coffee.py
│ ├── order.py
│ ├── debug.py
│ └── tests/
│ ├── test_customer.py
│ ├── test_coffee.py
│ └── test_order.py

## How to Run

1. **Activate virtual environment**:

bash
pipenv install
pipenv shell
Run tests:

bash
Copy code
PYTHONPATH=. pytest coffee_shop/tests
Run debug script to see example usage:

bash
Copy code
PYTHONPATH=. python3 coffee_shop/debug.py
Expected output:

bash
Copy code
Customers who ordered Latte: ['Ryan', 'Alice']
Average price of Latte: 4.5
Most aficionado of Latte: Ryan
Author
Ryan Branson
