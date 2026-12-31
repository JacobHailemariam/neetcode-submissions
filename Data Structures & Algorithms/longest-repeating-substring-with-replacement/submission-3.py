class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        best = 0
        count = {}


        for r in range(len(s)):
            count[s[r]] = count.get(s[r], 0) + 1
            length = r - l + 1
            letters_To_Change = length - max(count.values())

            
            if letters_To_Change > k:
                count[s[l]] = count.get(s[l], 0) - 1
                l += 1
            else:
                best = max(best, length)

        return best
            
            


                


            

            






        
        
        

        

            
        

