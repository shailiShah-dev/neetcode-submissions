class Solution:
    def trap(self, height: List[int]) -> int:
        total_quan=0
        l=len(height)
        if l==0:
            return 0
        pre=[0]*l
        suff=[0]*l
        pre[0]=height[0]
        for i in range(1,l):
            pre[i]=max(pre[i-1],height[i])
        suff[-1]=height[-1]
        for j in range(l-2,-1,-1):
            suff[j]=max(height[j],suff[j+1])
        for i in range(l):
            total_quan+=min(pre[i],suff[i])-height[i]
        return total_quan

            



