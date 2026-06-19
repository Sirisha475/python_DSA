def enqueue(value):
    if size==len(queue): return 'queue overflow'
    rear+=1
    size+=1
    queue[rear]=value
    return True
    