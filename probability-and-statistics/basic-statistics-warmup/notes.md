# Learning Notes – Basic Statistics Warmup

## 1. What I Understood

- **Mean:** Average of all values, calculated using `sum(X) / N`.
- **Median:** Requires sorting the dataset before finding the middle value.
- **Mode:** The most frequently occurring element in a dataset.
- For even-sized datasets, median is the average of the two middle elements.
- If multiple elements have the same maximum frequency, the smallest element is selected.

## 2. Python Concepts Learned

### Reading Input

```python
N = int(input())
X = list(map(int, input().split()))
```

Understanding the expression:

- `input()` reads a line as a string.
- `split()` separates the string using whitespace.
- `map(int, ...)` converts each string into an integer.
- `list()` converts the resulting iterator into a list.

### Sorting

```python
X.sort()
```

Sorts the original list in ascending order.

Alternative:

```python
sorted_X = sorted(X)
```

Returns a new sorted list without modifying the original.

### Frequency Counting

```python
import collections

freq = collections.Counter(X)
```

Creates a frequency dictionary containing each element and its occurrence count.

### Finding the Mode

```python
max_freq = max(freq.values())
mode = min(k for k, v in freq.items() if v == max_freq)
```

- `max(freq.values())` finds the highest frequency.
- The generator expression selects values having that frequency.
- `min()` selects the smallest among them.

## 3. Mistakes and Corrections

### Mistake 1: Incorrect Median Calculation

Initially wrote:

```python
median = X[N//2 - 1] + X[N//2]/2
```

**Problem:** Division happens before addition due to operator precedence.

**Correction:**

```python
median = (X[N//2 - 1] + X[N//2]) / 2
```

Both middle elements must be added before dividing by 2.

### Mistake 2: Mode Tie-Breaking

Initially returned all elements with maximum frequency.

**Problem:** The challenge requires the smallest value when multiple elements have the same maximum frequency.

**Correction:** Used `min()` to select the smallest qualifying value.

### Mistake 3: Python Version Compatibility

Initially encountered an input error because the HackerRank environment was using Python 2.

**Correction:** Changed the submission language to Python 3.

Python 3's `input()` reads the input as a string, which works with `split()` and `map(int, ...)`.

## 4. Important Things to Revise

- [ ] Mean, median and mode definitions.
- [ ] Median calculation for odd and even dataset sizes.
- [ ] Python list sorting.
- [ ] `map()`, `split()` and `list()`.
- [ ] `collections.Counter()`.
- [ ] Python operator precedence.
- [ ] Generator expressions and `min()`.

## 5. Questions to Revisit

1. Why must we sort the dataset before calculating the median?
2. Why do we use `N // 2` for the middle index?
3. What happens when multiple elements have the same maximum frequency?
4. What is the difference between `sort()` and `sorted()`?
5. What is the time complexity of sorting a list?

## 6. Personal Reflection

This problem helped me understand how basic statistical concepts can be implemented using Python.

I also learned useful Python operations for handling input, sorting lists and counting frequencies.

**Revision schedule:** Revisit after 1, 3, 7 and 14 days.
