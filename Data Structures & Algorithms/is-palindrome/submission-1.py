class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        st=0
        n=len(s)
        end=n-1
        while st<end:
            if not s[st].isalnum():
                st=st+1
            elif not s[end].isalnum():
                end=end-1
            else:
                if s[st]!=s[end]:
                    return False
                st= st+1
                end=end-1
        return True
