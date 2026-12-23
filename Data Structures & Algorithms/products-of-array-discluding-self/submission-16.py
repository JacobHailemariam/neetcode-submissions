class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        result = [1] * len(nums)
        for i in range(len(nums) - 1 ):
            result[i + 1] = result[i] * nums[i]

        postfix = 1
        for j in range(len(nums) -1 , -1, -1):
            result[j] *= postfix
            postfix *= nums[j]
        
       
        return result
        