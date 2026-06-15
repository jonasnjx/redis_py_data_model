## Prerequisites

- Python 3.9 or newer
- A Redis instance. Either:
  - a free Redis Cloud database, or
  - a local instance: `docker run -p 6379:6379 redis`

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
```

Then edit `.env` with your connection details:

```
REDIS_HOST=your-host
REDIS_PORT=your-port
REDIS_PASSWORD=your-password
```

For a local Docker instance the defaults work and the password can be left blank.

## Project structure

```
redis_data_model/
  redis_client.py        shared connection helper, reads .env
  requirements.txt       redis, python-dotenv
  .env.example           connection template
  functions/             experiments
    insert_and_reverse.py
    random_descending.py
  app/                   
    cart.py              cart operations
    cart_app.py          interactive cart cli menu
```

## Running the examples

### Ordered values with a List

```bash
python functions/insert_and_reverse.py
```

Stores 1 to 100 in a List with `RPUSH`, reads the whole list with `LRANGE`

### Sorted values with a Sorted Set

```bash
python functions/random_descending.py
```

Stores 100 random values in a Sorted Set and prints them largest to smallest with
`ZREVRANGE`

### Shopping cart with Hashes

```bash
python app/cart_app.py
```

Follow the menu to manage a user's cart (add item, set quantity, remove, view, clear,
checkout)