class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[0] = True

        for i in range(1, len(s) + 1):
            for word in wordDict:
                left = i - len(word)
                if left >= 0 and dp[left] and s[left:i] == word:
                    dp[i] = True
                    break
        
        return dp[-1]