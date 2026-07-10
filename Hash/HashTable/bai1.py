# Bài 1. Cài đặt bảng băm bằng chaining
# Cài đặt bảng băm với danh sách liên kết tại mỗi bucket (separate chaining), hỗ trợ put,
# get, remove.
# Ví dụ: put('a',1); get('a') → 1
class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for i in range(self.size)]
    def hash_function(self, key):
        return hash(key) % self.size
    def put(self, key, value):
        index = self.hash_function(key)
        bucket = self.table[index]
        for i in bucket:
            if i[0] == key:
                i[1] = value 
                return
        bucket.append([key, value])

    def get(self, key):
        index = self.hash_function(key)
        bucket = self.table[index]
        for i in bucket:
            if i[0] == key:
                return i[1] 
        return None  

    def remove(self, key):
        index = self.hash_function(key)
        bucket = self.table[index]
        for i, k in enumerate(bucket):
            if k[0] == key:
                bucket.pop(i) 
                return True
        return False
    def display(self):
        for i, bucket in enumerate(self.table):
            print(f'Bucket {i}: {bucket}')


if __name__ == '__main__':
    hash_table = HashTable(5)

    hash_table.put('a', 1)
    hash_table.put('b', 2)
    hash_table.put('c', 3)
    hash_table.put('a', 99) 

    print(f'get(a) -> {hash_table.get('a')}')  #
    print(f'get(b) -> {hash_table.get('b')}')  
    print(f'get(xyz) -> {hash_table.get('xyz')}')  
    hash_table.display()

    hash_table.remove('b')
    hash_table.display()