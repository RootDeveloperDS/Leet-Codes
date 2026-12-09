class Solution:
    def isPalindromic(self, s: str) -> bool:
        '''
        ans = ""
        for ch in s:
            ans = ans + format(ord(ch),'08b')

        def palindrome(s):
            l=0
            h=len(s)-1
            while l<h:
                if s[l]!=s[h]:
                    return False
                l+=1
                h-=1
            return True
        #print(ans)

        return palindrome(ans)
        '''

        #more optimised one.
        bits = "".join( format( ord(ch),"08b") for ch in s )
        return bits==bits[::-1]
