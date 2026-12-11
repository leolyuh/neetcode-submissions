class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # we want to find the area of the container
        # to find the length we find the difference between the two highest bars
        # we want to find the two highest bars that give us the highest length
        res = 0
        l, r = 0, len(heights) - 1

        while l < r:
            area = min(heights[l], heights[r]) * (r - l)
            res = max(area, res)
            if heights[l] < heights[r]:
                l += 1
            elif heights[l] > heights[r]:
                r -= 1
            else:
                l += 1

        return res

