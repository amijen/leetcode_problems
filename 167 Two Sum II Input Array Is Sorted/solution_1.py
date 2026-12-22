class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        for i in range(len(numbers)-1) :
            current = numbers[i] 
            rest = target - current
            if rest in numbers : 
                if rest == current: 
                    if numbers[i+1] == rest:
                        return [i+1, i+2]
                    else: return False
                return [i+1, numbers.index(rest)+1]