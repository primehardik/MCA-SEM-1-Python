LOW_STOCK_LIMIT = 2

stock = {
    "dog food": 10,
    "cat food": 3,
    "leash": 5,
    "collar": 2,
    "pet shampoo": 4,
}

prices = {
    "dog food": 250.0,
    "cat food": 200.0,
    "leash": 150.0,
    "collar": 120.0,
    "pet shampoo": 180.0,
}

cart = []       # Stores tuples: (item, qty, unit_price, item_total)
sales_log = []  # Stores tuples: (item, qty, total_bill)


def check_low_stock(item: str) -> None:
    if item in stock and stock[item] <= LOW_STOCK_LIMIT:
        print(f"Low-Stock Alert: Only {stock[item]} {item.title()} left! Please restock.")


def show_stock() -> None:
    print("\n--- Current Store Stock ---")
    for item, qty in stock.items():
        price = prices.get(item, 100.0)
        print(f"{item.title()} | Qty: {qty} | Price: {price:.2f}")
        if qty <= LOW_STOCK_LIMIT:
            print(f"  -> Low-Stock Alert for {item.title()}")


def add_stock() -> None:
    item = input("Enter item name to stock up: ").strip().lower()
    if not item:
        print("Item name cannot be empty.")
        return

    try:
        qty = int(input("Enter quantity to add: ").strip())
    except ValueError:
        print("Please enter a valid number.")
        return

    if qty <= 0:
        print("Quantity must be greater than 0.")
        return

    if item in stock:
        stock[item] += qty
    else:
        stock[item] = qty
        try:
            price = float(input("Enter price for this new item: ").strip())
            prices[item] = price if price > 0 else 100.0
        except ValueError:
            prices[item] = 100.0

    print(f"Updated! {item.title()} now has {stock[item]} in stock.")


def reserved_in_cart(item: str) -> int:
    total = 0
    for cart_item, qty, _, _ in cart:
        if cart_item == item:
            total += qty
    return total


def add_to_cart() -> None:
    item = input("What item does the customer want? ").strip().lower()
    available = stock.get(item, 0) - reserved_in_cart(item)

    if available <= 0:
        print("Available in stock? No")
        return

    print(f"Available in stock? Yes ({available} available to add)")
    try:
        needed = int(input("How many to add to cart? ").strip())
    except ValueError:
        print("Please enter a valid number.")
        return

    if needed <= 0:
        print("Quantity must be greater than 0.")
    elif needed > available:
        print(f"No, only {available} available right now.")
    else:
        unit_price = prices.get(item, 100.0)
        item_total = unit_price * needed
        cart.append((item, needed, unit_price, item_total))
        print(f"Added {needed} x {item.title()} to cart (Subtotal: {item_total:.2f}).")


def view_cart() -> None:
    if not cart:
        print("\nShopping cart is empty.")
        return

    print("\n--- Shopping Cart ---")
    grand_total = 0.0
    for idx, (item, qty, unit_price, item_total) in enumerate(cart, start=1):
        grand_total += item_total
        print(f"{idx}. {item.title()} x {qty} @ {unit_price:.2f} = {item_total:.2f}")
    print(f"Cart Total: {grand_total:.2f}")


def checkout_cart() -> None:
    if not cart:
        print("\nCart is empty. Nothing to checkout.")
        return

    grand_total = 0.0
    print("\n--- Final Bill ---")
    for item, qty, unit_price, item_total in cart:
        if stock.get(item, 0) < qty:
            print(f"Skipped {item.title()}: stock changed and is insufficient.")
            continue

        stock[item] -= qty
        grand_total += item_total
        sales_log.append((item, qty, item_total))
        print(f"{item.title()} x {qty} = {item_total:.2f}")
        check_low_stock(item)

    print(f"Total Amount Paid: {grand_total:.2f}")
    cart.clear()


def main() -> None:
    while True:
        print("\n=== Pet Supply Store ===")
        print("1. Stock up items")
        print("2. Add item to cart (check stock)")
        print("3. View cart")
        print("4. Checkout & generate bill")
        print("5. View store stock")
        print("6. Exit")

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            add_stock()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            view_cart()
        elif choice == "4":
            checkout_cart()
        elif choice == "5":
            show_stock()
        elif choice == "6":
            print("Exiting store program.")
            break
        else:
            print("Invalid choice. Enter 1 to 6.")


if __name__ == "__main__":
    main()
