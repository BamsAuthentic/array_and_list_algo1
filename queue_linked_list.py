class Node:
    """Nœud d'une liste simplement chaînée."""
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedListQueue:
    """File d'attente basée sur une liste simplement chaînée (taille dynamique)."""

    def __init__(self):
        self.head = None   # front (premier élément)
        self.tail = None   # rear  (dernier élément)
        self._size = 0

    def enqueue(self, element):
        """Ajoute un élément à la fin de la file."""
        new_node = Node(element)
        if self.tail is not None:
            self.tail.next = new_node
        self.tail = new_node
        if self.head is None:
            self.head = new_node
        self._size += 1

    def dequeue(self):
        """Supprime et retourne le premier élément."""
        if self.isEmpty():
            raise IndexError("File d'attente vide : impossible de retirer un élément.")
        element = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return element

    def peek(self):
        """Retourne le premier élément sans le supprimer."""
        if self.isEmpty():
            raise IndexError("File d'attente vide : aucun élément à consulter.")
        return self.head.data

    def isEmpty(self):
        """Retourne True si la file est vide."""
        return self.head is None

    def __str__(self):
        if self.isEmpty():
            return "LinkedListQueue: []"
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        return f"LinkedListQueue: [{' <- '.join(elements)}] (front à gauche)"


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=== Test LinkedListQueue ===\n")
    q = LinkedListQueue()

    print("File vide ?", q.isEmpty())          # True

    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")
    print(q)                                   # [A <- B <- C]
    print("peek()   :", q.peek())             # A
    print("dequeue():", q.dequeue())          # A
    print(q)                                  # [B <- C]

    q.enqueue("D")
    print(q)

    # Cas limite : retirer jusqu'à vide
    while not q.isEmpty():
        print("dequeue():", q.dequeue())

    # Cas limite : retirer d'une file vide
    try:
        q.dequeue()
    except IndexError as e:
        print("IndexError :", e)

    # Cas limite : peek sur file vide
    try:
        q.peek()
    except IndexError as e:
        print("IndexError :", e)
