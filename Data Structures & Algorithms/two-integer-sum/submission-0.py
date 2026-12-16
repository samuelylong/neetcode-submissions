class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        index = 0

        while index < len(nums):
            desired_num = target - nums[index]

            if desired_num in seen.keys():
                return [seen[desired_num], index]
            
            seen[nums[index]] = index
            index += 1