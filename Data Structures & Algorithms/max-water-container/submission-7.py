class Solution:
    def maxArea(self, heights: List[int]) -> int:
        m = 0

        l, r = 0, len(heights) - 1

        while l < r:
            gap = r - l 
            cur = min(heights[l],heights[r]) * gap
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
            m = max(m, cur)
        return m
