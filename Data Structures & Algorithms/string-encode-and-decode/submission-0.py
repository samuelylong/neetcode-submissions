class Solution:

    def encode(self, strs: List[str]) -> str:
        big_word = ""
        for s in strs:
            big_word += str(len(s)) + "," + s

        return big_word


    def decode(self, s: str) -> List[str]:
        ans = []
        length_str = ""
        length_int = 0
        is_word = False
        word = ""
        for ch in s:
            if is_word == False:
                if ch != ",":
                    length_str += ch

                else:
                    length_int = int(length_str)
                    length_str = ""
                    
                    if length_int == 0:  # Handle empty string ""
                        ans.append("")
                    else:
                        is_word = True

            else:
                word += ch
                length_int -= 1

                if length_int == 0:
                    is_word = False
                    ans.append(word)
                    word = ""

        return ans
