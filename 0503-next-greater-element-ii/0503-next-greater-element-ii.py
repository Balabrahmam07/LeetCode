class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        ans = [-1] * len(nums)
        stack = []
        next_great = {}
        n = len(nums)

        for i in range(2 * n):
            idx = i % n

            while stack and nums[idx] > nums[stack[-1]]:
                popped = stack.pop()
                ans[popped] = nums[idx]

            if i < n:
                stack.append(idx)
            
        return ans