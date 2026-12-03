class ListNode:
    def __init__(self,val):
        self.prev = None
        self.val = val
        self.next = None
class MyLinkedList:

    def __init__(self):
        self.head = ListNode(0)
        self.tail = ListNode(0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0
    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1

        node = self.head.next

        for _ in range(index):
            node = node.next
        return node.val

    def addAtHead(self, val: int) -> None:
        node = ListNode(val)
        
        node.prev = self.head
        node.next = self.head.next

        self.head.next.prev = node
        self.head.next = node
        self.size += 1

    def addAtTail(self, val: int) -> None:
        node = ListNode(val)
        
        prev = self.tail.prev

        node.next= self.tail
        node.prev = prev

        prev.next = node
        self.tail.prev = node
        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return
        node = ListNode(val)
        prev = self.head
        tmpIndex = 0
        
        while tmpIndex != index:
            prev = prev.next
            tmpIndex+=1
        
        next = prev.next

        node.prev = prev
        node.next = next

        prev.next = node
        next.prev = node
        
        self.size+=1

    def deleteAtIndex(self, index: int) -> None:
        
        if index < 0 or index >= self.size:
            return
        
        node = self.head.next
        tmpIndex = 0
        while tmpIndex != index:
            node = node.next
            tmpIndex+=1
        
        prev = node.prev
        next = node.next

        prev.next = node.next
        next.prev = node.prev
        self.size = self.size-1
# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)