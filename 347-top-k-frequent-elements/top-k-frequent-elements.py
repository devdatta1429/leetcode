import heapq

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        # Step 1: Count frequency
        dic = {}

        for i in nums:
            dic[i] = dic.get(i, 0) + 1

        # Step 2: Create a min heap
        min_heap = []

        for num, freq in dic.items():
            heapq.heappush(min_heap, (freq, num))

            # Keep only k elements
            if len(min_heap) > k:
                heapq.heappop(min_heap)

        # Step 3: Get the numbers
        result = []

        for freq, num in min_heap:
            result.append(num)

        return result

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna