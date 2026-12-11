p_different = 1
n = 0
while True:
    p_different = p_different * (365 - n) / 365
    n = n + 1
    if 1 - p_different > 0.5:
        break
print("Smallest group size:", n)
print("Probability:", 1 - p_different)
