from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        collec=Counter(nums)
        collec2=collec.most_common(k)
        output=[]
        for val in collec2:
            a,b=val
            output.append(a)
        return(sorted(output))
        