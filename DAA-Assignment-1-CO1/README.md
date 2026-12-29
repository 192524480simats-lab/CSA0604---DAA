# DAA Assignment 1 — CO1

**Title:** Design, Analyse and Validate an Efficient Search Strategy for a Large-Scale Student Record System

This project compares:
1. Iterative Linear Search
2. Recursive Binary Search
3. Hash Table Search

## Files
- `REPORT.md`: task-wise report for Tasks 1–12.
- `src/search_algorithms.py`: implementations.
- `benchmark.py`: generates datasets (1,000 to 1,000,000 records), validates results and measures preprocessing and lookup time.
- `requirements.txt`: plotting dependency.

## Run (Windows PowerShell)
```powershell
py -m pip install -r requirements.txt
py benchmark.py
```
The script writes `results/benchmark_results.csv` and `results/search_performance.png`.

**Important:** Timing results depend on your computer. Run the script and use your own measured results in Tasks 9 and 10. Do not submit invented timings. Data is synthetic and contains no real student information.
