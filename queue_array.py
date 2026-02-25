class ArrayQueue:
    """File d'attente basée sur un tableau de taille fixe (circulaire)."""

    def __init__(self, capacity=10):
        self.capacity = capacity
        self.data = [None] * capacity
        self.front = 0
        self.size = 0

    def enqueue(self, element):
        """Ajoute un élément à la fin de la file."""
        if self.size == self.capacity:
            raise OverflowError("File d'attente pleine : impossible d'ajouter l'élément.")
        rear = (self.front + self.size) % self.capacity
        self.data[rear] = element
        self.size += 1

    def dequeue(self):
        """Supprime et retourne le premier élément."""
        if self.isEmpty():
            raise IndexError("File d'attente vide : impossible de retirer un élément.")
        element = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return element

    def peek(self):
        """Retourne le premier élément sans le supprimer."""
        if self.isEmpty():
            raise IndexError("File d'attente vide : aucun élément à consulter.")
        return self.data[self.front]

    def isEmpty(self):
        """Retourne True si la file est vide."""
        return self.size == 0

    def __str__(self):
        if self.isEmpty():
            return "ArrayQueue: []"
        elements = []
        for i in range(self.size):
            elements.append(str(self.data[(self.front + i) % self.capacity]))
        return f"ArrayQueue: [{' <- '.join(elements)}] (front à gauche)"


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=== Test ArrayQueue ===\n")
    q = ArrayQueue(capacity=5)

    print("File vide ?", q.isEmpty())          # True

    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    print(q)                                    # [10 <- 20 <- 30]
    print("peek()   :", q.peek())              # 10
    print("dequeue():", q.dequeue())           # 10
    print(q)                                   # [20 <- 30]

    q.enqueue(40)
    q.enqueue(50)
    q.enqueue(60)
    print(q)

    # Cas limite : file pleine
    try:
        q.enqueue(70)
    except OverflowError as e:
        print("OverflowError :", e)

    # Vider la file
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
