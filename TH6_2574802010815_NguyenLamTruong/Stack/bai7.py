# Bài 7. Min Stack — getMin O(1)
# Thiết kế ngăn xếp hỗ trợ thêm thao tác getMin() trả về phần tử nhỏ nhất trong O(1).
# Ví dụ: push 5,3,7 → getMin = 3

def getMin(stack,min_stack,data):
    stack.append(data)
    if len(min_stack) == 0:
        min_stack.append(data)
    else:
        if data < min_stack[-1]:
            min_stack.append(data)
    return min_stack[-1]

if __name__ == '__main__':
    stack = []
    min_stack = []
    data = '5,3,7'
    for i in data.split(','):
        min_val = getMin(stack,min_stack,int(i))
    print(f'push {data} -> getMin = {min_val}')