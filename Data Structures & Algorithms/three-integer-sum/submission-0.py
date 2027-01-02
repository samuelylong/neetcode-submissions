class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        answers = []

        for index, num in enumerate(nums):
            # Skip duplicate first numbers
            if index > 0 and num == nums[index - 1]:
                continue

            i = index + 1
            j = len(nums) - 1

            while i < j:
                left_num = nums[i]
                right_num = nums[j]
                total = num + left_num + right_num

                if total == 0:
                    answers.append([num, left_num, right_num])
                    i += 1
                    j -= 1
                    # Skip duplicate second numbers
                    while i < j and nums[i] == nums[i - 1]:
                        i += 1
                elif total > 0:  # too large
                    j -= 1
                else:  # too small
                    i += 1

        return answers