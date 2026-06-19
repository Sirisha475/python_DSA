stack=[5,7,6,4,3]
l=len(stack)
t=0
for i in stack:
    if stack.pop()==t:
        print("found")
        break