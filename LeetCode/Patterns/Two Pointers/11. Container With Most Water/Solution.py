class Solution:
    def maxArea(self, height: List[int]) -> int:
        container = 0

        p1 = 0
        p2 = len(height)-1
        current = 0

        while p1<=p2:
            current = abs(p2-p1)*min(height[p1],height[p2])
            container = max(current,container)

            if height[p1]<height[p2]:
                p1+=1
            else:
                p2-=1
    
        return container