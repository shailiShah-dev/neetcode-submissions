class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i,j=0,len(heights)-1
        max_ar=0
        while i < j:
            ar=min(heights[j],heights[i])*(j-i)
            if ar>max_ar:
                max_ar=ar
            if heights[j]<heights[i]:
                j-=1
            elif heights[i]<heights[j]:
                i+=1
            else:
                i+=1
                j-=1
        return max_ar

