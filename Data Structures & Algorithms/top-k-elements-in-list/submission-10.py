class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if len(nums) == 1:
            return nums
        final = []
        counts = {}
            
        for x in nums:
            counts[x] = counts.get(x,0) + 1
            
        h = [(-value,key) for key,value in counts.items()]
        heapq.heapify(h)
            
        result = [heapq.heappop(h)[1] for i in range(k)]

        return result
        

        
 