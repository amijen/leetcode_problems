class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        freq1 = {}
        freq2 = {}

        for el in s1:
            freq1[el] = freq1.get(el, 0) + 1

        for i in range(len(s1)):
            freq2[s2[i]] = freq2.get(s2[i], 0) + 1

        if freq1 == freq2:
            return True

        for i in range(len(s1), len(s2)):
            new_char = s2[i]
            old_char = s2[i - len(s1)]

            freq2[new_char] = freq2.get(new_char, 0) + 1
            freq2[old_char] -= 1

            if freq2[old_char] == 0:
                del freq2[old_char]

            if freq1 == freq2:
                return True

        return False