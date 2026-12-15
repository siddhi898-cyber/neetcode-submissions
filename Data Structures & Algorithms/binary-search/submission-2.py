class Solution:
    def Bs(self,nums,target,st,end):
        while st<=end:
            mid=(st+end)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]<target:
                return self.Bs(nums,target,mid+1,end)
            else:
                return self.Bs(nums,target,st,mid-1)
        return -1
                

    def search(self, nums: List[int], target: int) -> int:
        return self.Bs(nums,target,0,len(nums)-1)
