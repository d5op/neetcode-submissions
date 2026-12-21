class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}
        for i,n in enumerate(nums):
            com = target - n
            if com in dic:
                return [dic[com], i]
            else:
                dic[n] = i
        