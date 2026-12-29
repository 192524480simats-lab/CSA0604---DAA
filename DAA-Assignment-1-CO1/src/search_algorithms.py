"""Three search strategies for student registration records."""
from typing import Dict, List, Optional, Sequence, Tuple

Record = Tuple[str, str]


def linear_search(records: Sequence[Record], target: str) -> Optional[Record]:
    """Iterative search; O(n) worst-case time and O(1) extra space."""
    for record in records:
        if record[0] == target:
            return record
    return None


def recursive_binary_search(
    sorted_records: Sequence[Record],
    target: str,
    low: int = 0,
    high: Optional[int] = None,
) -> Optional[Record]:
    """Recursive binary search; input must be sorted by registration number."""
    if high is None:
        high = len(sorted_records) - 1
    if low > high:
        return None
    middle = (low + high) // 2
    key = sorted_records[middle][0]
    if key == target:
        return sorted_records[middle]
    if target < key:
        return recursive_binary_search(sorted_records, target, low, middle - 1)
    return recursive_binary_search(sorted_records, target, middle + 1, high)


def build_hash_index(records: Sequence[Record]) -> Dict[str, Record]:
    """Build a registration-number-to-record dictionary; expected O(n)."""
    return {registration: record for registration, record in records}


def hash_search(index: Dict[str, Record], target: str) -> Optional[Record]:
    """Expected O(1) dictionary lookup; worst case can be O(n)."""
    return index.get(target)
