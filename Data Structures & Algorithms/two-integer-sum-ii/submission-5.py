class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        num_dict = {}

        for index, value in enumerate(numbers):
            complement = target - value

            if complement in num_dict:
                return [num_dict[complement] + 1, index + 1]

            num_dict[value] = index
        
