# Coffee Shop Project

## Overview

A simple Python project that models a coffee shop system.  
It handles **customers**, **drinks**, **orders**, and **baristas**.

## Features

- Create and manage **customers** and **drinks**.
- Place **orders** and assign **baristas**.
- Track order details and calculate totals.

## Example

```python
customer1 = Customer("Alice", 25, "female")
latte = Drink("Latte", 3.5)
order1 = Order(customer1, [latte])
barista1 = Barista("John")
order1.assign_barista(barista1)
print(order1)
```
