class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]
        
        hash = {}
        result = []

        for num in nums:
            hash[num] = hash.get(num, 0) + 1
        
        for num, count in hash.items():
            buckets[count].append(num)

        for i in range(len(buckets) - 1, 0, -1):
            for numbers in buckets[i]:
                result.append(numbers)
                if len(result) == k:
                    return result

        return
            
