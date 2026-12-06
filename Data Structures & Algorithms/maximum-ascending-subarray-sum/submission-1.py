class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        res = nums[0]

        n = len(nums)
        for i in range(n - 1):
            s = nums[i]
            j = i + 1
            while j < n and nums[j] > nums[j - 1]:
                s += nums[j]
                j += 1
            res = max(res, s)         
        return res