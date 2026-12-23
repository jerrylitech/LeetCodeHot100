# 155. Min Stack

- **LeetCode:** [155. Min Stack](https://leetcode.com/problems/min-stack/)
- **YouTube:** [Min Stack - LeetCode 155 - Python - Visually Explained](https://www.youtube.com/watch?v=6Q0JCbUtJZk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=49)
- **Difficulty:** Medium

## Problem Description

Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.

Implement the `MinStack` class:
- `MinStack()` initializes the stack object.
- `void push(int val)` pushes the element `val` onto the stack.
- `void pop()` removes the element on the top of the stack.
- `int top()` gets the top element of the stack.
- `int getMin()` retrieves the minimum element in the stack.

You must implement a solution with $O(1)$ time complexity for each function.

## Examples

### Example 1
```text
Input:  ["MinStack","push","push","push","getMin","pop","top","getMin"]
[[],[-2],[0],[-3],[],[],[],[]]
Output: [null,null,null,null,-3,null,0,-2]
```

## Constraints

- `-2^31 <= val <= 2^31 - 1`
- Methods `pop`, `top` and `getMin` operations will always be called on **non-empty** stacks.
- At most `3 * 10^4` calls will be made to `push`, `pop`, `top`, and `getMin`.

## Notes & Approach

> Fill this in after watching the video!

- **Approach:** auxiliary synchronized stack
- **Time Complexity:** $O(1)$
- **Space Complexity:** $O(n)$
- **Key Takeaways:** 
