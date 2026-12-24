def consume(rows, store):
    for key, amount in rows:
        if type(amount) is not int or amount < 0 or amount > 999:
            raise ValueError("quantity")
        store[key] = amount
