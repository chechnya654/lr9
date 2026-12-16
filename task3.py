def func():
    players=[]
    for _ in range(5):
        s,h = input().split()
        players.append([int(h), s])
        players.sort()

    return players

print(func())