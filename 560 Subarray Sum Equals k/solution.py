class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        prefixSums = {}
        res = 0
        currSum = 0 

        for val in nums:
            currSum += val
            
            # If currSum is equal to desired k, then a new subarray is found 
            if currSum == k:
                res += 1 
            
            # Check if difference exists in the prefixSums dictionary 
            if currSum - k in prefixSums:
                res += prefixSums[currSum-k]
            
            # Add currSum to the dictionary of prefix sums
            prefixSums[currSum] = prefixSums.get(currSum, 0) + 1
    
        return res