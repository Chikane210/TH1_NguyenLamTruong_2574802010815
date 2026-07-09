# Bài 3. Tìm kiếm một giá trị
# Tìm xem một giá trị có trong danh sách không; trả về vị trí (chỉ số nút) nếu có.
# Ví dụ: 1→2→3, tìm 2 → vị trí 1

class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next
        
class LinkedList:
    def __init__(self):
        self.head = None
    def push_front(self, val):
        self.head = Node(val, self.head)
    def push_back(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    def search(self, target):
        index = 0
        current = self.head
        while current:
            if current.val == target:
                return index
            current = current.next
            index += 1
        return -1
    
    def print_list(self):
        val = []
        current = self.head
        while current:
            val.append(str(current.val))
            current = current.next
        print("->".join(val))

if __name__ == '__main__':
    linked_list = LinkedList()
    linked_list.push_back(1)
    linked_list.push_back(2)
    linked_list.push_back(3)

    linked_list.print_list()
    print(f'Tim 2: {linked_list.search(2)}')  
    print(f'Tim 5: {linked_list.search(5)}')  