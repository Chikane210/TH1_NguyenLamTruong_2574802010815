# Bài 5. Duyệt và đếm phần tử
# Đếm số phần tử hiện có và in chúng theo thứ tự LIFO mà không làm mất ngăn xếp (dùng
# ngăn xếp phụ để khôi phục).
# Ví dụ: stack [1,2,3] → in 3,2,1 và giữ nguyên

def pop(stack):
    p = stack.pop()
    return p

def count_element(stack):
    copy_stack = stack.copy()
    result = []
    for i in range(len(stack)):
        result.append(pop(copy_stack))
    return result

if __name__ == '__main__':
    stack = [1,2,3]
    print(count_element(stack))