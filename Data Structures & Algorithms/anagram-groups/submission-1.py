class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}
        for index, string in enumerate(strs):
            sorted_string = "".join(sorted(string))
            if sorted_string in hashmap:
                hashmap[sorted_string].append(string)
            else:
                hashmap[sorted_string]=[string]
        final = []
        for group in hashmap.values():
            final.append(group)
        return final
        