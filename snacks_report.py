rows = []
sold = {}
kinds = {}
with open("snacks.txt") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        name, snack, amount = line.split(",")
        try:
            amount = int(amount)
        except ValueError:
            continue
        rows.append([name, snack, amount])
        sold[name] = amount
        if snack not in kinds:
            kinds[snack] = []
        kinds[snack].append(name)

print(len(rows))
print("Sold:", sold)
print("Kinds:", kinds)
print(len(kinds["chips"]))

with open("big.txt", "w") as out:
    for name, snack, amount in rows:
        if amount >= 3:
            out.write(name + "\n")
