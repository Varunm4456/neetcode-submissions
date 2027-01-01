class Solution:
    def maxArea(self, heights: List[int]) -> int:
        best = 0
        left = 0
        right = len(heights) - 1

        while left < right:
            width = right - left                          # positions
            height = min(heights[left], heights[right])   # values
            best = max(best, width * height)

            if heights[left] <= heights[right]:           # move the shorter wall
                left += 1
            else:
                right -= 1

        return best



        