class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        s, f = 0, 0

        while True: #until they intersect, but they're already intersecting a the beginning
            s = nums[s] #this is equivalent to slow.next
            f = nums[nums[f]] #this is fast.next.next 
            if s == f:
                break

        s2 = 0
        while True:
            s = nums[s]
            s2 = nums[s2]
            if s == s2:
                return s