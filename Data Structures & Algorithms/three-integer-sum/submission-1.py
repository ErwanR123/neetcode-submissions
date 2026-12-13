class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        out=[]
        nums_s=sorted(nums)
        i=0
        j=len(nums_s)-1
        k=1

        while i<k<j:
            if nums_s[i]+nums_s[j]+nums_s[k]==0 and k!=j and k!=i and i!=j:
                if [nums_s[i],nums_s[k],nums_s[j]] not in out:
                    out.append([nums_s[i],nums_s[k],nums_s[j]])
                k+=1
            elif nums_s[i]+nums_s[j]+nums_s[k]<0:
                k+=1
            elif nums_s[i]+nums_s[j]+nums_s[k]>0:
                j-=1
            if j==k:
                i+=1
                k=i+1
                j=len(nums_s)-1
        return out