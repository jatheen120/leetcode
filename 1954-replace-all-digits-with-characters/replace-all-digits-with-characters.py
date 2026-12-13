class Solution:
    def replaceDigits(self, s: str) -> str:
        s=list(s)
        for i in range(0,len(s)-1,2):
            n=ord(s[i])
            n=n+int(s[i+1])
            ch=chr(n)
            s[i+1]=ch
        return ''.join(s)
