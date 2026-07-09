# Bài 2. Tính độ dài / duyệt
# Duyệt danh sách và đếm số nút; in giá trị các nút theo thứ tự.
# Ví dụ: 1→2→3→null → độ dài 3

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
                
    def length(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count
        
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
    
    linked_list.print_list() 
    print(linked_list.length())