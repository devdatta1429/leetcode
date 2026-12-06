class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        # Sort intervals based on ending time
        intervals.sort(key=lambda x: x[1])

        count = 0
        # Store the ending time of the last kept interval
        previous_end = intervals[0][1]

        for i in range(1, len(intervals)):
            start = intervals[i][0]
            end = intervals[i][1]

            # Check if current interval overlaps
            if start < previous_end:
                count += 1
            else:
                # No overlap, so keep this interval
                previous_end = end

        return count

        """
        intervals.sort(key=lambda x: x[1])

        count = 0
        prev_end = float('-inf')

        for start, end in intervals:
            if start < prev_end:
                count += 1
            else:
                prev_end = end

        return count """

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna