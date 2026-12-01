class Solution:
    def topKFrequent(self, nums, k):
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        sorted_nums = sorted(freq, key=freq.get, reverse=True)

        result = []

        for i in range(k):
            result.append(sorted_nums[i])

        return result