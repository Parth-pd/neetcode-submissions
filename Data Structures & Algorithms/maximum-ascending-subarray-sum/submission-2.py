class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        res = nums[0]

        n = len(nums)
        i = 0
        while i < n - 1:
            s = nums[i]
            j = i + 1
            while j < n and nums[j] > nums[j - 1]:
                s += nums[j]
                j += 1
            i = j
            res = max(res, s)         
        return res