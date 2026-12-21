class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        pos = {}
        ans = []
        c = 0
        for n in strs:
            s = tuple(sorted(n))
            if s in pos:
                ans[pos[s]].append(n)
            else:
                pos[s] = c
                c += 1
                ans.append([n])
        return ans