class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        key = {}
        for index, value in enumerate(nums):
            complement = target - value
            if complement in key:
                return [key[complement], index]
            key[value] = index
            