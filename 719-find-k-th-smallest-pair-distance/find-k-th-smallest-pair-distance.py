class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:
        nums.sort()
        left = 0
        right = nums[-1] - nums[0]
        def countPairs(distance):
            count = 0
            left = 0

            for right in range(len(nums)):
                while nums[right] - nums[left] > distance:
                    left += 1

                count += right - left

            return count
        while left < right:
            mid = left + (right - left) // 2

            if countPairs(mid) >= k:
                right = mid
            else:
                left = mid + 1

        return left