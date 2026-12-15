class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        L, S = nums1, nums2
        total = len(nums1) + len(nums2)
        half = total // 2

        if len(L) < len(S):
            L, S = S, L

        l, r = 0, len(S)

        while l <= r:
            m = (l + r) //2#the max ele in S left
            #defining boundaries with indices
            Sleft = m - 1
            Sright = m
            Lleft = half - m - 1
            Lright = half - m

            LleftVal = L[Lleft] if Lleft >= 0 else float('-inf')
            SleftVal = S[Sleft] if Sleft >= 0 else float('-inf')
            LrightVal = L[Lright] if Lright < len(L) else float('inf')
            SrightVal = S[Sright] if Sright < len(S) else float('inf')

            #moving the window
            #if valid window
            if SleftVal <= LrightVal and LleftVal <= SrightVal:
                if total % 2 == 0:
                    return (max(SleftVal, LleftVal) + min(SrightVal, LrightVal)) / 2
                else:
                    return min(SrightVal, LrightVal)
            #if invalid window 
            elif SleftVal > LrightVal:
                r = m - 1
            else:
                l = m + 1







        








