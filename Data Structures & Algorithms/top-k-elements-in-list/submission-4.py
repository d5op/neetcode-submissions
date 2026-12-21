class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for n in nums:
            dic[n] = dic.get(n, 0) + 1
        ans = []

        for i, n in enumerate(sorted(dic, key=dic.get, reverse=True)):
            if i >= k:
                return ans
            ans.append(n)
        return ans