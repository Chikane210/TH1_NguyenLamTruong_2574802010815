# Bài 11. Danh sách liên kết đôi
# Cài đặt doubly linked list cho phép thêm/xóa ở cả hai đầu và duyệt hai chiều (mỗi nút có con
# trỏ prev và next).
# Ví dụ: thêm đầu/cuối, duyệt xuôi và ngược
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None  

class DoubleLinkedList:
    def __init__(self):
        self.head = None  
        self.tail = None  
    def push_front(self, val):
        new_node = Node(val)
        if self.head is None: 
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
    def push_back(self, val):
        new_node = Node(val)
        if self.tail is None: 
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
    def pop_front(self):
        if self.head is None:
            print('Danh sach rong')
            return None     
        removed_val = self.head.val
        if self.head == self.tail: 
            self.head = self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None    
        return removed_val

    def pop_back(self):
        if self.tail is None:
            print('Danh sach rong')
            return None 
        removed_val = self.tail.val
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None 
        return removed_val

    def print_forward(self):
        val = []
        current = self.head
        while current:
            val.append(str(current.val))
            current = current.next
        print("<->".join(val) + "->null" )

    def print_backward(self):
        val = []
        current = self.tail
        while current:
            val.append(str(current.val))
            current = current.prev
        print(" <-> ".join(val) + "->null")

if __name__ == '__main__':
    double_linked_list = DoubleLinkedList()

    double_linked_list.push_back(10)
    double_linked_list.push_back(20)
    
    double_linked_list.push_front(5)
    double_linked_list.push_front(1)
    
    double_linked_list.print_forward()
    double_linked_list.print_backward()

    val_front = double_linked_list.pop_front()
    print(f'Xoa dau:')
    double_linked_list.print_forward()

    val_back = double_linked_list.pop_back()
    print(f'Xoa cuoi:')
    double_linked_list.print_forward()