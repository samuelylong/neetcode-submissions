class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zero_count = 0
        for num in nums:
            if num == 0:
                zero_count += 1
            else:
                product *= num

            if zero_count > 1:
                product = 0
                break

        ans = []
        for num in nums:
                
            if num != 0:
                if zero_count == 1:
                    ans.append(0)
                else:
                    ans.append(int(product/num))
            else:
                ans.append(product)

        return ans