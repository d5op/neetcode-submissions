class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = len(nums)
        n, i = 0, (l // 2) 
        res = float('inf')
        while n <= (l // 2):       
            while i < l:
                res = min(nums[i], res)
                i += 1
            res = min(res, nums[n])
            n += 1
        return int(res)
            