class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        postfix = [1] * len(nums)

        for i in range(len(nums) - 1 ):
            prefix[i + 1] = prefix[i] * nums[i]

        for j in range(len(nums) -1 , 0, -1):
            postfix[j-1] = postfix[j] * nums[j]
        
        result = []
        for z in range(len(nums)):
            result.append(prefix[z] * postfix[z])
        return result
        