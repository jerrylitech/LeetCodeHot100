from typing import List, Optional, Dict, Set


class Solution:
    def longestValidParentheses(self, s: str) -> int:
        # """Return length of longest valid parentheses substring."""
        # raise NotImplementedError("TODO: implement longestValidParentheses")
        stack=[-1] # add a SENTINEL value to handle edge cases where the str is starts with ')'
        max_len=0
        for i,c in enumerate(s):
            if c=='(':
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    max_len=max(max_len,i-stack[-1])
        return max_len
