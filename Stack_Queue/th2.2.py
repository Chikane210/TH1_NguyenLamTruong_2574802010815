from collections import deque
def queue(arr):
    myQueue = deque() #tao mot hang doi hai dau
    for data in arr:
        myQueue.append(data) #them du lieu vao hang doi
    print(myQueue)
    print(myQueue.popleft()) #lay va xoa phan tu o dau hang doi
    print(myQueue.popleft())
    print(myQueue)

arr = ['data science', 'data analytics', 'data structures and algorithms', 'big data', 'learning data analytics']
queue(arr)