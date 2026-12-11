class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left=[1]
        right=[1]
        for i in range(1,len(nums)):
            left.append(left[i-1]*nums[i-1])
            right.append(right[i-1]*nums[-i])

        right=right[::-1]
        out=[]
        for i in range(len(left)):
            out.append(left[i]*right[i])
        return out
        