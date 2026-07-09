# Bài 15. Iterator và fail-fast
# Cài đặt một iterator cho array list. Mở rộng để phát hiện sửa đổi cấu trúc trong khi đang
# duyệt (fail-fast) bằng biến đếm modCount.
# Ví dụ: sửa list khi đang lặp → báo lỗi

class ArrayListIterator:
    def __init__(self, array_list):
        self.array_list = array_list
        self.index = 0
        self.expected_mod_count = array_list.mod_count
    def __iter__(self):
        return self
    def __next__(self):
        if self.array_list.mod_count != self.expected_mod_count:
            raise RuntimeError('(Fail-Fast)')
        if self.index >= len(self.array_list.data):
            raise StopIteration  
        result = self.array_list.data[self.index]
        self.index += 1
        return result

class ArrayList:
    def __init__(self):
        self.data = []
        self.mod_count = 0      
    def append(self, value):
        self.data.append(value)
        self.mod_count += 1      
    def remove(self, value):
        if value in self.data:
            self.data.remove(value)
            self.mod_count += 1  
            return True
        return False    
    def get(self, index):
        return self.data[index]
    def __iter__(self):
        return ArrayListIterator(self)

if __name__ == '__main__':
    print('Duyet thuong')
    my_list = ArrayList()
    my_list.append('Java')
    my_list.append('Python')
    my_list.append('C++')
    for item in my_list:
        print(item)
    print()
    try:
        iterator = iter(my_list)
            
        print(f'{next(iterator)}')  
        print(f'{next(iterator)}')  
            
        my_list.append("JavaScript")
        print(f"Lấy phần tử: {next(iterator)}")
    except Exception as e:
        print(f'Error {e}')
          

