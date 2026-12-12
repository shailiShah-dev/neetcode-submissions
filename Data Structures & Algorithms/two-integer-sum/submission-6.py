class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i=0
        j=len(nums)-1
        dic_rec={}
        for ind,val in enumerate(nums):
            if val not in dic_rec.keys():
                dic_rec[val]=ind
            need=target-val
            if need in dic_rec.keys() and dic_rec[need]!=ind:
                ind1=dic_rec[need]
                return [ind1,ind]

            
