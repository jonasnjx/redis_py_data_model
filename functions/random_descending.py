"""
insert 100 random values into redis and print them in descending order.

uses a sorted set. on insert, ZADD slots each value into sorted position by score, asc order.
ZREVRANGE just reads from largest to smallest

random values can repeat, so  each entry gets a unique member tag
"""

import random
import sys
from pathlib import Path

# allow running this file directly so it can find redis_client.py one level up
sys.path.append(str(Path(__file__).resolve().parent.parent))

from redis_client import get_redis

KEY = "randoms"
COUNT = 100
LOW, HIGH = 1, 100


def insert_random(r):
    """
    generate COUNT random values and store them in a sorted set.

    score = the random value, member = a unique tag, so duplicate values survive.
    """
    # clear first so re-running starts from an empty set
    r.delete(KEY)

    values = [random.randint(LOW, HIGH) for _ in range(COUNT)]

    # mapping is {member: score}; the unique item:i tag keeps duplicate values
    mapping = {f"item:{i}": value for i, value in enumerate(values)}
    r.zadd(KEY, mapping)


def print_descending(r):
    """
    read the sorted set back and print the values largest to smallest.
    """
    # withscores returns (member, score) pairs; the score is the value we want
    pairs = r.zrevrange(KEY, 0, -1, withscores=True)
    for _member, score in pairs:
        print(int(score))


def main():
    r = get_redis()
    insert_random(r)
    print_descending(r)


if __name__ == "__main__":
    main()
