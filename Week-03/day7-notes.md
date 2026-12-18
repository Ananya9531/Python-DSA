# Day 21 – Product of Array Except Self

## 1. Problem

Given an integer array `nums`, return an array where each element is the product of all elements in the original array except the element at the current index.

**Example:**

```python
nums = [2, 3, 4]
Output = [12, 8, 6]
```

## 2. Approach: Brute Force

- Create an empty result list called `answer`.
- Use an outer loop to select each element.
- Initialize `mul = 1` for every outer loop iteration.
- Use an inner loop to traverse the entire array.
- Skip the current element using `if i != j`.
- Multiply all remaining elements.
- Append the product to the answer list.

## 3. Code

```python
nums = [2, 3, 4]
answer = []

for i in range(len(nums)):
    current = nums[i]
    mul = 1

    for j in range(len(nums)):
        if i != j:
            mul = mul * nums[j]

    answer.append(mul)

print(answer)
```

## 4. Output

```python
[12, 8, 6]
```

## 5. Dry Run

| Current index | Skipped element | Product |
|---|---|---|
| 0 | 2 | 3 × 4 = 12 |
| 1 | 3 | 2 × 4 = 8 |
| 2 | 4 | 2 × 3 = 6 |

## 6. Time and Space Complexity

- **Time Complexity:** O(n²) – Two nested loops traverse the array.
- **Space Complexity:** O(n) – The answer list stores n results.

## 7. What I Learned

1. How to use nested loops to solve array problems.
2. How to skip an element using index comparison (`i != j`).
3. Why the multiplication variable must be reset to 1 for every iteration.
4. How to build a new result array using `append()`.

## 8. Revision Point

This is the brute-force approach. An optimized O(n) solution can be achieved using prefix and suffix products.

**Day 21 Status: Completed**
