class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #input list of integers
        #output an integer of the length of the longest consecutive sequence

        num_set = set(nums)
        longest= 0

        #checks if the number is the start of a sequence
        for n in nums:
            if (n - 1) not in num_set:
                length = 0
                while (n + length) in num_set:
                    length += 1
                #we need to update the output variable with an updated length everytime it iterates through the various sequences
                longest = max(length,longest)
                #this finds the largest number between length and longest and updates the output variable
        return longest    