from typing import List, Dict
from dataclasses import dataclass


def find_min_max(arr):
    """
    Finds the minimum and maximum elements in an array using the "divide and conquer" method.
    """
    if not arr:
        return None, None

    return _find_min_max_recursive(arr, 0, len(arr) - 1)


def _find_min_max_recursive(arr, low, high):
    # If there is only one element
    if low == high:
        return arr[low], arr[low]

    # If there are two elements
    if high == low + 1:
        if arr[low] > arr[high]:
            return arr[high], arr[low]
        return arr[low], arr[high]

    mid = (low + high) // 2
    min1, max1 = _find_min_max_recursive(arr, low, mid)
    min2, max2 = _find_min_max_recursive(arr, mid + 1, high)

    return min(min1, min2), max(max1, max2)


@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    """
    Optimizes the 3D printing queue according to priorities and printer constraints.
    """
    jobs = sorted([PrintJob(**job) for job in print_jobs], key=lambda x: x.priority)

    printer_constraints = PrinterConstraints(**constraints)

    batches = []

    while jobs:
        batch = []
        current_volume = 0

        remaining_jobs = []

        for job in jobs:
            if (
                len(batch) < printer_constraints.max_items
                and current_volume + job.volume <= printer_constraints.max_volume
            ):

                batch.append(job)
                current_volume += job.volume
            else:
                remaining_jobs.append(job)

        if batch:
            batches.append(batch)

        jobs = remaining_jobs

    print_order = [job.id for batch in batches for job in batch]
    total_time = sum(max(job.print_time for job in batch) for batch in batches if batch)

    return {"print_order": print_order, "total_time": total_time}


# ============= Testing
def test_find_min_max():
    print("Testing find_min_max function...")
    test_cases = [
        ([3, 5, 1, 9, 2, 8], (1, 9)),
        ([10, 2, 7, 5, 1, 12], (1, 12)),
        ([5], (5, 5)),
        ([-1, -5, -3], (-5, -1)),
        ([], (None, None)),
    ]
    for i, (arr, expected) in enumerate(test_cases):
        result = find_min_max(arr)
        print(f"Test case {i+1}: {'Passed' if result == expected else 'Failed'}")
        print(f"  Input: {arr}")
        print(f"  Expected: {expected}, Got: {result}")


def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150},
    ]

    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150},
    ]

    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120},
    ]

    constraints = {"max_volume": 300, "max_items": 2}

    print("Test 1 (same priority):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Print order: {result1['print_order']}")
    print(f"Total time: {result1['total_time']} minutes")

    print("\nTest 2 (different priorities):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Print order: {result2['print_order']}")
    print(f"Total time: {result2['total_time']} minutes")

    print("\nTest 3 (exceeding constraints):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Print order: {result3['print_order']}")
    print(f"Total time: {result3['total_time']} minutes")


if __name__ == "__main__":
    test_find_min_max()
    print("\n" + "=" * 20 + "\n")
    test_printing_optimization()
