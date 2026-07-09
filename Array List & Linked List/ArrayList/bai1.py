# Bài 1. Cài đặt Array List cơ bản
# Cài đặt danh sách mảng động với add, get, set, size. Truy cập phần tử theo chỉ số trong
# O(1).
# Ví dụ: add 1,2,3 ; get(1) → 2

class ArrayList():
    def __init__(self):
        self.arr = []
    def add(self,element):
        self.arr.append(element)
        return self.arr
    def get(self, index):
        return self.arr[index]
    def set_(self,index,element):
        self.arr[index] = element
        return self.arr
    def size(self):
        return len(self.arr)
    
if __name__ == '__main__':
    array_list = ArrayList()
    data = '1,2,3'
    for d in data.split(','): 
        add = array_list.add(int(d))
    print(f'add:{add}')
    get_elements = array_list.get(1)
    print(f'get: {get_elements}')
    set_element = array_list.set_(2,5)
    print(f'set(2,5,arr): {set_element}')
    size = array_list.size()
    print(f'size: {size}')
 