class Solution:
    def maxArea(self, heights: List[int]) -> int:
        best_area = 0
        left, right = 0, len(heights) - 1

        while left < right:
            area = (right - left) * min(heights[left], heights[right])
            best_area = max(best_area, area)

            if heights[left] >= heights[right]:
                right -= 1
            else:
                left += 1
        
        return best_area