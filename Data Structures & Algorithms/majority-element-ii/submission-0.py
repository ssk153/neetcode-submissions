class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freq = defaultdict(int)

        for n in nums:
            freq[n] += 1

        num = []
        for k, v in freq.items():
            if v > len(nums)//3:
                num.append(k)
        return num