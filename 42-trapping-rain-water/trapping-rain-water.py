class Solution:
    def trap(self, height: list[int]) -> int:
        left = 0
        right = len(height)-1

        left_max = 0
        right_max = 0

        water = 0

        # Two-pointer approach: O(n) time, O(1) extra space.
        # At each step we move the smaller side inward,
        # because the trapped water is limited by the max height on that side.
        while left<right:
            if height[left] < height[right]:
                if height[left] > left_max:
                    left_max = height[left]  # update left max
                else:
                    water += left_max - height[left]  # accumulate trapped water
                left+=1

            else:
                if height[right] >= right_max:
                    right_max = height[right]  # update right max
                else:
                    water += right_max - height[right]  # accumulate trapped water
                right-=1
            
        return water  # Correct solution with optimal linear time and constant space.