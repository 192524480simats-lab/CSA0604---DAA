# Design and Analysis of Algorithms — Assignment 1 (CO1)

## Design, Analyse and Validate an Efficient Search Strategy for a Large-Scale Student Record System

**Scenario:** A university maintains unique student Registration Numbers. The collection grows from 1,000 to 1,000,000+ records. The design challenge is 50,000 search requests per hour and new records added once per day.

> **Experiment integrity:** Run the included benchmark on your computer. Insert its actual CSV values and graph into Tasks 9–10. Execution times are hardware-dependent; this report intentionally does not invent them.

## Task 1 — Design the Algorithms (5 Marks)

### A. Iterative Linear Search
Scan records sequentially until the target registration number is found or the list ends. It works on unsorted data and needs no preprocessing.

```text
LINEAR-SEARCH(A, target)
  for i = 0 to length(A)-1
    if A[i].registration == target
      return A[i]
  return NOT_FOUND
```

### B. Recursive Binary Search
Sort records by registration number first. Compare the target with the middle key and recursively search only the half that can contain it.

```text
BINARY-SEARCH(A, target, low, high)
  if low > high: return NOT_FOUND
  mid = floor((low+high)/2)
  if A[mid].registration == target: return A[mid]
  if target < A[mid].registration
    return BINARY-SEARCH(A,target,low,mid-1)
  return BINARY-SEARCH(A,target,mid+1,high)
```

Preprocessing: sorting costs O(n log n). This cost can be amortized across many searches if the data changes infrequently.

### C. Hash Table Search
Build a dictionary mapping each registration number to its record. A lookup accesses the value using the registration number as the key.

```text
BUILD-INDEX(A)
  create empty hash table H
  for each record r in A: H[r.registration] = r
  return H

HASH-SEARCH(H,target)
  if target is a key in H: return H[target]
  return NOT_FOUND
```

Preprocessing takes expected O(n) time and O(n) extra space. Hashing is suitable for many lookups between infrequent updates.

## Task 2 — Basic Operation (2 Marks)

| Algorithm | Basic operation |
|---|---|
| Linear | Compare current record's registration number with target |
| Binary | Compare target with middle registration number |
| Hash | Hash/key lookup and equality check(s) in the selected bucket |

These operations dominate the work that changes with input size. Hash collisions may require multiple equality checks.

## Task 3 — Mathematical Time Complexity (6 Marks)

Let n be the number of records.

**Linear search:** If the target is at one-based position k, k comparisons occur. If absent, n comparisons occur. For an equally likely successful position:

[
E[C(n)]=(1+2+cdots+n)/n=(n+1)/2
]

Best Θ(1), average Θ(n), worst Θ(n). No preprocessing.

**Binary search:** Each comparison discards about half the remaining records:

[
T(n)=T(lfloor n/2floor)+c
]

There are about log₂n levels, so search is Θ(log n). Sorting costs Θ(n log n). For q searches after sorting:

[
T_{mathrm{total}}(n,q)=Theta(nlog n+qlog n)
]

**Hash search:** Building the index inserts n records, expected Θ(n). With well-distributed keys and controlled load factor, expected lookup is Θ(1). For q lookups:

[
E[T_{mathrm{total}}(n,q)]=Theta(n+q)
]

Worst-case lookup can be Θ(n) if collisions become severe; extra index memory is Θ(n).

| Strategy | Preprocessing | Search | Extra memory |
|---|---:|---:|---:|
| Linear | Θ(1) | Θ(n) worst | Θ(1) |
| Binary | Θ(n log n) sorting | Θ(log n) | Θ(log n) recursive stack, excluding sorted copy |
| Hash | Expected Θ(n) | Expected Θ(1), worst Θ(n) | Θ(n) |

## Task 4 — Best, Average and Worst Cases (4 Marks)

| Algorithm | Best | Average | Worst |
|---|---|---|---|
| Linear | First item, Θ(1) | Θ(n) | Last/absent, Θ(n) |
| Binary | Middle item, Θ(1) | Θ(log n) | Θ(log n) |
| Hash | Expected Θ(1) | Expected Θ(1) | Θ(n) collision case |

Linear search depends on target position. Binary search repeatedly halves the interval. Hash performance depends on hash distribution and collision handling.

## Task 5 — Asymptotic Analysis (3 Marks)

- Linear: worst-case O(n), best-case Ω(1), average and worst growth Θ(n).
- Binary: Θ(log n) search on sorted input; sorting preprocessing Θ(n log n).
- Hash: expected Θ(1) lookup and expected Θ(n) index construction; worst-case lookup O(n).

When n increases from 1,000 to 1,000,000, linear worst-case work increases by a factor of 1,000. Binary search grows from roughly 10 to roughly 20 halving levels. Expected hash lookup remains approximately constant, while construction and memory grow linearly.

## Task 6 — Recurrence Relation (3 Marks)

For recursive binary search, one subproblem of at most n/2 elements remains after a constant amount of work:

[
T(n)=T(lfloor n/2floor)+c,quad n>1
]

The base case is an empty interval or a single element, which takes constant time. There is only one recursive call at each level.

## Task 7 — Solve the Recurrence (4 Marks)

