class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zero = one = two = 0

        for n in nums:
            if n == 0:
                nums[two] = 2
                nums[one] = 1
                nums[zero] = 0

                two += 1
                one += 1
                zero += 1
            
            elif n == 1:
                nums[two] = 2
                nums[one] = 1
                two += 1
                one += 1
            
            else:
                nums[two] = 2
                two += 1