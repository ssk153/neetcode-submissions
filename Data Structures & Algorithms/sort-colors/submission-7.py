class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zero = one = 0

        for two in range(len(nums)):
            current = nums[two]

            nums[two] = 2

            if current == 1:
                nums[one] = 1
                one += 1
            elif current == 0:
                nums[one] = 1
                nums[zero] = 0
                one += 1
                zero += 1