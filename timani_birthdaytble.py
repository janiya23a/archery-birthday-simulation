for n in [10, 20, 23, 30, 40]:
    p = 1
    for i in range(n):
        p = p * (365 - i) / 365
    print(n, 1 - p)
