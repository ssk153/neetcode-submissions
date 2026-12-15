class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = {}

        for n in nums:
            if n in count:
                count[n] += 1
            
            else:
                count[n] = 1
        return sorted(count, key=lambda x: count[x], reverse=True)[0]