# Bài 2. Cài đặt bảng băm bằng dò tuyến tính
# Cài đặt bảng băm địa chỉ mở (open addressing) với linear probing: khi va chạm, thử ô kế
# tiếp.
# Ví dụ: va chạm tại idx i → thử i+1, i+2, ...

class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [None] * self.size
        self.DELETED = 'DELETED'
    def hash_function(self, key):
        return hash(key) % self.size
    def insert(self, key, value):
        index = self.hash_function(key)
        start_index = index
        first_deleted_index = None
        while self.table[index] is not None:
            if self.table[index] != self.DELETED and self.table[index][0] == key:
                self.table[index] = (key, value)
                return True
            if self.table[index] == self.DELETED and first_deleted_index is None:
                first_deleted_index = index
            index = (index + 1) % self.size
            if index == start_index:
                if first_deleted_index is not None:
                    self.table[first_deleted_index] = (key, value)
                    return True
                print('Lỗi: Bảng băm đã đầy')
                return False
        insert_idx = first_deleted_index if first_deleted_index is not None else index
        self.table[insert_idx] = (key, value)
        return True
    def search(self, key):
        index = self.hash_function(key)
        start_index = index
        while self.table[index] != None:
            if self.table[index] != self.DELETED and self.table[index][0] == key:
                return self.table[index][1]
            index = (index + 1) % self.size
            if index == start_index:
                break
        return None
    def delete(self, key):
        index = self.hash_function(key)
        start_index = index
        while self.table[index] != None:
            if self.table[index] != self.DELETED and self.table[index][0] == key:
                self.table[index] = self.DELETED
                return True
            index = (index + 1) % self.size
            if index == start_index:
                break
        print(f'Không tìm thấy khóa {key} để xóa.')
        return False
    def display(self):
        for i in range(self.size):
            if self.table[i] == None:
                print(f'Slot {i}: Trống')
            elif self.table[i] == self.DELETED:
                print(f'Slot {i}: DELETED')
            else:
                print(f'Slot {i}: {self.table[i][0]} -> {self.table[i][1]}')

if __name__ == '__main__':
    hash_table = HashTable(size=5)

    hash_table.insert('Anh', 20)     
    hash_table.insert('Bình', 21) 
    hash_table.insert('Chi', 22)
    hash_table.display()

    print(f'Tìm Bình: {hash_table.search('Bình')}')
    print(f'Tìm Đông: {hash_table.search('Đông')}')

    print('Xóa phần tử Bình:')
    hash_table.delete('Bình')
    hash_table.display()

    print(f'Tìm Chi: {hash_table.search('Chi')}')
    hash_table.insert('Duy', 25)
    hash_table.display()