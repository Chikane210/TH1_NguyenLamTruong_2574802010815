# Bài 13. Sắp xếp danh sách liên kết
# Sắp xếp một danh sách liên kết trong O(n log n) bằng merge sort (tách đôi bằng slow/fast,
# trộn đệ quy).
# Ví dụ: 3→1→2→null → 1→2→3→null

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
        
    def merge(l1, l2):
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
        return node_copy.next
    def findMid(head):
        if not head:
            return head
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        return slow
    def mergeSort(self, head):
        if not head or not head.next:
            return head
        mid = LinkedList.findMid(head)
        half2 = mid.next
        mid.next = None 
        left = self.mergeSort(head)
        right = self.mergeSort(half2)
        return LinkedList.merge(left, right)
    def sort(self):
        self.head = self.mergeSort(self.head)

    def print_list(self):
        val = []
        current = self.head
        while current:
            val.append(str(current.val))
            current = current.next
        print("->".join(val) + "->null")
        
if __name__ == '__main__':
    linked_list = LinkedList()
    arr = [3, 1, 4, 2, 5]
    for i in arr:
        linked_list.push_back(i)
        
    print('Truoc khi sap xep: ', end='')
    linked_list.print_list()
    linked_list.sort()  
    print('Sau khi sap xep: ', end='')
    linked_list.print_list()