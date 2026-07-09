# Bài 3. Chèn / xóa ở vị trí bất kỳ
# Chèn hoặc xóa phần tử tại chỉ số i bằng cách dịch chuyển các phần tử phía sau. Phân tích
# chi phí O(n).
# Ví dụ: [1,2,4] chèn 3 tại idx 2 → [1,2,3,4]

def insertionElements(arr,element,i):
    arr.append('')
    n = len(arr)-1
    j = n-1
    while j >= i:
        arr[j+1] = arr[j]
        j -=1
    arr[i] = element
    return arr
    
def deleteElements(arr,i):
    n = len(arr) - 1
    while i < n:
        arr[i] = arr[i+1]
        i +=1
    return arr.pop()

if __name__ == '__main__':  
    arr = [1,2,4]
    element = 3
    index = 2
    insertionElements(arr,element,index)
    print(f'Chen {element} tai chi so {index}: {arr}')
    deleteElements(arr,index)
    print(f'Xoa phan tu o chi so {index}: {arr}')
    