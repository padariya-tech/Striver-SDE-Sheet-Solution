class Node:
    def __init__(self, data, next=None, random=None):
        self.data = data
        self.next = next
        self.random = random


class Solution:

    # Approach 1: HashMap (original -> copy)
    # TC: O(N)  SC: O(N)
    def cloneWithMap(self, head):

        mp = {None: None}

        # pass 1: create copy of every node
        temp = head
        while temp:
            mp[temp] = Node(temp.data)
            temp = temp.next

        # pass 2: connect next and random of copies
        temp = head
        while temp:
            mp[temp].next = mp[temp.next]
            mp[temp].random = mp[temp.random]
            temp = temp.next

        return mp[head]

    # Approach 2: Interleaving (optimal)
    # TC: O(N)  SC: O(1) extra (excluding the cloned list)
    def cloneLinkedList(self, head):

        if head is None:
            return None

        # step 1: insert copy after every node
        # A -> A' -> B -> B' -> C -> C'
        temp = head
        while temp:
            copy = Node(temp.data)
            copy.next = temp.next
            temp.next = copy
            temp = copy.next

        # step 2: set random of copies
        # copy of X.random is X.random.next
        temp = head
        while temp:
            if temp.random:
                temp.next.random = temp.random.next
            temp = temp.next.next

        # step 3: separate copy list and restore original list
        dummy = Node(-1)
        res = dummy
        temp = head
        while temp:
            res.next = temp.next
            res = res.next

            temp.next = temp.next.next
            temp = temp.next

        return dummy.next


def printList(head):
    while head:
        r = head.random.data if head.random else None
        print(f"({head.data}, random={r})", end=" ")
        head = head.next
    print()


if __name__ == "__main__":

    # 7 -> 13 -> 11 -> 10 -> 1
    n1, n2, n3, n4, n5 = Node(7), Node(13), Node(11), Node(10), Node(1)
    n1.next, n2.next, n3.next, n4.next = n2, n3, n4, n5

    n1.random = None
    n2.random = n1
    n3.random = n5
    n4.random = n3
    n5.random = n1

    sol = Solution()

    print("Original:")
    printList(n1)

    cloned = sol.cloneLinkedList(n1)
    print("Cloned (interleaving):")
    printList(cloned)

    cloned2 = sol.cloneWithMap(n1)
    print("Cloned (hashmap):")
    printList(cloned2)
