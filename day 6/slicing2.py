nums=[1,2,3,4,0]
def s(nums):
    if len(nums)<=1: return nums
    L=len(nums)
    left=nums[:L//2]
    right=nums[L//2:]
    print(s(left),s(right))
    return nums
s(nums)