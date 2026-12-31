def valid_ch(ch):
        
        return ord("A") <= ord(ch) <= ord("Z") or ord("a") <= ord(ch) <= ord("z") or ord("0") <= ord(ch) <= ord("9")
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()

        i = 0
        j = len(s)-1
        
        while i < j:

            while i < j and not valid_ch(s[i]):
                 i += 1
            
            while i < j and not valid_ch(s[j]):
                j -= 1

            if s[i] != s[j]:
                    return False
            i += 1
            j -= 1
        
        return True