# Bài 11. Phần tử lớn hơn kế tiếp (Next Greater Element)
# Với mỗi phần tử, tìm phần tử lớn hơn đầu tiên ở bên phải, dùng ngăn xếp đơn điệu trong
# O(n).
# Ví dụ: a = [2,1,3] → [3,3,-1]

def push (stack, data):
    stack.append(data)

def pop(stack):
    return stack.pop()

def nextGreaterElement(arr):
    stack = []
    res = [-1] * len(arr)
    for i in range(len(arr)):
        while stack and arr[i] > arr[stack[-1]]:
            pos = pop(stack)
            res[pos] = arr[i]
        push(stack,i)      
    return res

if __name__ == '__main__':
    while True:
        try:
            arr = [int(x) for x in input().split()]
            if len(arr) > 0:
                print(nextGreaterElement(arr))
                break
            print('mang rong')
        except ValueError:
            print('nhap so nguyen')
            
        
        
        
    
    