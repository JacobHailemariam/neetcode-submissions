class Solution:

    def encode(self, strs: List[str]) -> str:

        result = []
        for strings in strs:
            result.append(str(len(strings)))
            result.append("#")
            result.append(strings)
        return "".join(result)
        
	
    




    def decode(self, s: str) -> List[str]:
        final = []
        
        i = 0

        while i < len(s):

           
            j = i
            while s[j] != "#":
                j += 1
            

            length = int(s[i:j])
            
        
            
            final.append(s[j + 1 : j + 1 + length])

            i = j + 1 + length
            


        return final		

