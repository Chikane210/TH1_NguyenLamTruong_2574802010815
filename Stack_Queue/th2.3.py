from queue import Queue
def queue(arr):
    q = Queue(maxsize=5) #tao mot hang doi voi kich thuoc toi da la 5
    print(q.qsize())
    for data in arr:
        q.put(data) #them du lieu vao hang doi
    print(q.qsize())
    print(q.get()) #lay va xoa phan tu o dau hang doi
    print(q.get())
    
arr = ['data science', 'data analytics', 'data structures and algorithms', 'big data', 'learning data analytics']
queue(arr)