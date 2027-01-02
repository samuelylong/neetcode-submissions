class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights)-1

        max_area = min(heights[left], heights[right]) * (right - left)
        while left < right:
            if heights[left] > heights[right]:
                right -= 1  # move inward from the right
            elif heights[right] > heights[left]:
                left += 1   # move inward from the left
            else:
                left += 1

            if min(heights[left], heights[right]) * (right - left) > max_area:
                max_area = min(heights[left], heights[right]) * (right - left)

        return max_area