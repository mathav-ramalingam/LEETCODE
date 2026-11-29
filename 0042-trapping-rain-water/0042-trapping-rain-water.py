class Solution:
    def trap(self, height: list[int]) -> int:
        
        totalWater = 0
        l, r = 0, len(height)-1
        maxleft, maxright = height[l], height[r]

        while l < r:
            if maxleft < maxright:
                l += 1
                maxleft = max(maxleft, height[l])
                totalWater += maxleft - height[l]
            else:
                r -= 1
                maxright = max(maxright, height[r])
                totalWater += maxright - height[r]
        
        return totalWater