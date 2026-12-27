class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        seen = set(nums)
        
        count = 1
        maxy = 0
        for num in seen:

            if num - 1 not in seen:

                count = 1
                while num + 1 in seen:
                    count += 1
                    num = num + 1

            maxy = max(count, maxy)
        return maxy

