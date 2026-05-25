class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __str__(self):
        return " -> ".join(str(x) for x in self.to_list())


# ── Reverse ───────────────────────────────────────────────────────────────────

def reverse(ll: LinkedList) -> LinkedList:
    prev = None
    current = ll.head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    ll.head = prev
    return ll


# ── Insertion Sort ────────────────────────────────────────────────────────────

def insertion_sort(ll: LinkedList) -> LinkedList:
    sorted_head = None
    current = ll.head

    while current:
        next_node = current.next
        # Insert current node into the sorted part
        if sorted_head is None or current.data <= sorted_head.data:
            current.next = sorted_head
            sorted_head = current
        else:
            search = sorted_head
            while search.next and search.next.data < current.data:
                search = search.next
            current.next = search.next
            search.next = current
        current = next_node

    ll.head = sorted_head
    return ll


# ── Merge two sorted lists ────────────────────────────────────────────────────

def merge_sorted(ll1: LinkedList, ll2: LinkedList) -> LinkedList:
    merged = LinkedList()
    # Use a dummy node to simplify edge cases
    dummy = Node(0)
    tail = dummy

    a, b = ll1.head, ll2.head
    while a and b:
        if a.data <= b.data:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next

    tail.next = a if a else b

    merged.head = dummy.next
    return merged


# ── Demo ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    # Reverse
    ll = LinkedList()
    for v in [1, 2, 3, 4, 5]:
        ll.append(v)
    print(f"Original : {ll}")
    print(f"Reversed : {reverse(ll)}")

    print()

    # Insertion sort
    ll2 = LinkedList()
    for v in [4, 2, 7, 1, 9, 3]:
        ll2.append(v)
    print(f"Unsorted : {ll2}")
    print(f"Sorted   : {insertion_sort(ll2)}")

    print()

    # Merge two sorted lists
    a = LinkedList()
    for v in [1, 3, 5, 7]:
        a.append(v)
    b = LinkedList()
    for v in [2, 4, 6, 8]:
        b.append(v)
    print(f"List A   : {a}")
    print(f"List B   : {b}")
    print(f"Merged   : {merge_sorted(a, b)}")
