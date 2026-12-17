class Solution(object):         
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        i= 1
        j= max(piles)

        while i<j:
            k=(i+j)//2
            hours=0
            for pile in piles:
                if pile%k==0:
                    hours+=pile//k
                else:
                    hours+=(pile//k)+1

            if hours<=h:
                j=k
            else:
                i=k+1
        return i