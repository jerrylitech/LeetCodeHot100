from typing import List, Optional, Dict, Set


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        """Return minimum edit distance between word1 and word2."""
        # raise NotImplementedError("TODO: implement minDistance")
        # bottom-up
        '''
        m,n=len(word1),len(word2)
        dp=[[0]*(n+1) for _ in range(m+1)]
        for i in range(m+1):
            dp[i][0]=i
        for j in range(n+1):
            dp[0][j]=j
        for i in range(1,m+1):
            for j in range(1,n+1):
                if word1[i-1]==word2[j-1]:
                    dp[i][j]=dp[i-1][j-1]
                else:
                    dp[i][j]=min(dp[i-1][j],dp[i][j-1],dp[i-1][j-1])+1 # delete, insert, replace

        res=[]
        i,j=m,n
        while i>0 or j>0:
            if i>0 and j>0 and word1[i-1]==word2[j-1]:
                i-=1
                j-=1
            else:
                if i>0 and j>0 and dp[i][j]==dp[i-1][j-1]:
                    res.append(f"replace {word1[i-1]} with {word2[j-1]}")
                    i-=1
                    j-=1
                elif i>0 and dp[i][j]==dp[i-1][j]+1:
                    res.append("delete "+word1[i-1])
                    i-=1
                else:
                    res.append("insert "+word2[j-1])
                    j-=1
        res.reverse()
        print(res)
        return dp[m][n]
        '''
        # top-down
        m,n=len(word1),len(word2)
        memo={}
        def dfs(i,j):
            if (i,j) in memo:
                return memo[(i,j)]
            if i==0:
                return j
            if j==0:
                return i
            if word1[i-1]==word2[j-1]:
                memo[(i,j)]=dfs(i-1,j-1)
            else:
                memo[(i,j)]=min(dfs(i-1,j),dfs(i,j-1),dfs(i-1,j-1))+1
            return memo[(i,j)]
        return dfs(m,n)