import time
from src.sorting import bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort

import random


def benchmark(sort_fn, data):
    start = time.perf_counter()
    sort_fn(data)
    return time.perf_counter() - start


def main():
    data = [64, 34, 25, 12, 22, 11, 90]
    print(f"original:       {data}")
    print(f"bubble sort:    {bubble_sort(data)}")
    print(f"selection sort: {selection_sort(data)}")
    print(f"insertion sort: {insertion_sort(data)}")
    print(f"merge sort:     {merge_sort(data)}")
    print(f"quick sort:     {quick_sort(data)}")

    print("\nbenchmark on 5000 random elements:")
    large = random.sample(range(10000), 5000)
    for name, fn in [
        ("bubble", bubble_sort),
        ("selection", selection_sort),
        ("insertion", insertion_sort),
        ("merge", merge_sort),
        ("quick", quick_sort),
    ]:
        t = benchmark(fn, large)
        print(f"  {name:12}: {t:.4f}s")


if __name__ == "__main__":
    main()
