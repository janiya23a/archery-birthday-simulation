import random

def has_shared(n):
    birthdays = []
    for i in range(n):
        birthdays.append(random.randint(1, 365))
    return len(set(birthdays)) < n

def simulate(n, trials):
    count = 0
    for i in range(trials):
        if has_shared(n):
            count = count + 1
    return count / trials

print("Group of 23, 500 trials:", simulate(23, 500))

p_different = 1
n = 0
while True:
    p_different = p_different * (365 - n) / 365
    n = n + 1
    if 1 - p_different > 0.5:
        break

print("Smallest n (exact):", n)
print("Simulation for n - 1:", simulate(n - 1, 10000))
print("Simulation for n:", simulate(n, 10000))
