class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ans  = [-1] * len(nums1)
        stack = []
        next_great = {}

        for num in nums2:
            while stack and num > stack[-1]:
                next_great[stack.pop()] = num
            stack.append(num)
            if num <= stack[-1]:
                stack.append(num)
        for i, num1 in enumerate(nums1):
            ans[i] = next_great.get(num1, -1)
        return ans
