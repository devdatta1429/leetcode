class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:

        total = sum(arr[:k])
        avg = total//k
        count=0

        if avg >= threshold :
                count+=1
                
        for i in range(k,len(arr)):
            total -= arr[i-k]
            total += arr[i]
            avg = total//k

            if avg >= threshold :
                count+=1

        return count


























        # count = 0
        # total = sum(arr[:k])

        # if total >= k * threshold:
        #     count += 1

        # s = 0

        # for i in range(k, len(arr)):

        #     total -= arr[s]
        #     total += arr[i]

        #     if total >= k * threshold:
        #         count += 1

        #     s += 1

        # return count

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna