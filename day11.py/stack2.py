stack=[5,3,8,2,6]
l=len(stack)
t=8
for i in range(l):
    if stack.pop()==t:
        print("found")
        break