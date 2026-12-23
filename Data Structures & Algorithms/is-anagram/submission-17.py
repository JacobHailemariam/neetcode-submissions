class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_s = [0] * 26
        count_t = [0] * 26

        if len(s) != len(t):
            return False


        for c in range(len(s)):
            count_s[ord(s[c]) - ord("a")] += 1
        for z in range(len(t)):
            count_t[ord(t[z]) - ord("a")] += 1

        if count_s != count_t:
            return False

        return True
