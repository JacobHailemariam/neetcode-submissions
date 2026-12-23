class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #default dict with intialized Lists as values or keys
        anagrams = defaultdict(list)

        for strings in strs:

            count = [0] * 26

            for c in strings:
                count[ord(c) - ord("a")] += 1
            
            
            anagrams[tuple(count)].append(strings)

        return list(anagrams.values())