import time
import random
import csv
from typing import List, Tuple, Dict


def mergeSort(arr: List[int]) -> Tuple[List[int], int, int]:
    if len(arr) <= 1:
        return arr, 0, 0

    mid = len(arr) // 2

    left_sorted, comps_left, moves_left = mergeSort(arr[:mid])
    right_sorted, comps_right, moves_right = mergeSort(arr[mid:])

    merged, comps_merge, moves_merge = merge(left_sorted, right_sorted)

    total_comps = comps_left + comps_right + comps_merge
    total_moves = moves_left + moves_right + moves_merge

    return merged, total_comps, total_moves

def merge(left: List[int], right: List[int]) -> Tuple[List[int], int, int]:
    """Merge two sorted lists and count comparisons and moves"""
    result: List[int] = []
    i = j = 0
    comparisons = 0
    moves = 0

    while i < len(left) and j < len(right):
        comparisons += 1
        if left[i] < right[j]:
            result.append(left[i])
            moves += 1
            i += 1
        else:
            result.append(right[j])
            moves += 1
            j += 1

    
    result.extend(left[i:])
    result.extend(right[j:])
    return result, comparisons, moves
def generate_table(n: int, disposition: str) -> List[int]:
    """
    disposition: 'A' = ascending, 'D' = descending, 'C' = random (aléatoire)
    """
    if disposition == 'A':
        return list(range(n))
    elif disposition == 'D':
        return list(range(n - 1, -1, -1))
    elif disposition == 'C':
        lst = list(range(n))
        random.shuffle(lst)
        return lst
    else:
        raise ValueError("disposition must be 'A', 'D' or 'C'")

def run_experiments(
    sizes: List[int],
    dispositions: List[str] = ['A', 'D', 'C'],
    tests_per_size_random: int = 30,
    output_csv: str = "TP02_sort_results.csv"
) -> None:
    """
    Exécute les tests et sauvegarde un CSV contenant les moyennes :
    columns: algorithm,n,disposition,avg_time_s,avg_comparisons,avg_moves_or_swaps,runs
    """
    algorithms = {
        'selection': mergeSort
       
    }

    results = []

    for n in sizes:
        for disp in dispositions:
            runs = tests_per_size_random if disp == 'C' else 3
            agg: Dict[str, Dict[str, float]] = {
                name: {'time_s': 0.0, 'comparisons': 0.0, 'moves_or_swaps': 0.0}
                for name in algorithms.keys()
            }

            for run in range(runs):
                base = generate_table(n, disp)

                if disp == 'C':
                    arr = generate_table(n, 'C')
                else:
                    arr = base[:] 

                for name, func in algorithms.items():
                    t0 = time.perf_counter_ns()
                    _, comps, moves = func(arr)
                    t1 = time.perf_counter_ns()
                    agg[name]['time_s'] += (t1 - t0) / 1e9
                    agg[name]['comparisons'] += comps
                    agg[name]['moves_or_swaps'] += moves

            # save averages
            for name in algorithms.keys():
                results.append({
                    'algorithm': name,
                    'n': n,
                    'disposition': disp,
                    'avg_time_s': agg[name]['time_s'] / runs,
                    'avg_comparisons': agg[name]['comparisons'] / runs,
                    'avg_moves_or_swaps': agg[name]['moves_or_swaps'] / runs,
                    'runs': runs
                })

    fieldnames = ['algorithm', 'n', 'disposition', 'avg_time_s', 'avg_comparisons', 'avg_moves_or_swaps', 'runs']
    with open(output_csv, mode='w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in results:
            writer.writerow(row)

    print(f"Results saved to: {output_csv}")

if __name__ == "__main__":
    sizes = [1000,5000,10000,50000] 
    dispositions = ['A', 'D', 'C']
    tests_per_size_random = 5
    output_csv = "TP02_sort_results.csv"

    run_experiments(sizes, dispositions, tests_per_size_random, output_csv)


