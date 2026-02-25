"""
main.py – Launch the tests of the 4 data structures.
"""

from queue_array            import ArrayQueue
from queue_linked_list      import LinkedListQueue
from priority_queue_heap    import MinHeapPriorityQueue
from priority_queue_sorted_array import SortedArrayPriorityQueue


def separator(title):
    print("\n" + "=" * 55)
    print(f"  {title}")
    print("=" * 55)


# ── 1. ArrayQueue ──────────────────────────────────────────────────────────────
separator("1. Queue — Table (fixed size)")
aq = ArrayQueue(capacity=4)
aq.enqueue(10); aq.enqueue(20); aq.enqueue(30)
print(aq)
print("peek()   →", aq.peek())
print("dequeue()→", aq.dequeue())
print(aq)
aq.enqueue(40); aq.enqueue(50)
try:
    aq.enqueue(99)
except OverflowError as e:
    print("OverflowError :", e)


# ── 2. LinkedListQueue ────────────────────────────────────────────────────────
separator("2. Queue — Linked list (dynamic size)")
lq = LinkedListQueue()
lq.enqueue("A"); lq.enqueue("B"); lq.enqueue("C")
print(lq)
print("peek()   →", lq.peek())
print("dequeue()→", lq.dequeue())
print(lq)
lq.enqueue("D"); lq.enqueue("E")
print(lq)


# ── 3. MinHeapPriorityQueue ───────────────────────────────────────────────────
separator("3. Priority queue — Minimum pile")
hp = MinHeapPriorityQueue()
for prio, task in [(4,"D"),(2,"B"),(5,"E"),(1,"A"),(3,"C")]:
    hp.insert((prio, task))
print(hp)
print("peekMin() →", hp.peekMin())
print("Extraction :")
while not hp.isEmpty():
    print("  ", hp.extractMin())


# ── 4. SortedArrayPriorityQueue ───────────────────────────────────────────────
separator("4. Priority queue — Ordered table")
sp = SortedArrayPriorityQueue()
for prio, task in [(4,"D"),(2,"B"),(5,"E"),(1,"A"),(3,"C")]:
    sp.insert((prio, task))
print(sp)
print("peekMin() →", sp.peekMin())
print("Extraction :")
while not sp.isEmpty():
    print("  ", sp.extractMin())


print("\n All tests completed successfully.")
