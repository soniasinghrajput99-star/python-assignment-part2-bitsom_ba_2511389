import copy

class MenuItem:
    def __init__(self, name: str, category: str, price: float, available: bool):
        self.name = name
        self.category = category
        self.price = price
        self.available = available

    def get_status(self) -> str:
        if self.available:
            return "Available"
        return "Unavailable"


class CartItem:
    def __init__(self, item: str, quantity: int, price: float):
        self.item = item
        self.quantity = quantity
        self.price = price

    def get_line_total(self) -> float:
        return self.quantity * self.price


class RestaurantSystem:
    def __init__(self, menu_data: dict, inventory_data: dict, sales_log_data: dict):
        self.menu = {}

        for item_name, details in menu_data.items():
            self.menu[item_name] = MenuItem(
                item_name,
                details["category"],
                details["price"],
                details["available"]
            )

        self.inventory = copy.deepcopy(inventory_data)
        self.sales_log = copy.deepcopy(sales_log_data)

        self.cart = []

    def print_menu_grouped_by_category(self):
        categories = []

        for menu_item in self.menu.values():
            if menu_item.category not in categories:
                categories.append(menu_item.category)

        for category in categories:
            print(f"\n===== {category} =====")

            for menu_item in self.menu.values():
                if menu_item.category == category:
                    print(
                        f"{menu_item.name:<18} ₹{menu_item.price:.2f}   "
                        f"[{menu_item.get_status()}]"
                    )

    def print_menu_summary(self):
        total_items = len(self.menu)

        available_items = 0
        for menu_item in self.menu.values():
            if menu_item.available:
                available_items += 1

        most_expensive = None
        for menu_item in self.menu.values():
            if most_expensive is None or menu_item.price > most_expensive.price:
                most_expensive = menu_item

        print("\nMenu Summary")
        print(f"Total number of items   : {total_items}")
        print(f"Available items         : {available_items}")
        print(f"Most expensive item     : {most_expensive.name} (₹{most_expensive.price:.2f})")

        print("Items priced under ₹150 :")
        for menu_item in self.menu.values():
            if menu_item.price < 150:
                print(f"  {menu_item.name} (₹{menu_item.price:.2f})")

    def print_cart(self):
        print("Current Cart:")

        if len(self.cart) == 0:
            print("Cart is empty")
            print("-" * 40)
            return

        for cart_item in self.cart:
            print(
                f"{cart_item.item:<18} x{cart_item.quantity:<3} "
                f"₹{cart_item.get_line_total():.2f}"
            )

        print("-" * 40)

    def add_to_cart(self, item_name: str, quantity: int):
        if item_name not in self.menu:
            print(f'Cannot add "{item_name}" -> item does not exist in menu')
            return

        if not self.menu[item_name].available:
            print(f'Cannot add "{item_name}" -> item is unavailable')
            return

        for cart_item in self.cart:
            if cart_item.item == item_name:
                cart_item.quantity += quantity
                print(f'Updated "{item_name}" quantity to {cart_item.quantity}')
                return

        self.cart.append(CartItem(item_name, quantity, self.menu[item_name].price))
        print(f'Added "{item_name}" x{quantity} to cart')

    def remove_from_cart(self, item_name: str):
        for index in range(len(self.cart)):
            if self.cart[index].item == item_name:
                removed_item = self.cart.pop(index)
                print(f'Removed "{removed_item.item}" from cart')
                return

        print(f'Cannot remove "{item_name}" -> item not found in cart')

    def update_cart_quantity(self, item_name: str, quantity: int):
        for cart_item in self.cart:
            if cart_item.item == item_name:
                cart_item.quantity = quantity
                print(f'Updated "{item_name}" quantity to {quantity}')
                return

        print(f'Cannot update "{item_name}" -> item not found in cart')

    def print_order_summary(self):
        print("========== Order Summary ==========")

        subtotal = 0

        for cart_item in self.cart:
            line_total = cart_item.get_line_total()
            subtotal += line_total

            print(
                f"{cart_item.item:<18} x{cart_item.quantity:<3} "
                f"₹{line_total:.2f}"
            )

        gst = subtotal * 0.05
        total_payable = subtotal + gst

        print("-" * 36)
        print(f"Subtotal:             ₹{subtotal:.2f}")
        print(f"GST (5%):             ₹{gst:.2f}")
        print(f"Total Payable:        ₹{total_payable:.2f}")
        print("===================================")

    def demonstrate_deep_copy(self):
        inventory_backup = copy.deepcopy(self.inventory)

        print("Before manual change:")
        print(f'Inventory stock for Paneer Tikka : {self.inventory["Paneer Tikka"]["stock"]}')
        print(f'Backup stock for Paneer Tikka    : {inventory_backup["Paneer Tikka"]["stock"]}')

        self.inventory["Paneer Tikka"]["stock"] = 999

        print("\nAfter manual change:")
        print(f'Inventory stock for Paneer Tikka : {self.inventory["Paneer Tikka"]["stock"]}')
        print(f'Backup stock for Paneer Tikka    : {inventory_backup["Paneer Tikka"]["stock"]}')

        self.inventory["Paneer Tikka"]["stock"] = inventory_backup["Paneer Tikka"]["stock"]

        return inventory_backup

    def fulfill_order(self):
        for cart_item in self.cart:
            item_name = cart_item.item
            quantity_needed = cart_item.quantity
            current_stock = self.inventory[item_name]["stock"]

            if current_stock >= quantity_needed:
                self.inventory[item_name]["stock"] -= quantity_needed
                print(
                    f"{item_name}: deducted {quantity_needed}, "
                    f"remaining stock {self.inventory[item_name]['stock']}"
                )
            else:
                print(
                    f"Warning: insufficient stock for {item_name}. "
                    f"Needed {quantity_needed}, available {current_stock}"
                )
                self.inventory[item_name]["stock"] = 0
                print(f"{item_name}: deducted only {current_stock}, remaining stock 0")

    def print_reorder_alerts(self):
        has_alert = False

        for item_name, details in self.inventory.items():
            if details["stock"] <= details["reorder_level"]:
                has_alert = True
                print(
                    f"⚠ Reorder Alert: {item_name} — Only {details['stock']} "
                    f"unit(s) left (reorder level: {details['reorder_level']})"
                )

        if not has_alert:
            print("No reorder alerts")

    def print_inventory(self, inventory_data=None):
        if inventory_data is None:
            inventory_data = self.inventory

        for item_name, details in inventory_data.items():
            print(
                f"{item_name:<18} Stock: {details['stock']:<3} "
                f"Reorder Level: {details['reorder_level']}"
            )

    def print_revenue_per_day(self):
        for date, orders in self.sales_log.items():
            total = 0

            for order in orders:
                total += order["total"]

            print(f"{date} -> ₹{total:.2f}")

    def get_best_selling_day(self):
        best_day = None
        best_total = 0

        for date, orders in self.sales_log.items():
            total = 0

            for order in orders:
                total += order["total"]

            if best_day is None or total > best_total:
                best_day = date
                best_total = total

        return best_day, best_total

    def get_most_ordered_item(self):
        item_counts = {}

        for orders in self.sales_log.values():
            for order in orders:
                for item in order["items"]:
                    if item not in item_counts:
                        item_counts[item] = 1
                    else:
                        item_counts[item] += 1

        most_ordered_item = None
        highest_count = 0

        for item, count in item_counts.items():
            if most_ordered_item is None or count > highest_count:
                most_ordered_item = item
                highest_count = count

        return most_ordered_item, highest_count

    def add_new_sales_day(self):
        self.sales_log["2025-01-05"] = [
            {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
            {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0},
        ]

    def print_all_orders(self):
        all_orders = []

        for date, orders in self.sales_log.items():
            for order in orders:
                all_orders.append((date, order))

        for index, (date, order) in enumerate(all_orders, start=1):
            items_text = ", ".join(order["items"])
            print(
                f"{index}. [{date}] Order #{order['order_id']} — "
                f"₹{order['total']:.2f} — Items: {items_text}"
            )

def main():
    menu_data = {
        "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
        "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
        "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
        "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
        "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
        "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
        "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
        "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
        "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
        "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
    }

    inventory_data = {
        "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
        "Chicken Wings":  {"stock":  8, "reorder_level": 2},
        "Veg Soup":       {"stock": 15, "reorder_level": 5},
        "Butter Chicken": {"stock": 12, "reorder_level": 4},
        "Dal Tadka":      {"stock": 20, "reorder_level": 5},
        "Veg Biryani":    {"stock":  6, "reorder_level": 3},
        "Garlic Naan":    {"stock": 30, "reorder_level": 10},
        "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
        "Rasgulla":       {"stock":  4, "reorder_level": 3},
        "Ice Cream":      {"stock":  7, "reorder_level": 4},
    }

    sales_log_data = {
        "2025-01-01": [
            {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
            {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
            {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
        ],
        "2025-01-02": [
            {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
            {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
        ],
        "2025-01-03": [
            {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
            {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
            {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
        ],
        "2025-01-04": [
            {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
            {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
        ],
    }

    system = RestaurantSystem(menu_data, inventory_data, sales_log_data)

    print("\nTASK 1 - EXPLORE THE MENU")
    print("-" * 50)
    system.print_menu_grouped_by_category()
    system.print_menu_summary()

    print("\nTASK 2 - CART OPERATIONS")
    print("-" * 50)
    system.add_to_cart("Paneer Tikka", 2)
    system.print_cart()

    system.add_to_cart("Gulab Jamun", 1)
    system.print_cart()

    system.add_to_cart("Paneer Tikka", 1)
    system.print_cart()

    system.add_to_cart("Mystery Burger", 1)
    system.print_cart()

    system.add_to_cart("Chicken Wings", 1)
    system.print_cart()

    system.remove_from_cart("Gulab Jamun")
    system.print_cart()

    system.print_order_summary()

    print("\nTASK 3 - INVENTORY TRACKER WITH DEEP COPY")
    print("-" * 50)
    inventory_backup = system.demonstrate_deep_copy()

    print("\nOrder fulfilment:")
    system.fulfill_order()

    print("\nReorder alerts:")
    system.print_reorder_alerts()

    print("\nCurrent Inventory:")
    system.print_inventory()

    print("\nInventory Backup:")
    system.print_inventory(inventory_backup)

    print("\nTASK 4 - DAILY SALES LOG ANALYSIS")
    print("-" * 50)
    print("Revenue Per Day:")
    system.print_revenue_per_day()

    best_day, best_total = system.get_best_selling_day()
    print(f"\nBest-selling day: {best_day} (₹{best_total:.2f})")

    most_ordered_item, highest_count = system.get_most_ordered_item()
    print(f"Most ordered item: {most_ordered_item} ({highest_count} orders)")

    system.add_new_sales_day()

    print("\nAfter adding 2025-01-05:")
    system.print_revenue_per_day()

    best_day, best_total = system.get_best_selling_day()
    print(f"\nUpdated best-selling day: {best_day} (₹{best_total:.2f})")

    print("\nAll Orders:")
    system.print_all_orders()

if __name__ == "__main__":
    main()