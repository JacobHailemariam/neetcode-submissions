class Solution:
    def isValid(self, s: str) -> bool:
        hash_map = {')':'(', '}':'{', ']':'['}

        stack = []

        for c in s:
            if c == "[" or c == "(" or c == "{":
                stack.append(c)
            else:
                if stack != []:
                    if (stack[-1] == hash_map.get(c,"")):
                        stack.pop()
                    else:
                        return False
                else:
                    return False
                
        if stack == []:
            return True
        else:
            return False
        