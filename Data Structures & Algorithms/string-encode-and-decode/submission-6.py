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

            num_chars = []
            while s[i] != "#":
                num_chars.append(s[i])
                i += 1

            length = int("".join(num_chars))
            

            word = []
            counter = 0
            while counter != length:
                counter += 1
                word.append(s[i + counter])
            
            final.append("".join(word))

            i = i + counter + 1
            


        return final		

