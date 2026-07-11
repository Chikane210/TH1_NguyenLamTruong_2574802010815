# Bài 7. Đảo ngược hàng đợi
# Đảo ngược thứ tự các phần tử trong hàng đợi (dùng ngăn xếp hoặc đệ quy).
# Ví dụ: [1,2,3] → [3,2,1]

def reverseQueue(queue):
    res = []
    while queue:
        res.append(queue.pop())
    return res

if __name__ == '__main__':
    data = [1,2,3]
    queue = []
    for d in data:
        queue.append(d)
    print(reverseQueue(queue))
    
    