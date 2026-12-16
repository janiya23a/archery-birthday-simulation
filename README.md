# PUSL2018 – Monte Carlo Archery & Birthday Problem

Group coursework for PUSL2018 (Computational Theory and Statistics for Computing).

## Tasks
- **Task 1:** Estimate π with a Monte Carlo archery simulation (random arrows on a 2×2 board with a circle of r = 1).
  - N = 1,000 / 10,000 / 100,000 / 1,000,000, 10 runs each.
  - Bullseye variant with r = 0.5 (π = 16p).
- **Task 2:** Birthday problem.
  - Exact P(23) = 0.5073.
  - Simulation of 500 groups of 23.
  - Smallest n with P > 0.5 is 23.
- **Bonus:** Birthday probability curve for n = 2–60 (exact vs simulated).

## Folder structure
```
.
├── README.md
├── Excel/
│   └── results.xlsx
├── task1/
│   ├── task1.py
│   ├── task1_results.csv
│   └── task1_bullseye.csv
└── code/
    ├── README.md
    ├── check_hit.py
    ├── probabilities.py
    ├── summary.py
    ├── birthday_exact.py
    ├── birthday_table.py
    ├── smallest_n.py
    ├── task2.py
    └── bonus.py
```

## How to run
1. Install Python 3.
2. Open a terminal in the folder of the script.
3. Run: `python filename.py`

Note: running `task1/task1.py` overwrites the CSV files, which are the data used in `Excel/results.xlsx` and the report. Only re-run it if you want new random results.

## Results (Task 1, main target, mean π)
| N | Mean π | Mode π |
|---|--------|--------|
| 1,000 | 3.1348 | 3.11 |
| 10,000 | 3.1508 | 3.17 |
| 100,000 | 3.1426 | 3.15 |
| 1,000,000 | 3.1411 | 3.14 |

Larger N gives estimates closer to π.

## Results (Task 2)
| n | P(shared birthday) |
|---|--------------------|
| 10 | 0.1169 |
| 20 | 0.4114 |
| 23 | 0.5073 |
| 30 | 0.7063 |
| 40 | 0.8912 |
| 60 | 0.9941 |

## Team contributions
| Member | Contribution |
|--------|--------------|
| Janindu | task1.py, Excel (results.xlsx), bonus.py, GitHub repo, final report |
| Sadeesha | task2.py |
| Tharin | summary.py |
| Aditi | check_hit.py |
| Omaya | probabilities.py |
| Binuli | birthday_exact.py |
| Timani | birthday_table.py |
| Madushi | smallest_n.py |

## Tools
Python 3 (random, csv), Microsoft Excel, GitHub.
