class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1


        while l <= r:
            m = (l + r) // 2
            if nums[m] == target:
                return m
            
            # check at left part of the list
            if nums[m] > nums[r]:
                if target < nums[m] and target > nums[r]:
                    r = m - 1
                else:
                    l = m + 1
            else:
                if target > nums[r] or nums[m] > target:
                    r = m - 1
                else:
                    l = m + 1

        

        return -1