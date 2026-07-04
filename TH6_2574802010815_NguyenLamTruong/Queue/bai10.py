def push(queue, data):
    n = len(queue)
    shift = False
    for i in range(n):
        if data < queue[i]:
            queue.insert(i, data)
            shift = True
            break
    if shift == False:
        queue.append(data)
        
def pop(queue):
    return queue.pop()

if __name__ == '__main__':
    queue = []
    data = [5,6,3,2,1]
    for d in data:
        push(queue, d)
    print(queue)
    while len(queue) > 0:
        print(f'{pop(queue)} -> {queue}')
    