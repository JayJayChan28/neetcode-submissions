from functools import cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        ROW, COL = 0, 0
        directions = [[0, 1], [1, 0]]
        total = 0
        @cache
        def dfs(r, c):
            #if we get to the path
            if r >= m or r < 0 or c >= n or c < 0:
                return 0
            elif r == m - 1 and c == n - 1:
                return 1
            total = 0
            for nr, nc in directions:
                total += dfs(r + nr, c + nc)
            return total
        
        return dfs(ROW, COL)



