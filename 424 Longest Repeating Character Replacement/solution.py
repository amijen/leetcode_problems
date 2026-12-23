class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        occurence = {}
        result = 0
        left = 0
        max_frequent = 0   

        for right in range(len(s)):
            occurence[s[right]] = occurence.get(s[right], 0) + 1
            max_frequent = max(max_frequent, occurence[s[right]])
            while (right - left + 1) - max_frequent > k :
                occurence[s[left]] -= 1
                left += 1
            
            result = max(result, right - left + 1)
        
        return result
