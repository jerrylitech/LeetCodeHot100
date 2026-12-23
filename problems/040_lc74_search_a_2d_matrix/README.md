# 74. Search a 2D Matrix

- **LeetCode:** [74. Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/)
- **YouTube:** [Search a 2D Matrix - LeetCode 74 - Python - Visually Explained](https://www.youtube.com/watch?v=Gw83rXNEgio&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=40)
- **Difficulty:** Medium

## Problem Description

You are given an `m x n` integer matrix `matrix` with the following two properties:
- Each row is sorted in non-decreasing order.
- The first integer of each row is greater than the last integer of the previous row.

Given an integer `target`, return `true` *if `target` is in `matrix` or `false` otherwise* in $O(\log(m \cdot n))$ time.

## Examples

### Example 1
```text
Input:  matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], target = 3
Output: true
```

### Example 2
```text
Input:  matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], target = 13
Output: false
```

## Constraints

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 100`
- `-10^4 <= matrix[i][j], target <= 10^4`

## Notes & Approach

> Fill this in after watching the video!

- **Approach:** Trabslate it into 1D array
- **Time Complexity:** $O(log(m*n))$
- **Space Complexity:** $O(\dots)$
- **Key Takeaways:** 
