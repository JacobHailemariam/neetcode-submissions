class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []

        dict_anagrams = {}
        #key = [0] * 26, value = List[str]
        

        for c in strs:
            count = [0] * 26

            for chars in c:
                count[ord(chars) - ord("a")] += 1

            count = tuple(count)

            dict_anagrams[count] = dict_anagrams.get(count, [])
            dict_anagrams[count].append(c)


        for lists in dict_anagrams.values():
            result.append(lists)
        return result
