class Solution:
    def subArrayRanges(self, arr: list[int]) -> int:
        ans=0
        
        for i in range(len(arr)):
            small=arr[i]
            larg=arr[i]
            for j in range(i,len(arr)):
                small=min(small,arr[j])
                larg=max(larg,arr[j])
                ans+=abs(larg-small)

        return ans        
        