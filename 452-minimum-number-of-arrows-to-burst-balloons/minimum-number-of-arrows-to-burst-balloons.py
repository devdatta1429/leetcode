
class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        if not points:
            return 0

        # Sort balloons based on ending position
        points.sort(key=lambda x: x[1])

        # Shoot the first arrow at the end of the first balloon
        last_arrow = points[0][1]
        # We need at least one arrow
        arrow_count = 1

        # Check remaining balloons
        for i in range(1, len(points)):

            start = points[i][0]
            end = points[i][1]

            # If current balloon starts after our last arrow
            if last_arrow < start  :

                # We need another arrow
                arrow_count += 1
                # Shoot it at the end of the current balloon
                last_arrow = end

        return arrow_count


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna