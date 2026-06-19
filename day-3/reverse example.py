nums=input().split()
L=len(nums)
c=0
for i in range(L):
  for j in range(+1,L):
      c+=1
      print(c,i,j,nums[L-i-j])