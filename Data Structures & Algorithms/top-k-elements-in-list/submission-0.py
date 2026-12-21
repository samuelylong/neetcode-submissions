class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for num in nums:
            if d.get(num) == None:
                d[num] = 1
            else:
                d[num] += 1
        
        freq = [[] for i in range(len(nums) + 1)]
        for num, count in d.items():
            freq[count].append(num)

        ans = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                ans.append(num)
                if len(ans) == k:
                    return ans