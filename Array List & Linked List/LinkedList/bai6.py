# Bài 6. Đảo ngược danh sách liên kết
# Đảo ngược một danh sách liên kết đơn bằng cả hai cách: lặp (ba con trỏ) và đệ quy.
# Ví dụ: 1→2→3→null → 3→2→1→null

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
        
    def reverseIterative(self):
        previous = None
        current = self.head
        while current:
            next_node = current.next  
            current.next = previous       
            previous = current           
            current = next_node         
        self.head = previous

    def reverseRecursive(self):
        def helper(node):
            if node is None or node.next is None:
                return node
            new_head = helper(node.next)  # đảo ngược phần còn lại trước
            node.next.next = node          # nút kế tiếp trỏ ngược lại về node
            node.next = None                # cắt liên kết cũ của node
            return new_head
        self.head = helper(self.head)
        
    def print_list(self):
        val = []
        current = self.head
        while current:
            val.append(str(current.val))
            current = current.next
        print("->".join(val) + "->null")

if __name__ == '__main__':
    arr = [1, 2, 3]
    print('Su dung vong lap')
    linked_list_loop = LinkedList()
    for i in arr:
        linked_list_loop.push_back(i)
    linked_list_loop.print_list()
    
    linked_list_loop.reverseIterative()
    linked_list_loop.print_list() 
    
    print('Su dung de quy')
    linked_list_dq = LinkedList()
    for i in arr:
        linked_list_dq.push_back(i)
    linked_list_dq.print_list()
    linked_list_dq.reverseRecursive()
    linked_list_dq.print_list() 