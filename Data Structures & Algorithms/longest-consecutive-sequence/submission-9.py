class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        res = 0
        for n in s:
            if n-1 not in s:
                end = n + 1
                while end in s:
                    end += 1
                res = max(res, end-n)
        return res
