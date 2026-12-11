class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #input array of integers
        #output array of the product of all elements (except  nums[i])
        res = [1]*(len(nums))
        #add the product of the numbers going from the first position into the result

        prefix = 1
        for n in range(len(nums)):
            res[n] = prefix
            prefix *= nums[n]
        suffix = 1
        for n in range(len(nums)-1, -1, -1):
            res[n] *= suffix
            suffix *= nums[n]
        
        return res



        