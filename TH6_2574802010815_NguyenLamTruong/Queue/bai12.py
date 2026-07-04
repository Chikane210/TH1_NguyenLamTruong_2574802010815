# Bài 12. Bài toán Josephus
# n người đứng vòng tròn, đếm tới k thì loại một người, lặp lại. Dùng hàng đợi mô phỏng và tìm
# người sống sót cuối cùng.
# Ví dụ: n=5, k=2 → người số 3

def pop(queue):
    return queue.pop(0)

def Josephus_queue(queue, k):
    while len(queue) > 1:
        for i in range(k):
            front_person = pop(queue)
            queue.append(front_person)
        delete = pop(queue)
    return queue[0]

if __name__ == '__main__':
    queue = [x for x in range(0,5)]
    k = 2
    result = Josephus_queue(queue, k)
    print(f'Nguoi song sot cuoi cung -> ng o vi tri so {result}')
        
