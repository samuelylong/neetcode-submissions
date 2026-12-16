class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for s in strs:

            letters = "".join(sorted(s))
            if letters in anagrams:
                anagrams[letters].append(s)
            else:
                anagrams[letters] = [s]
        final = []
        for value in anagrams.values():
            final.append(value)

        return final