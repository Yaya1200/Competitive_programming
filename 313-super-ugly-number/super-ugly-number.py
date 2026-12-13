class Solution:
    def nthSuperUglyNumber(self, n: int, primes: list[int]) -> int:
        dp = [1] * (n + 1)
        hash_map = set()
        array = [1]
        heapq.heapify(array)
        for i in range(1, n + 1):
            value = heapq.heappop(array)
            dp[i] = value
            for i in primes:
                candidate = value * i
                if candidate not in hash_map:
                    heapq.heappush(array, candidate)
                    hash_map.add(candidate)

        return dp[n]
