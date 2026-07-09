# Bài 8. Phát hiện chu trình
# Kiểm tra danh sách có chu trình (vòng lặp) hay không bằng thuật toán Floyd (rùa và thỏ).
# Ví dụ: có nút cuối trỏ về giữa → có chu trình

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
        
    def Cycle(self):
        slow = fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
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
    arr = [1,2,3,4]
    for i in arr:
        linked_list.push_back(i)
    print('Chun trinh truoc khi noi vong', linked_list.Cycle())  
    
    current = linked_list.head
    second_node = linked_list.head.next
    while current.next:
        current = current.next
    current.next = second_node
    print('Chu trinh sau khi noi vong:', linked_list.Cycle()) 