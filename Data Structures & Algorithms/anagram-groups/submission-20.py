class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
       

        dict_anagrams = defaultdict(list)

        for strings in strs:
            count = [0] * 26

            for char in strings:
                count[ord(char) - ord("a")] += 1
            
           

            dict_anagrams[tuple(count)].append(strings)
        
        return list(dict_anagrams.values())