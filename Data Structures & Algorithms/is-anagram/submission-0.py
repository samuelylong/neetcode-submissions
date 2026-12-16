class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d = {}
        
        for ch in s:
            if ch in d:
                d[ch] += 1
            else:
                d[ch] = 0

        for ch in t:
            if d.get(ch) == None:
                return False
            else:
                if d[ch] > 0:
                    d[ch] -= 1
                else:
                    d.pop(ch)

        if len(d) == 0:
            return True

        return False