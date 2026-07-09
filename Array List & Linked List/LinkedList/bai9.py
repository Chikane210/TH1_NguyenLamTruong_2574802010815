# Bài 9. Trộn hai danh sách đã sắp xếp
# Trộn hai danh sách liên kết đã sắp xếp thành một danh sách sắp xếp (nối lại các nút, không
# tạo nút mới).
# Ví dụ: 1→3→5 và 2→4 → 1→2→3→4→5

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
  
    def merge(self, other_list):
        l1 = self.head
        l2 = other_list.head    
        node_copy = Node(0) 
        tail = node_copy
        while l1 and l2:
            if l1.val <= l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next  
        if l1:
            tail.next = l1    
        else:
            tail.next = l2
        self.head = node_copy.next
        
    def print_list(self):
        val = []
        current = self.head
        while current:
            val.append(str(current.val))
            current = current.next
        print("->".join(val) + "->null")

if __name__ == '__main__':
    list1 = LinkedList()
    arr1 = [1,3,5]
    for i in arr1:
        list1.push_back(i)
    print('arr1:', end=" ")
    list1.print_list()
     
    list2 = LinkedList()
    arr2 = [2,4]
    for i in arr2:
        list2.push_back(i)
    print('arr2:', end='') 
    list2.print_list()
    
    list1.merge(list2)
    list1.print_list()