class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        left=0
        right=len(nums)-1

        while left<=right:
            mid=(left+right)//2
            if target>nums[-1]:
                if nums[mid]==target:
                    return mid
                elif nums[mid]>target:
                    right=mid-1
                elif nums[mid]<target and nums[mid]<=nums[-1]:
                    right=mid-1
                else:
                    left=mid+1

            else:
                if nums[mid]==target:
                    return mid
                elif nums[mid]>target and nums[mid]<=nums[-1]:
                    right=mid-1
                else:
                    left=mid+1
        return -1

