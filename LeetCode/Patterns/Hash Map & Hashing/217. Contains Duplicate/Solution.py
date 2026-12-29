class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        count = dict()
        for i in nums:
            if i in count:
                return True
            else:
                count[i] = 1
        return False