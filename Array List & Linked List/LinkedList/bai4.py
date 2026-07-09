# Bài 4. Chèn sau một nút cho trước
# Chèn một nút mới ngay sau một nút đã cho (hoặc sau vị trí thứ k).
# Ví dụ: 1→3→null, chèn 2 sau nút 1 → 1→2→3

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
    
    def insert_afterValue(self, after_value, new_value):
        current = self.head
        while current:
            if current.val == after_value:
                current.next = Node(new_value, current.next)
                return True
            current = current.next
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
    linked_list.push_back(3)
    linked_list.print_list() 
    
    linked_list.insert_afterValue(1, 2)
    linked_list.print_list()
