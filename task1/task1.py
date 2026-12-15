import random
import csv

def simulate(n, r):
    hits = 0
    for i in range(n):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if x * x + y * y <= r * r:
            hits = hits + 1
    p = hits / n
    pi = 4 * p / (r * r)
    return hits, p, pi

def run(r, filename):
    file = open(filename, "w", newline="")
    writer = csv.writer(file)
    writer.writerow(["N", "Run", "Hits", "Probability", "Pi"])
    for n in [1000, 10000, 100000, 1000000]:
        for run_no in range(1, 11):
            hits, p, pi = simulate(n, r)
            print(n, run_no, p, pi)
            writer.writerow([n, run_no, hits, p, pi])
    file.close()

run(1, "task1_results.csv")
run(0.5, "task1_bullseye.csv")
