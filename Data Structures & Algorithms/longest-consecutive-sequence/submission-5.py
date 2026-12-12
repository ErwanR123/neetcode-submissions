class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set=set(nums)
        if nums_set==[]:
            return 0
        count=0
        if len(nums_set)>=1:
            count+=1
            for ele in nums_set:
                if ele-1 not in nums_set:
                    i=1
                    while ele+i in nums_set:
                        if i >= count:
                            count+=1
                        i+=1
        return count
