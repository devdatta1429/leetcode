import heapq

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        dic = {}
        for ik in nums:
            dic[ik] = dic.get(ik,0) + 1

        lst = [[] for l in range(len(nums) + 1)]

        for i,j in dic.items():
            lst[j].append(i)

        lst2 = []

        for ia in range(len(lst)- 1, 0 , -1):
            for p in lst[ia]:
                lst2.append(p)

            if len(lst2)==k:
                return lst2




        # # Step 1: Count frequency
        # dic = {}

        # for i in nums:
        #     dic[i] = dic.get(i, 0) + 1

        # # Step 2: Create a min heap
        # min_heap = []

        # for num, freq in dic.items():
        #     heapq.heappush(min_heap, (freq, num))

        #     # Keep only k elements
        #     if len(min_heap) > k:
        #         heapq.heappop(min_heap)

        # # Step 3: Get the numbers
        # result = []

        # for freq, num in min_heap:
        #     result.append(num)

        # return result

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna