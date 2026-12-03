class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # define height formula
        # width * min(heights) => area = (r-l) * min(h[l], h[r])
        # keep moving l and r pointers based on values
        # move whichever (l or r) pointer's heigh is smaller
        l, r = 0, len(heights)-1
        maxArea = 0

        while l < r:
            # calcualte area
            area = (r-l) * min(heights[r], heights[l])
            # update max area
            maxArea = max(area, maxArea)

            # which one is smaller? => move it!
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return maxArea
        