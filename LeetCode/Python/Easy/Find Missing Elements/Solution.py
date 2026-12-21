class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        nums.sort()
        last = nums[-1]
        l = []
        for i in range(len(nums)):
            if nums[i] != last and (nums[i]+1) != nums[i+1] :
                for j in range(nums[i]+1,nums[i+1]):
                    l.append(j)

        return l