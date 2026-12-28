class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l = 0
        count = 0

        while l < len(nums):
            if nums[l] == 0:
                count += 1
            else:
                nums[l-count] = nums[l]
                if count > 0:
                    nums[l] = 0 
            l += 1

        