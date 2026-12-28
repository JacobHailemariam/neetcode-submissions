class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        
        consider = 0
        nums.sort()

        res = []
        
        while consider < len(nums):
            target = -nums[consider]

            if nums[consider] == nums[consider - 1] and consider > 0:
                consider += 1
                continue


            l, r = consider + 1, len(nums) - 1
            while l < r:

                complement = target - nums[l]

                solution = []
                if nums[r] == complement:
                    solution.append(nums[l])
                    solution.append(nums[r])
                    solution.append(nums[consider])
                    res.append(solution)
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

                elif nums[r] < complement:
                    l += 1
                else: 
                    r -= 1
                if r == consider or l == consider:
                    break
                
            consider += 1

        return res
            
