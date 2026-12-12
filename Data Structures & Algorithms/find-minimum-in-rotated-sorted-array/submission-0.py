class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            if nums[m] < nums[r]: #has been rotated and middle is smaller than anything on the right
                r = m
            else: #has to be on the right
                l = m + 1
        return nums[(l + r) // 2]


