class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for value in strs:
            count = [0] * 26
            for character in value:
                count[ord(character) - ord ("a") ] += 1
            res[tuple(count)].append(value)
        return res.values()