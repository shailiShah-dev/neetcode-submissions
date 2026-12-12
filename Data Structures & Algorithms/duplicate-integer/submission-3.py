class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        i=0
        l=len(nums)
        uniq=set()
        while i<l:
            if nums[i] not in uniq:
                uniq.add(nums[i])
                i+=1
            else:
                return True
        return False