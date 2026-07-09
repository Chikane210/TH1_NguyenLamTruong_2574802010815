# Bài 10. Xóa nút thứ k từ cuối
# Xóa nút thứ k tính từ cuối danh sách trong một lượt duyệt (hai con trỏ cách nhau k bước).
# Ví dụ: 1→2→3→4→5, k=2 → xóa 4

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
        
    def removeNode_k_fromEnd(self, k):
        node_copy = Node(0, self.head)
        fast = slow = node_copy
        for i in range(k):
            fast = fast.next
            if fast is None:  
                return False 
        while fast.next:
            fast = fast.next
            slow = slow.next
        slow.next = slow.next.next
        self.head = node_copy.next
        return True    
        
    def print_list(self):
        val = []
        current = self.head
        while current:
            val.append(str(current.val))
            current = current.next
        print("->".join(val) + "->null")
        
if __name__ == '__main__':
    linked_list = LinkedList()
    arr = [1, 2, 3, 4, 5]
    k = 2
    for i in arr:
        linked_list.push_back(i)      
    linked_list.print_list()
    
    linked_list.removeNode_k_fromEnd(k)
    print(f'Xóa nút thứ k = {k} tính từ cuối danh sách')
    linked_list.print_list()
