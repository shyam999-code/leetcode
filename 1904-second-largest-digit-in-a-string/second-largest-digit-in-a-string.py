class Solution:
    def secondHighest(self, s: str) -> int:
        m1=-1
        m2=-1
        for i in s:
            if i.isdigit():
                v=int(i)
                if v>m1:
                    m2=m1
                    m1=v
                elif v<m1 and v>m2:
                    m2=v
        return m2

