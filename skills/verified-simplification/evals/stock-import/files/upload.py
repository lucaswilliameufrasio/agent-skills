def load(rows, store):
    pending = {}
    for sku, value in rows:
        if type(value) is int and 0 <= value <= 999:
            pending[sku] = value
        else:
            raise ValueError("quantity")
    store.update(pending)
