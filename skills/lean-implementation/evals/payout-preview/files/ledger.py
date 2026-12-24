def available(account, rows):
    total = 0
    for row in rows:
        if row["owner"] != account or row["state"] != "captured":
            continue
        net = row["gross"] - row.get("refund", 0)
        total += max(0, net - (net * 3 + 99) // 100)
    return total
