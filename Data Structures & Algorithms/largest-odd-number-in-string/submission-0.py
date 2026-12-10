class Solution:
    def largestOddNumber(self, num: str) -> str:
        n = len(num)
        r = n - 1
        ans = ""
        while r >= 0:
            if int(num[r]) % 2 == 1:
                ans = num[0: r + 1]
                break
            r -= 1
        return ans