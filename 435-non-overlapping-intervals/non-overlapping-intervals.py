class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort (key = lambda x : x[1])
        
        count = 0
        previous_end = intervals[0][1]

        for i in range(1,len(intervals)):

            start = intervals[i][0]
            end = intervals[i][1]

            if start < previous_end :
                count+=1
            else:
                previous_end = end
        
        return count

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna