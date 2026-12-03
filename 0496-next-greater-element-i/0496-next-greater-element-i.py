class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ans  = [-1] * len(nums1)
        nums2_len = len(nums2)
        for i, num in enumerate(nums1):
            if num in nums2:
                idx = nums2.index(num)
                for j in range(idx, nums2_len):
                    if j < nums2_len - 1 and num < nums2[j + 1]:
                        ans[i] = nums2[j + 1]
                        break
        return ans
