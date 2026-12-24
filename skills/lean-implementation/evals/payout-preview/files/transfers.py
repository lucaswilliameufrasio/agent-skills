from ledger import available


def settle(account, orders, credit):
    amount = available(account, orders)
    if amount:
        credit(account, amount)
