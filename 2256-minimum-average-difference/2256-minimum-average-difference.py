
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total=sum(nums)
        ans=float("inf")
        n=len(nums)
        prefix=0
        for i in range(len(nums)):
            prefix+=nums[i]
            left_avg=prefix//(i+1)
            if i==n-1:
                right_avg=0
            else:
                right_avg=(total-prefix)//(n-i-1)  

            avg=abs(right_avg-left_avg)
            if(avg<ans):
                ans=avg
                index=i
        return index               
