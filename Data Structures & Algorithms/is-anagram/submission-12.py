class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic1 = {}
        if len(s) != len(t):
            return False
        for n in s:
            dic1[n] = dic1.get(n, 0) + 1
        for n in t:
            if (n in dic1 and dic1[n] < 1) or n not in dic1:
                return False
            else:
                dic1[n] -= 1
        return True
