from collections import deque
def stack(arr):
    myStack = deque() #tao mot hang doi hai dau
    for data in arr:
        myStack.append(data) #them du lieu vao ngan xep
    myStack.pop() #lay du lieu ra khoi ngan xep
    myStack.pop()
    return myStack

arr = ['data science', 'data analytics', 'data structures and algorithms', 'big data', 'learning data analytics']
print('Ngan xep ban dau:', arr)
print('Ngan xep sau khi pop:', stack(arr))