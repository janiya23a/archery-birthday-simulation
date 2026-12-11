import csv
file = open("../task1/task1_results.csv")
rows = csv.reader(file)
next(rows)
totals = {}
counts = {}
for row in rows:
    n = row[0]
    pi = float(row[4])
    totals[n] = totals.get(n, 0) + pi
    counts[n] = counts.get(n, 0) + 1
for n in totals:
    print(n, totals[n] / counts[n])
file.close()
