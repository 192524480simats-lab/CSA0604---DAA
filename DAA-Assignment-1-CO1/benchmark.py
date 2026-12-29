"""Run with: py benchmark.py"""
import csv
import os
import random
import time
from src.search_algorithms import (
    build_hash_index, hash_search, linear_search, recursive_binary_search
)

SIZES = [1_000, 10_000, 100_000, 1_000_000]
QUERY_COUNT = 100
SEED = 42


def make_records(n):
    return [(f"REG{i:07d}", f"Student {i}") for i in range(n)]


def measure(function, targets):
    start = time.perf_counter()
    for target in targets:
        function(target)
    return time.perf_counter() - start


def main():
    random.seed(SEED)
    os.makedirs("results", exist_ok=True)
    rows = []

    for n in SIZES:
        records = make_records(n)
        shuffled = records[:]
        random.shuffle(shuffled)
        targets = [f"REG{random.randrange(n):07d}" for _ in range(QUERY_COUNT // 2)]
        targets += [f"MISSING{i:07d}" for i in range(QUERY_COUNT // 2)]

        linear_seconds = measure(lambda key: linear_search(shuffled, key), targets)

        start = time.perf_counter()
        ordered = sorted(records, key=lambda item: item[0])
        sort_seconds = time.perf_counter() - start
        binary_seconds = measure(
            lambda key: recursive_binary_search(ordered, key), targets
        )

        start = time.perf_counter()
        index = build_hash_index(records)
        build_seconds = time.perf_counter() - start
        hash_seconds = measure(lambda key: hash_search(index, key), targets)

        # Verify successful and unsuccessful searches for every approach.
        known = records[-1][0]
        assert linear_search(shuffled, known) == records[-1]
        assert recursive_binary_search(ordered, known) == records[-1]
        assert hash_search(index, known) == records[-1]
        assert linear_search(shuffled, "NOT-FOUND") is None
        assert recursive_binary_search(ordered, "NOT-FOUND") is None
        assert hash_search(index, "NOT-FOUND") is None

        rows += [
            {"records": n, "algorithm": "Linear Search", "preprocessing_seconds": 0,
             "queries": QUERY_COUNT, "query_seconds": linear_seconds},
            {"records": n, "algorithm": "Recursive Binary Search",
             "preprocessing_seconds": sort_seconds, "queries": QUERY_COUNT,
             "query_seconds": binary_seconds},
            {"records": n, "algorithm": "Hash Table Search",
             "preprocessing_seconds": build_seconds, "queries": QUERY_COUNT,
             "query_seconds": hash_seconds},
        ]
        print(f"Finished {n:,} records")

    with open("results/benchmark_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    try:
        import matplotlib.pyplot as plt
        for algorithm in ("Linear Search", "Recursive Binary Search", "Hash Table Search"):
            data = [r for r in rows if r["algorithm"] == algorithm]
            plt.plot([r["records"] for r in data],
                     [r["query_seconds"] for r in data], marker="o", label=algorithm)
        plt.xscale("log")
        plt.yscale("log")
        plt.xlabel("Number of records")
        plt.ylabel(f"Seconds for {QUERY_COUNT} searches")
        plt.title("Search algorithm performance")
        plt.grid(True, which="both", linestyle=":")
        plt.legend()
        plt.tight_layout()
        plt.savefig("results/search_performance.png", dpi=200)
        plt.close()
    except ImportError:
        print("Matplotlib missing; CSV created, graph skipped.")
    print("Results saved in the results folder.")


if __name__ == "__main__":
    main()
