class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        l = sorted(list(set(nums)))
        res = cur = 1
        for n in range(1, len(l)):
            if l[n-1] == l[n] - 1:
                cur += 1
            else:
                cur = 1
            res = max(res, cur)
        return res
