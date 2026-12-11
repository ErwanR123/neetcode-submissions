class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i=0
        j=len(heights)-1
        max_vol=0
        while j>i:
            vol=(j-i)*min(heights[j],heights[i])
            if vol>max_vol:
                    max_vol=vol
            if heights[j] > heights[i]:
                i+=1
            else:
                j-=1
        return max_vol
