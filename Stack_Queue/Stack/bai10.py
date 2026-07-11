# Bài 10. Cài đặt ngăn xếp bằng hai hàng đợi
# Dùng hai hàng đợi để mô phỏng một ngăn xếp. Phân tích chi phí của push và pop.
# Ví dụ: push O(1), pop O(n) (hoặc ngược lại)

def push(queue1, data):
    queue1.append(data)

def pop(queue2,queue1):
    while len(queue1) > 1:
        queue2.append(queue1.pop(0))
    return queue2

if __name__ == '__main__':
    data_list = ['data science', 'data analytics', 'data structures and algorithms', 'big data', 'learning data analytics']
    queue1 = []
    queue2 = []
    for d in data_list:
        push(queue1, d)
    print(queue1)
    print(pop(queue2, queue1))
    


        