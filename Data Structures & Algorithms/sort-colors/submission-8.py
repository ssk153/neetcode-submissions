class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zero = one = 0

        for two in range(len(nums)):
            current = nums[two]

            nums[two] = 2

            if current < 2:
                nums[one] = 1
                one += 1
            if current < 1:
                nums[zero] = 0
                zero += 1