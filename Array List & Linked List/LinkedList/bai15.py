# Bài 15. LRU Cache
# Thiết kế LRU Cache dung lượng cố định với get và put đều O(1), dùng doubly linked list +
# bảng băm.
# Ví dụ: cache cap=2, truy cập đẩy phần tử mới nhất lên đầu

class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity=0):
        self.capacity = capacity
        self.cache = {}  
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def add_to_head(self, node: Node):
        node.next = self.head.next
        node.prev = self.head   
        self.head.next.prev = node
        self.head.next = node
    def removeNode(self, node: Node):
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def move_to_head(self, node: Node):
        self.removeNode(node)
        self.add_to_head(node)
    def popTail(self) -> Node:
        res = self.tail.prev
        self.removeNode(res)
        return res
    def get(self, key=0):
        if key in self.cache:
            node = self.cache[key]
            self.move_to_head(node)  
            return node.val
        return -1

    def put(self, key=0, value=0):
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.move_to_head(node)
        else:
            new_node = Node(key, value)
            self.cache[key] = new_node
            self.add_to_head(new_node)

            if len(self.cache) > self.capacity:
                tail_node = self.popTail()
                del self.cache[tail_node.key]  
if __name__ == '__main__':
    lru_cache = LRUCache(2)
    print('put (1,10)')
    lru_cache.put(1, 10)
    print('put (2,20)')
    lru_cache.put(2, 20)
    print('key = 1 ->', lru_cache.get(1))   
    print('put (3,30)')
    lru_cache.put(3, 30)   
    print('key= 2 ->',lru_cache.get(2)) 
    print('put (4,40)')
    lru_cache.put(4, 40) 
    
    print(lru_cache.get(1)) 
    print(lru_cache.get(3))   
    print(lru_cache.get(4))   