class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        s2=""
        for string in words:
            s2+=string
            if s2==s:
                return True
        return False               


        