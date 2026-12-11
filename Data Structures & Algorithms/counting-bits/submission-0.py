class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = [0] * (n + 1)
        ones = {0:0, 1:1, 2:1, 3:2, 4:1}
        for i in range(n + 1):
            curr = 0
            j = i
            while j > 0:
                if j % 2 == 1:
                    curr += 1
                j = j // 2
            ans[i] = curr
        return ans