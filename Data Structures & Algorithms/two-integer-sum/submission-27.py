class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        counter = {}

        for index, value in enumerate(nums):
            complement = target - value
            if complement in counter:
                return [counter[complement], index]
            counter[value] = index
            