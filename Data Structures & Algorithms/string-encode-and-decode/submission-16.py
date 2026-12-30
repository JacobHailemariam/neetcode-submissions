class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for strings in strs:
            result += str(len(strings))
            result += "#"
            result += strings
        return result


    def decode(self, s: str) -> List[str]:

        if len(s) == 1:
            return [s]


        res = []
        i = 0
        while i < len(s):
            j = ""
            while s[i] != "#":
                j += s[i]
                i += 1
            
            j = int(j)
        
            res.append(s[i + 1: i + j + 1])
            i = i + j + 1
        return res
