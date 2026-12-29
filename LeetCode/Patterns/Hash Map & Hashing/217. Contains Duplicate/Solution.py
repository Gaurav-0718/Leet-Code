class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        checker = dict()

        for i in nums:
            if i in checker:
                return True
            else:
                checker[i] = 1
        
        return False