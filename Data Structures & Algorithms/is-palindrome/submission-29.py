class Solution:
    def isPalindrome(self, s: str) -> bool:
        

        s = s.strip()
        s = s.lower()
        alnum = ""
        for i in range(len(s)):
            if s[i].isalnum():
                alnum += s[i]

        #palindrome meaning "aba" or "tab a bat"
        
        l, r = 0, len(alnum) - 1
        while l < r:
            if alnum[l] != alnum[r]:
                return False
            l += 1
            r -= 1
        
        return True
            
            