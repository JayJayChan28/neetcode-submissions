from functools import cache
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #cache will make an array and store each path of all different denominations of coins
        @cache
        def dfs(remaining_amount):
            minimum = float("inf")
            #this is bad
            if remaining_amount < 0:
                #do this so that it will eval only paths with real numbers
                return float("infinity")
            #base case
            elif remaining_amount == 0:
                return 0
            for i in range(len(coins)):
                minimum = min(minimum, 1 + dfs(remaining_amount - coins[i]))
            return minimum
        dfs(amount)
        return dfs(amount) if dfs(amount) != float("inf") else -1