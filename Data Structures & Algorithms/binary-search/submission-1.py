class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l=0
        h=len(nums)-1
        mid=l+(h-l)//2
        for i in range(len(nums)):
            mid=l+(h-l)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]>target:
                h=mid -1
            elif nums[mid]<target:
                l=mid+1
        return -1              