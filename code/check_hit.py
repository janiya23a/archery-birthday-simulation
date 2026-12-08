points = [(0.3, 0.4), (0.9, 0.9), (0.5, 0.5)]
for x, y in points:
    if x * x + y * y <= 1:
        print(x, y, "Hit")
    else:
        print(x, y, "Miss")
