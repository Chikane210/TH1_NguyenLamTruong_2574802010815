# Bài 7. Tìm nút giữa
# Tìm nút giữa của danh sách dùng kỹ thuật con trỏ nhanh/chậm (slow/fast) trong một lượt.
# Ví dụ: 1→2→3→4→5 → nút giữa = 3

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
        
    def findMiddle(self):
        slow = fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        if slow:
            return slow.val
        else:
            return None
        
    def print_list(self):
        val = []
        current = self.head
        while current:
            val.append(str(current.val))
            current = current.next
        print("->".join(val) + "->null")
        
if __name__ == '__main__':
    linked_list = LinkedList()
    arr = [1,2,3,4,5]
    for i in arr:
        linked_list.push_back(i)
    linked_list.print_list()
    print('nut giua =',linked_list.findMiddle()) 