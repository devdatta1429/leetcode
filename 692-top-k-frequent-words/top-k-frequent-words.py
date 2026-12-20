import heapq
class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:

        dic = {}
        for i in words:
            dic[i] = dic.get(i,0) +1

        lst=[]
        for key,value in dic.items():
            heapq.heappush(lst,(-value,key))

        ls = []
        for _ in range(k):
            ls.append(heapq.heappop(lst)[1])

        return ls



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna