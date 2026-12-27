class Solution:
    def isValid(self, s: str) -> bool:
        ch = {
            "(" : ")",
            "{" : "}",
            "[" : "]"
        }
        st = []
        for n in s:
            if n in ch:
                st.append(ch[n])
            else:
                if not st or st.pop() != n:
                    return False
        return not st