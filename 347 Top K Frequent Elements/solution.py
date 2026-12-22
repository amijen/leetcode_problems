class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        frequency = {}
        
        for num in nums : 
            frequency[num] = frequency.get(num, 0) + 1
        
        sorted_elements = sorted(
            frequency,
            key = lambda x: frequency[x],
            reverse = True
        )

        return sorted_elements[:k]