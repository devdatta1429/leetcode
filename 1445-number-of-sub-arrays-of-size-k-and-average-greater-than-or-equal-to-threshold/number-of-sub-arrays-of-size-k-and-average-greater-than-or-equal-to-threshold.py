class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:

        count = 0
        total = sum(arr[:k])

        if total >= k * threshold:
            count += 1

        s = 0

        for i in range(k, len(arr)):

            total -= arr[s]
            total += arr[i]

            if total >= k * threshold:
                count += 1

            s += 1

        return count

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna