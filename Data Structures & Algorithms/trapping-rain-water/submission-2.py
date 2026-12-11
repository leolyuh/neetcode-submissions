class Solution:
    def trap(self, height: List[int]) -> int:
        
        n = len(height)
        if n == 0:
            return 0

        res = 0
        l, r = 0, len(height) -1
        maxL, maxR = height[l], height[r]

        while l < r: # to prevent overlap
            if maxL < maxR: #we only care about the maxL and max R values because l and r are the iterators 
                l += 1 #move l to right
                maxL = max(maxL, height[l])  #update maxL
                res += maxL - height[l] #avoid negative numbers
            else:
                r -= 1
                maxR = max(maxR, height[r])
                res += maxR - height[r]

        return res
        