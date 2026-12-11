class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        output=[]
        for ele in nums1:
            if ele in nums2:
                output.append(ele)
            output=list(set(output))
        return output