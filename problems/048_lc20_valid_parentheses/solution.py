from typing import List, Optional, Dict, Set


class Solution:
    def isValid(self, s: str) -> bool:
        """Determine if input string of parentheses is valid."""
        # raise NotImplementedError("TODO: implement isValid")
        stack = []
        mapping = {")":"(","}":"{","]":"["}
        for char in s:
            if char in mapping:
                if stack and stack[-1]==mapping[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        return len(stack)==0
