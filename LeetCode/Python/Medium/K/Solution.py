class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        row = "0"
        for i in range(2,n+1):
            l = []
            for j in range(len(row)):
                if row[j] == "0":
                    l.append("01")
                else:
                    l.append("10")
            row = "".join(l)

        return int(row[k-1])