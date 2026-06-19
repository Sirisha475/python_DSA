nums=[1,2,3,4,0]
def split(nums):
    L=len(nums)
    return nums[:L//2],nums[L//2]
print(split(nums))
