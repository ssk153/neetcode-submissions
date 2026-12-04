class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        numlist = []
        nums.sort()
        length = len(nums)
        for n in range(length - 2):
            i, j = n+1,  length - 1
            if n > 0 and nums[n] == nums[n-1]:
                continue
            while i < j:
                total = nums[n] + nums[i] + nums[j]
                if total > 0:
                    j -= 1
                elif total < 0:
                    i += 1
                else:
                    numlist.append([nums[n], nums[i], nums[j]])
                    i += 1
                    j -= 1
                    
                    while i < j and nums[i] == nums[i - 1]:
                        i += 1

                    while i < j and nums[j] == nums[j + 1]:
                        j -= 1
        return numlist