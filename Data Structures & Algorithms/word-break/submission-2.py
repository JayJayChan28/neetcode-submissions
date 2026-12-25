class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [0] * (len(s) + 1)
        dp[len(s)] = True
        
        for i in range(len(s) - 1, -1, -1):
            for w in wordDict:
                if s[i: i + len(w)] == w and dp[i + len(w)]:
                    dp[i] = True
                    break
                else:
                    dp[i] = False
        return dp[0]

