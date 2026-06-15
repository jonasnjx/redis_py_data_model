"""
interactive command-line app for the redis-backed shopping cart.
"""

import sys
from pathlib import Path

# allow running this file directly so it can find redis_client.py and cart.py
sys.path.append(str(Path(__file__).resolve().parent.parent))

import cart
from redis_client import get_redis

MENU = """
1) add item
2) set quantity
3) remove item
4) view cart
5) clear cart
6) checkout
0) quit
"""


def show_cart(r, user_id):
    items = cart.view_cart(r, user_id)
    if not items:
        print("  (cart is empty)")
        return
    for sku, qty in items.items():
        print(f"  {sku} x {qty}")


def main():
    r = get_redis()

    user_id = input("user id: ").strip()

    while True:
        print(MENU)
        choice = input("choose: ").strip()

        if choice == "1":
            sku = input("sku: ").strip()
            qty = int(input("qty (default 1): ").strip() or "1")
            cart.add_item(r, user_id, sku, qty)
            show_cart(r, user_id)
        elif choice == "2":
            sku = input("sku: ").strip()
            qty = int(input("qty: ").strip())
            cart.set_quantity(r, user_id, sku, qty)
            show_cart(r, user_id)
        elif choice == "3":
            sku = input("sku: ").strip()
            cart.remove_item(r, user_id, sku)
            show_cart(r, user_id)
        elif choice == "4":
            show_cart(r, user_id)
        elif choice == "5":
            cart.clear_cart(r, user_id)
            print("cart cleared")
        elif choice == "6":
            items = cart.checkout(r, user_id)
            print("checked out:")
            for sku, qty in items.items():
                print(f"  {sku} x {qty}")
        elif choice == "0":
            break
        else:
            print("unknown choice")


if __name__ == "__main__":
    main()
