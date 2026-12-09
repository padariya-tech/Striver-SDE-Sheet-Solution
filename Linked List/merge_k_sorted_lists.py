import heapq


class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class Solution:

    # Approach 1: Min-Heap
    # keep head of every list in heap, always pick the smallest
    # TC: O(N * log K)  N = total nodes, K = number of lists
    # SC: O(K) for heap
    def mergeKLists(self, lists):

        heap = []

        # push head of every list
        # index i is used as tie-breaker when data is equal
        # (Node objects cannot be compared)
        for i, head in enumerate(lists):
            if head:
                heapq.heappush(heap, (head.data, i, head))

        dummy = Node(-1)
        res = dummy

        while heap:
            data, i, node = heapq.heappop(heap)

            res.next = node
            res = res.next

            if node.next:
                heapq.heappush(heap, (node.next.data, i, node.next))

        return dummy.next

    # Approach 2: Divide and Conquer (merge in pairs, like merge sort)
    # TC: O(N * log K)  SC: O(log K) recursion stack
    def mergeTwo(self, l1, l2):

        dummy = Node(-1)
        res = dummy

        while l1 and l2:
            if l1.data <= l2.data:
                res.next = l1
                l1 = l1.next
            else:
                res.next = l2
                l2 = l2.next
            res = res.next

        res.next = l1 if l1 else l2

        return dummy.next

    def mergeKListsDivide(self, lists, low, high):

        if low > high:
            return None
        if low == high:
            return lists[low]

        mid = (low + high) // 2

        left = self.mergeKListsDivide(lists, low, mid)
        right = self.mergeKListsDivide(lists, mid + 1, high)

        return self.mergeTwo(left, right)


def buildList(arr):
    dummy = Node(-1)
    temp = dummy
    for x in arr:
        temp.next = Node(x)
        temp = temp.next
    return dummy.next


def printList(head):
    while head:
        print(head.data, end=" ")
        head = head.next
    print()


if __name__ == "__main__":

    sol = Solution()

    lists = [buildList([1, 4, 5]), buildList([1, 3, 4]), buildList([2, 6])]
    print("Heap:")
    printList(sol.mergeKLists(lists))

    lists = [buildList([1, 4, 5]), buildList([1, 3, 4]), buildList([2, 6])]
    print("Divide and Conquer:")
    printList(sol.mergeKListsDivide(lists, 0, len(lists) - 1))
