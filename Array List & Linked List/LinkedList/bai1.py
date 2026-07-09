# Bài 1. Cài đặt danh sách liên kết đơn
# Cài đặt singly linked list với thao tác thêm đầu (pushFront), thêm cuối (pushBack) và in toàn
# bộ.
# Ví dụ: pushFront 2, pushBack 5 → 2→5→null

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
    def print_list(self):
        val = []
        current = self.head
        while current:
            val.append(str(current.val))
            current = current.next
        print("->".join(val) + "->null")

if __name__=='__main__':
    linked_list = LinkedList()
    linked_list.push_front(2)
    linked_list.push_back(5)
    linked_list.print_list()