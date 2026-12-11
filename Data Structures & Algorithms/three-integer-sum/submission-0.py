class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i,a in enumerate(nums):
            if a > 0:
                break #we do this because if i is positive and both pointers are on the right of i, then 3 positive numbers cannot = to 0
            if i > 0 and a == nums[i-1]:
                continue #we dont call the rest of the loop because if num[i-1] is the same as num[i], then we have already gone through all of the options

            l,r = i + 1, len(nums) - 1
            while l < r:
                sum = a + nums[l] + nums[r]
                if sum > 0:
                    r -= 1
                elif sum < 0:
                    l += 1
                else:
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l-1] and l < r:
                        l += 1
                
        
        return res
