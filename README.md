# Advanced Higher Computing Science Sorts

Python examples of bubble sort, insertion sort and selection sort. Open any of the three Python files in IDLE and select **Run Module** (F5), or run it from a terminal.

| File | Improvement | Best case | Worst case |
| --- | --- | --- | --- |
| `bubble_sort.py` | Shorten each pass to the last swap and stop when the list is sorted. | O(n) | O(n²) |
| `insertion_sort.py` | Skip items already in order and shift larger items to make space. | O(n) | O(n²) |
| `selection_sort.py` | Scan only the unsorted suffix and swap its minimum into place. | O(n²) | O(n²) |

Each function sorts its input list in ascending order and returns that same list. Each uses O(1) extra space.
