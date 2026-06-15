"""
Insert 1-100 into Redis and print them back in reverse order

uses a LIST because values are already ordered, & RPUSH is O(1) per insert
sorted set's ZADD is O(Log n) because it keeps the set sorted on every insert.
"""

import sys
from pathlib import Path

# allow running this file directly so it can find redis_client.py one level up
sys.path.append(str(Path(__file__).resolve().parent.parent))

from redis_client import get_redis

KEY = "numbers"


def insert_numbers(r):
    """
    store 1-100 in order using rpush (append to the right end).
    """
    # clear first so re-running does not append another 1-100 onto the list
    r.delete(KEY)
    r.rpush(KEY, *range(1, 101))


def print_reverse(r):
    """
    read the whole list back and print it from 100 down to 1.
    """
    # lrange reads forward only, so reverse for display in code
    values = r.lrange(KEY, 0, -1)
    for value in reversed(values):
        print(value)


def main():
    r = get_redis()
    insert_numbers(r)
    print_reverse(r)


if __name__ == "__main__":
    main()
