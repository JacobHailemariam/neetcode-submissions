class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]
        
        hash = {}
        result = []

        for num in nums:
            hash[num] = hash.get(num, 0) + 1
        
        for num, count in hash.items():
            buckets[count].append(num)
        
        z = 0
        for i in range(len(buckets) - 1, 0, -1):
            for numbers in buckets[i]:
                result.append(numbers)
                z+=1
                if(z == k): break
            if z == k: break
        return result
            
