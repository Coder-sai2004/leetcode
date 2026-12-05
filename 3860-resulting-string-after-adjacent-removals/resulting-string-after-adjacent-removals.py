class Solution:
    def resultingString(self, s: str) -> str:
        st = []

        for ch in s:
            if st:
                x = ord(ch)
                y = ord(st[-1])

                if abs(x - y) == 1 or abs(x - y) == 25:
                    st.pop()
                else:
                    st.append(ch)

            else:
                st.append(ch)
        
        return "".join(st)