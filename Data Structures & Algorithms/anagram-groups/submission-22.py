class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        result = defaultdict(list)

        for strings in strs:
            count = [0] * 26

            for char in strings:
                count[ord(char) - ord("a")] += 1
            
            result[tuple(count)].append(strings)

        return list(result.values())
