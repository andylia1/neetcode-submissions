class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2

            if nums[m] == target:
                return m
            
            #left
            if nums[m] > nums[r]:
                # When to move right pointer:
                if target > nums[r] and target < nums[m]:
                    r = m - 1
                # target > nums[m] or target < nums[l]
                else:
                    l = m + 1
            #right
            else:
                #when to move rigt pointer
                if target < nums[m] or target > nums[r]:
                    r = m - 1
                # target > nums[m] and target < nums[l]
                else:
                    l = m + 1

        return -1