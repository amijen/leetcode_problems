class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1 : return False
        inp_out = {
            "(" : ")",
            "{" : "}",
            "[" : "]"
        }
        from collections import deque
        st = deque()
        for el in s: 
            if el in "({[":
                st.append(el)
            else :
                if len(st) == 0 : return False
                inp = st.pop()
                expected_out = inp_out[inp]
                if expected_out != el : 
                    return False
        if len(st) > 0 : return False
        return True