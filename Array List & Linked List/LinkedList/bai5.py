# Bài 5. Xóa nút theo giá trị
# Xóa nút đầu tiên có giá trị bằng x (xử lý cả trường hợp xóa nút đầu).
# Ví dụ: 1→2→3→2, xóa 2 → 1→3→2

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
        
    def deleteValue(self, x):
        if self.head is None:
            return False
        if self.head.val == x:
            self.head = self.head.next
            return True
        previous, current = self.head, self.head.next
        while current:
            if current.val == x:
                previous.next = current.next
                return True
            previous, current = current, current.next
        return False
        
    def print_list(self):
        val = []
        current = self.head
        while current:
            val.append(str(current.val))
            current = current.next
        print("->".join(val) + "->null")

if __name__ == '__main__':
    linked_list = LinkedList()
    linked_list.push_back(1)
    linked_list.push_back(2)
    linked_list.push_back(3)
    linked_list.push_back(2)
    linked_list.print_list()

    linked_list.deleteValue(2)
    linked_list.print_list()  
