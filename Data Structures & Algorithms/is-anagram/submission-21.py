class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = [0] * 26

        if len(s) != len(t):
            return False

        for c in range(len(s)):
            count[ord(s[c]) - ord("a")] += 1
            count[ord(t[c]) - ord("a")] -= 1
        
        return count == [0] * 26