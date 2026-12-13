class Solution:
    def replaceDigits(self, s: str) -> str:
        lst=list(s)
        for i in range(1,len(s)):
            if s[i].isdigit():
                shift=int(lst[i])
                lst[i]=chr(ord(lst[i-1])+shift)

        return "".join(lst)         
        