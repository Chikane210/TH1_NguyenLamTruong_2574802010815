def queue(arr):
    myQueue = []
    for data in arr:
        myQueue.append(data) #them du lieu vao hang doi
    myQueue.pop(0) #lay du lieu ra khoi hang doi
    myQueue.pop(0)
    return myQueue

arr = ['data science', 'data analytics', 'data structures and algorithms', 'big data', 'learning data analytics']
print('Hang doi ban dau:', arr)
print('Hang doi sau khi pop:', queue(arr))