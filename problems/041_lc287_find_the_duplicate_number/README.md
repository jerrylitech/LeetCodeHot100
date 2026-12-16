# 287. Find the Duplicate Number

- **LeetCode:** [287. Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/)
- **YouTube:** [Find the Duplicate Number - LeetCode 287 - Python - Visually Explained](https://www.youtube.com/watch?v=THalFVJ_3Io&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=41)
- **Difficulty:** Medium

## Problem Description

Given an array of integers `nums` containing `n + 1` integers where each integer is in the range `[1, n]` inclusive.

There is only **one repeated number** in `nums`, return *this repeated number*.

You must solve the problem **without** modifying the array `nums` and uses only constant extra space.

## Examples

### Example 1
```text
Input:  nums = [1, 3, 4, 2, 2]
Output: 2
```

### Example 2
```text
Input:  nums = [3, 1, 3, 4, 2]
Output: 3
```

### Example 3
```text
Input:  nums = [3, 3, 3, 3, 3]
Output: 3
```

## Constraints

- `1 <= n <= 10^5`
- `nums.length == n + 1`
- `1 <= nums[i] <= n`
- All integers in `nums` appear only once except for precisely one integer which appears two or more times.

## Notes & Approach

- **Approach:** Floyd's Tortoise and Hare (Cycle Detection).
  - Treat the array as a linked list where `index -> nums[index]`.
  - Since values are in range `[1, n]` and length is `n + 1`, a cycle must exist and index 0 cannot be part of the cycle (no value points to 0).
  - **Phase 1:** Find intersection using fast & slow pointers (`slow = nums[slow]`, `fast = nums[nums[fast]]`).
  - **Phase 2:** Reset `slow = 0`, keep `fast` at intersection, and advance both 1 step at a time until they meet at the cycle entrance (the duplicate value).
- **Time Complexity:** $O(n)$
- **Space Complexity:** $O(1)$
- **Key Takeaways:** 
  - Using `while True` with `break` avoids the edge case where `slow == fast == 0` at the very start.
  - No modification to the input array required. 
