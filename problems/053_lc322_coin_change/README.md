# 322. Coin Change

- **LeetCode:** [322. Coin Change](https://leetcode.com/problems/coin-change/)
- **YouTube:** [Coin Change - LeetCode 322 - Python - Visually Explained](https://www.youtube.com/watch?v=Z6fauIHQiUk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=53)
- **Difficulty:** Medium

## Problem Description

You are given an integer array `coins` representing coins of different denominations and an integer `amount` representing a total amount of money.

Return *the fewest number of coins that you need to make up that amount*. If that amount of money cannot be made up by any combination of the coins, return `-1`.

You may assume that you have an infinite number of each kind of coin.

## Examples

### Example 1
```text
Input:  coins = [1, 2, 5], amount = 11
Output: 3  # (5 + 5 + 1)
```

### Example 2
```text
Input:  coins = [2], amount = 3
Output: -1
```

### Example 3
```text
Input:  coins = [1], amount = 0
Output: 0
```

## Constraints

- `1 <= coins.length <= 12`
- `1 <= coins[i] <= 2^31 - 1`
- `0 <= amount <= 10^4`

## Notes & Approach

> Fill this in after watching the video!

- **Approach:** DP
- **Time Complexity:** $O(amount*n)$
- **Space Complexity:** $O(amount)$
- **Key Takeaways:** 
