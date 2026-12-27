
class Solution:
    def find132pattern(self, nums: list[int]) -> bool:
        stack = []
        num = float('-inf')
        for i in range(len(nums) - 1, -1, -1):
            if nums[i] < num:
                return True
            while stack and nums[i] > stack[-1]:
                num = stack.pop()
            stack.append(nums[i])
        return False



        