Using iteration and ignoring floor effects for asymptotic analysis:

[
T(n)=T(n/2)+c
]
[
=c+T(n/2)=2c+T(n/4)=3c+T(n/8)
]

After k expansions:

[
T(n)=kc+T(n/2^k)
]

Stop when n/2^k ≤ 1, so k = ceil(log₂n). Therefore:

[
T(n)=clceillog_2nceil+O(1)=Theta(log n)
]

The result shows that doubling the sorted collection adds only about one comparison level.

## Task 8 — Implementation and Testing (4 Marks)

The Python implementations are in `src/search_algorithms.py`. The benchmark creates deterministic synthetic records for 1,000, 10,000, 100,000 and 1,000,000 records. It tests successful and unsuccessful lookups and checks that all three algorithms return the expected answer.

Run in PowerShell:

```powershell
py -m pip install -r requirements.txt
py benchmark.py
```

Linear search uses shuffled input. Binary search sorts the records and measures sorting separately. Hash search builds a dictionary and measures construction separately. Each algorithm receives the same 100-query batch per dataset size.

## Task 9 — Experimental Performance (3 Marks)

After running the program, use `results/benchmark_results.csv` for the values and `results/search_performance.png` for the graph.

| Records | Linear query time | Binary sort time | Binary query time | Hash build time | Hash query time |
|---:|---:|---:|---:|---:|---:|
| 1,000 | Fill from CSV | Fill from CSV | Fill from CSV | Fill from CSV | Fill from CSV |
| 10,000 | Fill from CSV | Fill from CSV | Fill from CSV | Fill from CSV | Fill from CSV |
| 100,000 | Fill from CSV | Fill from CSV | Fill from CSV | Fill from CSV | Fill from CSV |
| 1,000,000 | Fill from CSV | Fill from CSV | Fill from CSV | Fill from CSV | Fill from CSV |

Record the processor, RAM, operating system and Python version. Timings vary by computer; do not present guessed or copied timings as your experiment.

## Task 10 — Compare Theory and Experiment (4 Marks)

Expected trend: linear query time grows approximately with n; binary lookup grows with log₂n after sorting; hash lookup is approximately constant on average after index construction. Explain the actual graph using the CSV.

Complete after execution:
- Fastest measured lookup: [insert measured result].
- Preprocessing impact: [compare sort/index build time with lookup time].
- Scaling trend: [describe your graph].
- Theory versus experiment: [explain whether measured growth follows expected complexity].

Differences may result from CPU cache, interpreter overhead, memory allocation, hash collisions, sorting implementation and operating-system scheduling. Compare preprocessing separately from repeated lookup.

## Task 11 — Final Recommendation (4 Marks)

For repeated lookups, a hash-table index is the recommended primary structure because expected lookup is Θ(1), with expected Θ(n) one-time construction. It needs Θ(n) extra memory and worst-case lookup can degrade to Θ(n), so the index must be maintained correctly and memory availability considered.

Binary search is a useful alternative when ordered traversal or range queries are required. Linear search remains useful as a simple baseline or for very small collections. Support the recommendation with the measurements from Task 9.

## Task 12 — Day-4 Design Challenge (8 Marks)

### A. Impact analysis
The updated requirement is 50,000 searches per hour over 1,000,000 records, with additions only once per day. Search volume is high compared with update frequency. Repeating a full scan for every request wastes work; a reusable index is appropriate.

### B. Evaluate original design
Linear search can inspect up to one million records per request. Binary search requires about log₂(1,000,000), or approximately 20, comparison levels after sorting. Hash lookup is expected constant time after the index is built.

### C. Adapt/redesign
Use a persistent hash index keyed by unique registration number:
1. Load the daily student-record snapshot.
2. Build the index once.
3. Route incoming searches through the index.
4. Apply daily additions to the index or rebuild it from the refreshed data.
5. Maintain a sorted copy if ordered reports or range queries are also needed.

Expected build work is Θ(n), expected lookup is Θ(1), and index storage is Θ(n). Across 50,000 hourly requests, expected lookup work is Θ(50,000), excluding the one-time build. A linear worst-case workload can reach Θ(50,000 × 1,000,000) comparisons.

### D. Evidence-based defence
The workload is read-heavy: many searches occur between daily updates. Therefore, the one-time Θ(n) build is amortized over many queries. Expected Θ(1) hash lookup is a strong fit, with extra memory and index synchronization as explicit trade-offs. Cite actual Task 9 timings when defending the final choice.

## Conclusion

Linear search is simple but scales poorly. Recursive binary search provides Θ(log n) lookup after sorting and demonstrates divide-and-conquer recurrence analysis. Hash-table search uses expected Θ(n) construction and Θ(n) additional memory to provide expected Θ(1) lookup. For the read-heavy university workload, a daily refreshed hash index is the strongest primary design, subject to measured performance and memory constraints.

## References

1. T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein, *Introduction to Algorithms*, 4th ed., MIT Press, 2022.
2. J. Kleinberg and É. Tardos, *Algorithm Design*, Pearson, 2005.
3. Python Software Foundation, “Built-in Types — Mapping Types: dict,” https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
4. Python Software Foundation, “time — Time access and conversions,” https://docs.python.org/3/library/time.html
