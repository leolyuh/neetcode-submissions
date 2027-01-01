class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}

        for n in nums:
            counter[n] = 1 + counter.get(n, 0)

        arr = []
        for num, count in counter.items():
            arr.append([count, num])
        arr.sort()

        res = []
        while len(res) < k:
            count, num = arr.pop()
            res.append(num)

        return res

            
