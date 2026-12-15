import random
import csv

def exact(n):
    p = 1
    for i in range(n):
        p = p * (365 - i) / 365
    return 1 - p

def simulate(n, trials):
    count = 0
    for t in range(trials):
        birthdays = []
        for i in range(n):
            birthdays.append(random.randint(1, 365))
        if len(set(birthdays)) < n:
            count = count + 1
    return count / trials

file = open("bonus_birthday.csv", "w", newline="")
writer = csv.writer(file)
writer.writerow(["Group_Size", "Exact", "Simulated"])
for n in range(2, 61):
    e = exact(n)
    s = simulate(n, 2000)
    print(n, round(e, 4), s)
    writer.writerow([n, e, s])
file.close()