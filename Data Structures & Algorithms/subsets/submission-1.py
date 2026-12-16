class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res=[]
        def back(st,path):
            res.append(path[:])
            for j in range(st,len(nums)):
                path.append(nums[j])
                back(j+1,path)
                path.pop()
        back(0,[])
        return res
        