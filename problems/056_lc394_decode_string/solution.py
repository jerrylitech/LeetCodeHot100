from typing import List, Optional, Dict, Set


class Solution:
    def decodeString(self, s: str) -> str:
        """Return decoded string."""
        # raise NotImplementedError("TODO: implement decodeString")
        # iter
        '''
        stack = []
        cur_num=0
        cur_str=""
        for c in s:
            if c.isdigit():
                cur_num=cur_num*10+int(c)
            elif c=='[':
                stack.append((cur_str,cur_num)) # register the prev str & num
                # reset cur_str & cur_num
                cur_str=""
                cur_num=0
            elif c=="]":
                prev_str, num=stack.pop() # recall the prev str & num
                cur_str=prev_str+cur_str*num # reconstruct cur_str
            else:
                cur_str+=c
        return cur_str
        '''
        # recur
        i = 0
        n = len(s)
        def dfs() -> str:
            nonlocal i # global i
            cur_sum = 0
            cur_str = ""
            while i < n:
                if s[i].isdigit():
                    cur_sum = cur_sum * 10 + int(s[i])
                    i+=1
                elif s[i]=='[':
                    i+=1
                    cur_str += dfs()*cur_sum
                    cur_sum=0 # reset cur_sum
                elif s[i]==']':
                    i+=1
                    return cur_str
                else:
                    cur_str+=s[i]
                    i+=1
            return cur_str
        return dfs()