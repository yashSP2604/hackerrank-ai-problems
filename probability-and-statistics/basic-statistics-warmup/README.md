# Basic Statistics Warmup

**Platform:** HackerRank  
**Domain:** Artificial Intelligence → Probability and Statistics  
**Language:** Python 3  
**Status:** Solved

## Problem Description

Given a dataset containing `N` integers, calculate the following statistical measures:

1. **Mean:** The arithmetic average of all observations.
2. **Median:** The middle value of the sorted dataset.
3. **Mode:** The value that occurs most frequently. If multiple values have the highest frequency, return the smallest value.

## Concepts Used

### 1. Mean

The mean is calculated by dividing the sum of all observations by the total number of observations.

\[
Mean = \frac{\sum_{i=1}^{N}X_i}{N}
\]

Python implementation:

```python
mean = sum(X) / N
```

### 2. Median

The median is the middle value after sorting the dataset.

- Odd number of observations: Select the middle element.
- Even number of observations: Calculate the average of the two middle elements.

Python implementation:

```python
X.sort()

if N % 2 == 1:
    median = X[N // 2]
else:
    median = (X[N // 2 - 1] + X[N // 2]) / 2
```

### 3. Mode

The mode is the most frequently occurring value in a dataset.

Python's `collections.Counter()` is used to calculate the frequency of each element.

If multiple values have the same maximum frequency, the smallest value is selected.

Python implementation:

```python
import collections

freq = collections.Counter(X)
max_freq = max(freq.values())

mode = min(k for k, v in freq.items() if v == max_freq)
```

## Approach

1. Read the number of observations `N`.
2. Read the dataset into a list of integers.
3. Calculate the mean using the sum of all elements divided by `N`.
4. Sort the dataset to calculate the median.
5. Use `collections.Counter()` to calculate element frequencies.
6. Find the maximum frequency and select the smallest element among the values having that frequency.
7. Print the mean, median and mode in the required order.

## Complexity Analysis

Let `N` represent the number of observations.

| Operation | Time Complexity |
|---|---|
| Mean calculation | O(N) |
| Sorting | O(N log N) |
| Median calculation | O(1) |
| Frequency counting | O(N) |
| Finding mode | O(N) |

**Overall Time Complexity:** O(N log N)

**Space Complexity:** O(N), including frequency storage and sorting-related auxiliary space.

## Key Takeaways

- Understand the difference between mean, median and mode.
- Sorting is necessary before calculating the median.
- `collections.Counter()` simplifies frequency counting.
- Always account for tie-breaking conditions when calculating the mode.
- Python 3 uses `input()` to read standard input as a string.

## References

- [HackerRank – Basic Statistics Warmup](https://www.hackerrank.com/challenges/s10-basic-statistics/problem)
- [Python Documentation – collections.Counter](https://docs.python.org/3/library/collections.html#collections.Counter)
