class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)

        for n in nums:
            freq[n] += 1
        freq = sorted(freq, key=lambda x: freq[x], reverse=True)
        return freq[:k]