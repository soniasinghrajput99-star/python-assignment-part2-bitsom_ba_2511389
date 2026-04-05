# Restaurant Menu & Order Management System (Python)

This project represents the second part of the assignment and focuses on using Python data structures such as dictionaries, lists, and nested data.

The objective is to build a simple restaurant management system that can:
- display the menu,
- handle a customer cart,
- manage inventory,
- and analyze sales data.

All functionality is implemented in:
`part2_order_system.py`

---

## Project Overview

Unlike Part 1, this section deals more with structured data.

The system works with pre-defined datasets, including:
- a menu containing item category, price, and availability,
- an inventory with stock levels and reorder limits,
- a sales log stored as a nested dictionary representing daily orders.

The main goal is to perform various operations on this data using loops, conditionals, and basic Python logic.

---

## Task 1 - Menu Exploration

In this task, the complete menu is displayed category-wise.

Instead of manually defining categories, they are dynamically extracted from the menu data. Each category is then used to list all relevant items along with:
- formatted price,
- availability status.

Additionally, some key statistics are computed:
- total number of menu items,
- number of available items,
- the most expensive item,
- and items priced below ₹150.

This section focuses on dictionary traversal and filtering techniques.

---

## Task 2 - Cart Management

This part simulates a customer placing an order.

The cart is maintained as a list of items, where each item includes its name, quantity, and price. The system supports:
- adding items to the cart,
- updating quantities if an item already exists,
- removing items,
- and handling invalid cases such as unavailable items or items not present in the menu.

A sequence of operations is demonstrated step-by-step, with the cart displayed after each action to show the changes.

Finally, an order summary is generated, including:
- item-wise totals,
- subtotal,
- GST (5%),
- and the final payable amount.

This section emphasizes list handling and conditional logic.

---

## Task 3 - Inventory Tracking (Deep Copy)

This task works with the inventory dataset.

Before modifying the original inventory, a separate copy is created using:
> copy.deepcopy()

This ensures that any changes made during processing do not affect the original data structure.

The system then updates stock levels based on simulated orders and checks whether items fall below their reorder threshold.

This section highlights the importance of working with copies of nested data to avoid unintended modifications.

---

## How to Run

Run the following command:

> python part2_order_system.py

The program will execute all tasks and display outputs directly in the terminal.
