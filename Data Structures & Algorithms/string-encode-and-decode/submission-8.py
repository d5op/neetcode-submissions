class Solution:

    def encode(self, strs: List[str]) -> str:
        en = ""
        for w in strs:
            en += str(len(w)) + "#" + w
        return en
        

    def decode(self, s: str) -> List[str]:
        res = []
    
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            l = int(s[i:j])
            end = j + l + 1
            res.append(str(s[j+1:end]))
            i = end
        return res


