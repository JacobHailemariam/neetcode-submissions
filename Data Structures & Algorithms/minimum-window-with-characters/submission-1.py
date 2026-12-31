class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0
        best = float("inf")
        t_hash = {}
        s_hash = {}

        for char in t:
            t_hash[char] = t_hash.get(char, 0) + 1
        
        have = 0
        saved = 0
        for r in range(len(s)):
            # your part goes here
            s_hash[s[r]] = s_hash.get(s[r],0) + 1

            if s[r] in t_hash and s_hash[s[r]] == t_hash[s[r]]:
                have += 1
            while have == len(t_hash):
                if (r - l + 1) < best:
                    best = r - l + 1
                    saved = (l, r)
                
                s_hash[s[l]] -= 1
                
                if s[l] in t_hash and s_hash[s[l]] < t_hash[s[l]]:
                    have -= 1
                l += 1
        if saved == 0:
            return ""
        return s[saved[0]: saved[1] + 1]



# Inside the loop, three things:

# Add s[r] to s_hash. If it's a letter of t and its count now equals what t needs, add 1 to have.
# while have == len(t_hash): save the window if it's the shortest so far, then remove s[l] from s_hash, subtract 1 from have if that letter dropped below what's needed, and l += 1.
# After the loop, return the saved window, or "" if none was saved.