class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        res = []
        q = deque()
        l, r = 0, 0

        #get rid of smaller values
        while r < len(nums):
            while len(q) > 0 and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

        #get rid of left most if not in window
            while l > q[0]:
                q.popleft()

            #shift the windows and add max to results
            if (r + 1) >= k:
                res.append(nums[q[0]])
                l += 1
            r += 1

        return res