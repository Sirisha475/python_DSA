front=0
rear=-1
queue=[None]
size=0
def enqueue(value):
    if size==len(queue): return queue
    rear +=1
    size+=1
    queue[rear]=value
    return True
def dequeue ():
    if size==0: return False
    front+=1
    return True
def peak ():
    return queue[front]
    