class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        dic={}
        for i,n in enumerate(numbers):
            if target - n in dic: 
                return[dic[target-n]+1,i+1]
            else:
                dic[n]=i