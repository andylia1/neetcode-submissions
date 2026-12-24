class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        res = nums[l]

        while l <= r:
            m = (l + r) // 2
            if nums[m] >= res:
                l = m + 1
            elif nums[m] < res:
                r = m - 1
                res = nums[m]
        return res