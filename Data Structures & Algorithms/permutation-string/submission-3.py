class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        hashs1 = {}
        hash_main = {}


        for char in s1:
            hashs1[char] = hashs1.get(char, 0) + 1
        
        for r in range(len(s2)):
            hash_main[s2[r]] = hash_main.get(s2[r], 0) + 1

            

            while  hash_main[s2[r]] > hashs1.get(s2[r], 0):
                hash_main[s2[l]] = hash_main.get(s2[l], 0) - 1
                l += 1
            
            if r - l + 1 == len(s1):
                return True
        return False
            
                
             