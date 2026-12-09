
class Solution:
    def maxArea(self, height):
        l = 0
        n=len(height)
        r = n-1
        max_water = 0

        while l < r:
            width = r - l
            h = min(height[l], height[r])

            area = width * h
            max_water = max(max_water, area)

            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return max_water
s=Solution()
print(s.maxArea([1,8,6,2,5,4,8,3,7]))
