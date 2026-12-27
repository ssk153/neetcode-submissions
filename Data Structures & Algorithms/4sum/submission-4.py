class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                    continue
            for n in range(i + 1, len(nums)):
                a, b = nums[i], nums[n]

                if n > i + 1 and nums[n] == nums[n - 1]:
                    continue

                j, k = n + 1, len(nums) - 1
                while j < k:
                    total = nums[i] + nums[n] + nums[j] + nums[k]

                    if total < target:
                        j += 1

                    elif total > target:
                        k -= 1

                    else:
                        res.append([a, b, nums[j], nums[k]])
                        j += 1
                        k -= 1

                        while j < k and nums[j] == nums[j - 1]:
                            j += 1

                        while j < k and nums[k] == nums[k + 1]:
                            k -= 1
        return res