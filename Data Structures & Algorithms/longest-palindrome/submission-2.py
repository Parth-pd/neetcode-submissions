class Solution:
    def longestPalindrome(self, s: str) -> int:
        d = Counter(s)
        odd = 0
        ans = 0
        for ch in d:
            if d[ch] % 2 == 0:
                ans += d[ch]
            else:
                ans += d[ch] - 1
                odd += 1
        return ans + (1 if odd else 0)