class ListNode:
    def __init__(self, val, next_node=None):
        self.val = val
        self.next = next_node

class LinkedList:
    
    def __init__(self):
        # dummy value (makes removing a node from the beginning
        # of list easier at the start)
        # tail = head when just starting out
        self.head = ListNode(-1)
        self.tail = self.head
    
    def get(self, index: int) -> int:
        # must be self.head.next, since the very first value
        # is a dummy value, and it would be redundant to check
        # if that is the value we are looking for (it never will be)
        curr = self.head.next
        i = 0

        # curr is a pointer, so while curr pointer is non-null...
        while curr:
            if i == index:
                return curr.val
            i += 1
            curr = curr.next
        return -1   # index is out of bounds or list is empty

    def insertHead(self, val: int) -> None:
        new_node = ListNode(val)
        new_node.next = self.head.next
        self.head.next = new_node

        # -1 50 90 100 none

        # if list was empty before insertion
        # (if new_node.next = None)
        if not new_node.next:
            self.tail = new_node

    def insertTail(self, val: int) -> None:
        # new value is current tail.next
        # now make current tail.next the new tail
        self.tail.next = ListNode(val)
        self.tail = self.tail.next

    def remove(self, index: int) -> bool:
        i = 0
        curr = self.head

        # while i < index and curr is not null
        while i < index and curr:
            # this will end up with curr pointing to the node
            # before the target node
            i +=1
            curr = curr.next

        # remove the node ahead of curr
        # if curr and curr.next not null
        if curr and curr.next:
            # curr.next is the target node
            if curr.next == self.tail:
                # if target node is the tail, make the curr the tail
                self.tail = curr
            # now make target node equal to what comes after
            curr.next = curr.next.next
            return True
        return False

    def getValues(self) -> List[int]:
        curr = self.head.next
        result = []
        while curr:
            result.append(curr.val)
            curr = curr.next
        return result
