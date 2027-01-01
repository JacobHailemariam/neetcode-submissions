class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hash_table = {}

        l = 0
        best = 0

        for r in range(len(s)):
            hash_table[s[r]] = hash_table.get(s[r], 0) + 1
            
            while (r-l+1) - max(hash_table.values()) > k:
                hash_table[s[l]] = hash_table.get(s[l], 0) - 1
                l += 1
        
            best = max(best,r-l+1 )
        return best

