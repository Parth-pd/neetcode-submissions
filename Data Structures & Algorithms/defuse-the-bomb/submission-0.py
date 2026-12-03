class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n = len(code)
        new = [0] * n
        if k > 0:
            for i in range(n):
                curr = 0
                for j in range(k):
                    curr += code[(j+i + 1) % n]
                new[i] = curr
        elif k < 0:
            for i in range(n):
                curr = 0
                nums = -1*k
                for j in range(nums):
                    curr += code[(i - j - 1) % n]
                new[i] = curr
        return new