class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def swap(arr, i, j):
            arr[i], arr[j] = arr[j], arr[i]

        l, i, r = 0, 0, len(nums) - 1

        while i <= r:
            if nums[i] == 0:
                swap(nums, i, l)
                l += 1

            elif nums[i] == 2:
                swap(nums, i, r)
                r -= 1
                i -= 1
            i += 1