class Solution:
    def reorganizeString(self, s: str) -> str:
        freq = Counter(s)
        if max(freq.values()) > (len(s) + 1) // 2:
            return ""
        heap = [(-count, char) for char, count in freq.items()]
        heapq.heapify(heap)
        output = []
        while len(heap) > 1:
            count1, char1 = heapq.heappop(heap)
            count2, char2 = heapq.heappop(heap)
            output.append(char1)
            output.append(char2)
            if count1 + 1 < 0:
                heapq.heappush(heap, (count1 + 1, char1))

            if count2 + 1 < 0:
                heapq.heappush(heap, (count2 + 1, char2))
        if heap:
            output.append(heap[0][1])

        return "".join(output)