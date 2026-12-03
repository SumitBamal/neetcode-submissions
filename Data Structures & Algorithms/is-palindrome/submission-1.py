class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        t=''
        for k in s:
            if (ord(k) in range(ord('a'),ord('z')+1)) or (ord(k) in  range(ord('0'),ord('9')+1)):
                t+=k

        return t==t[::-1]
            
        