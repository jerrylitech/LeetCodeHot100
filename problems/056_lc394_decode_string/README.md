# 394. Decode String

- **LeetCode:** [394. Decode String](https://leetcode.com/problems/decode-string/)
- **YouTube:** [Decode String - LeetCode 394 - Python - Visually Explained](https://www.youtube.com/watch?v=8TUUX3xswf4&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=56)
- **Difficulty:** Medium

## Problem Description

Given an encoded string, return its decoded string.

The encoding rule is: `k[encoded_string]`, where the `encoded_string` inside the square brackets is being repeated exactly `k` times. Note that `k` is guaranteed to be a positive integer.

## Examples

### Example 1
```text
Input:  s = "3[a]2[bc]"
Output: "aaabcbc"
```

### Example 2
```text
Input:  s = "3[a2[c]]"
Output: "accaccacc"
```

### Example 3
```text
Input:  s = "2[abc]3[cd]ef"
Output: "abcabccdcdcdef"
```

## Constraints

- `1 <= s.length <= 30`
- `s` consists of lowercase English letters, digits, and square brackets `'[]'`.
- `1 <= k <= 300`

## Notes & Approach

> Fill this in after watching the video!

- **Approach:** Symbol Stack
- **Time Complexity:** $O(OutputLen)$
- **Space Complexity:** $O(OutputLen)$
- **Key Takeaways:** 
