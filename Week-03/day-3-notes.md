
# Day 17 - Two Sum

## Problem
Find the indices of two numbers whose sum equals the target.

## Approach 1: Brute Force
- Used nested loops.
- Checked every possible pair.
- Time Complexity: O(n²)
- Space Complexity: O(1)

## Approach 2: Optimized Dictionary
- Used a dictionary to store numbers and their indices.
- Calculated needed = target - current.
- Checked whether needed existed in the dictionary.
- If found, returned the stored index and current index.

Dictionary structure:
{number: index}

- Time Complexity: O(n) average
- Space Complexity: O(n)

## What I learned
1. Difference between index and value.
2. Dictionary key-value pairs.
3. Brute force vs optimized approach.
4. How hash maps reduce lookup time.
