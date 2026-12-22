class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        l=[]
        for i in range(left,right+1):
            n= i
            value = 0
            while n !=0:
                digit = n%10
                if digit == 0 or i%digit != 0:
                    value +=1
                n = n//10
            if value == 0:
                l.append(i)

        return l