class Solution:
    def mincostToHireWorkers(self, quality, wage, k):
        workers = []
        for i in range(len(quality)):
            ratio = wage[i] / quality[i]
            workers.append((ratio, quality[i]))
        workers.sort()
        max_heap = []
        total_quality = 0
        answer = float('inf')
        for ratio, q in workers:
            heapq.heappush(max_heap, -q)
            total_quality += q
            if len(max_heap) > k:
                largest = -heapq.heappop(max_heap)
                total_quality -= largest
            if len(max_heap) == k:
                cost = ratio * total_quality
                answer = min(answer, cost)
        return answer