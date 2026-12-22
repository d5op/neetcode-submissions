class Solution:
    def isPalindrome(self, s: str) -> bool:
        r = ""
        for n in s:
            if n.isalnum() and n != " ":
                r += n.lower()
        
        return r[::] == r[::-1]