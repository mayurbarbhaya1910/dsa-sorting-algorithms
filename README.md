# dsa-sorting-algorithms

Five sorting algorithms from scratch â€” with a benchmark so you can see where each fits.

## Algorithms

| Algorithm | Best | Average | Worst | Space |
|-----------|------|---------|-------|-------|
| Bubble | O(n) | O(nÂ²) | O(nÂ²) | O(1) |
| Selection | O(nÂ²) | O(nÂ²) | O(nÂ²) | O(1) |
| Insertion | O(n) | O(nÂ²) | O(nÂ²) | O(1) |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick | O(n log n) | O(n log n) | O(nÂ²) | O(log n) |

Insertion sort is best for nearly-sorted small arrays.
Merge sort is stable and predictable.
Quick sort is fastest in practice on random data.

## How to run

```bash
pytest tests/
```
