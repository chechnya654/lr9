p = [{"name": "Иванов", "item": "лыжи", "amount": 1, "price": 15000},
     {"name": "Петров", "item": "коньки", "amount": 3, "price": 5000},
     {"name": "Иванов", "item": "сумка", "amount": 1, "price": 2500},
     {"name": "Иванов", "item": "палки", "amount": 2, "price": 3000},
     {"name": "Петров", "item": "куртка", "amount": 1, "price": 7000},
     {"name": "Петров", "item": "куртка", "amount": 1, "price": 7000}]

def func():
    pok = []
    for x in range(len(p)):
        if p[x]["name"] not in pok:
            pok.append(p[x]["name"])
    i = []
    for x in range(len(pok)):
        d = []
        for c in p:
            if c["name"] == pok[x]:
                d.append(c)
        pokup = {}
        summ = 0
        for x in d:
            pokup[x["item"]] = pokup.get(x["item"],x["amount"]-1) + 1
            summ += x["price"] * x["amount"]

        i.append([d[0]["name"], pokup, summ])
    return i


print(func())
