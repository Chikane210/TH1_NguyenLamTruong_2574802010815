# Bài 12. Tìm điểm bắt đầu chu trình
# Khi danh sách có chu trình, tìm nút bắt đầu của chu trình (giai đoạn 2 của thuật toán Floyd).
# Ví dụ: trả về nút nơi vòng lặp khép lại

class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None
    def push_back(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    def detect_cycleStart(self):
        if not self.head or not self.head.next:
            return None
        slow = self.head
        fast = self.head
        cycle = False
        while fast and fast.next:
            slow = slow.next         
            fast = fast.next.next    
            if slow == fast:          
                cycle = True
                break
        if not cycle:
            return None
        fast = self.head                 
        while slow != fast:          
            slow = slow.next
            fast = fast.next
        return slow  

if __name__ == '__main__':
    linked_list = LinkedList()
    arr = [1,2,3,4,5]
    for i in [1, 2, 3, 4, 5]:
        linked_list.push_back(i)

    node_5 = linked_list.head.next.next.next.next  
    node_3 = linked_list.head.next.next            
    node_5.next = node_3                      


    cycle_start_node = linked_list.detect_cycleStart()
    if cycle_start_node:
        print(f'Danh sách có chu trình - khép lại tại nút có giá trị: {cycle_start_node.val}')
