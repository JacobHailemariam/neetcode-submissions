class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        

        def area(l: int, r: int):
            return (r-l) * min(heights[l], heights[r])

        maximum = 0

        
        while l < r:
            current = area(l, r)
            width = r - l
            

            if current > maximum:
                maximum = current

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
            

        return maximum
            
            
                
            


