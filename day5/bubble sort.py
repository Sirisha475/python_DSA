def BubbleSort(nums):
    for j in range(L):
        swapped = False
        for i in range(L-1-j):
            c+=1
            if nums[i]>nums[i+1]:
                nums[i],nums[i+1] = nums[i+1]
                swapped = True
            print(c,j,i,nums)
        if not swapped:
            break
    return nums