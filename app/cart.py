"""
each cart is a hash keyed by user id (cart:user:{id}) mapping sku -> quantity.
the user id in the key is what ties a cart to a user. carts get a sliding ttl
so abandoned carts expire on their own.
"""

import sys
from pathlib import Path

# allow running this file directly so it can find redis_client.py one level up
sys.path.append(str(Path(__file__).resolve().parent.parent))

# how long a cart survives without changes, in seconds
CART_TTL_SECONDS = 3600


def cart_key(user_id):
    return f"cart:user:{user_id}"


def add_item(r, user_id, sku, qty=1):
    """
    add qty of a sku to the cart, creating the line or increasing it.
    qty must be positive, otherwise raises ValueError.
    """
    if qty < 1:
        raise ValueError("quantity is outside range")
    # hincrby is atomic, so concurrent adds cannot lose a count
    r.hincrby(cart_key(user_id), sku, qty)
    _refresh_ttl(r, user_id)


def set_quantity(r, user_id, sku, qty):
    """
    set an exact quantity for a sku. qty must be positive, otherwise raises
    ValueError. to remove an item, use remove_item.
    """
    if qty < 1:
        raise ValueError("quantity is outside range")
    r.hset(cart_key(user_id), sku, qty)
    _refresh_ttl(r, user_id)


def remove_item(r, user_id, sku):
    """
    remove a sku from the cart entirely.
    """
    r.hdel(cart_key(user_id), sku)


def view_cart(r, user_id):
    """
    return the cart as a dict of sku -> quantity.
    """
    return r.hgetall(cart_key(user_id))


def clear_cart(r, user_id):
    """
    empty the cart.
    """
    r.delete(cart_key(user_id))


def checkout(r, user_id):
    """
    return the cart contents, then clear the cart.
    """
    items = view_cart(r, user_id)
    clear_cart(r, user_id)
    return items


def _refresh_ttl(r, user_id):
    # reset the abandoned-cart expiry whenever the cart changes
    r.expire(cart_key(user_id), CART_TTL_SECONDS)
