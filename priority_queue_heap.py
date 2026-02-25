class MinHeapPriorityQueue:
    """File de priorité basée sur un tas min.

    Chaque élément est un tuple (priorité, valeur).
    L'élément avec la priorité la plus faible (min) est extrait en premier.
    """

    def __init__(self):
        self._heap = []   # liste interne [0-indexé]

    # ── Helpers indices ──────────────────────────────────────────────────────
    @staticmethod
    def _parent(i):   return (i - 1) // 2
    @staticmethod
    def _left(i):     return 2 * i + 1
    @staticmethod
    def _right(i):    return 2 * i + 2

    # ── Opérations principales ───────────────────────────────────────────────
    def insert(self, element):
        """Insère un élément (priorité, valeur) dans le tas."""
        self._heap.append(element)
        self._sift_up(len(self._heap) - 1)

    def extractMin(self):
        """Supprime et retourne l'élément de priorité minimale."""
        if self.isEmpty():
            raise IndexError("File prioritaire vide : impossible d'extraire.")
        # Échange racine ↔ dernier, puis supprime le dernier
        self._heap[0], self._heap[-1] = self._heap[-1], self._heap[0]
        minimum = self._heap.pop()
        if not self.isEmpty():
            self._sift_down(0)
        return minimum

    def peekMin(self):
        """Retourne l'élément de priorité minimale sans le supprimer."""
        if self.isEmpty():
            raise IndexError("File prioritaire vide : aucun élément à consulter.")
        return self._heap[0]

    def isEmpty(self):
        """Retourne True si la file est vide."""
        return len(self._heap) == 0

    # ── Rééquilibrage ─────────────────────────────────────────────────────────
    def _sift_up(self, i):
        """Fait remonter l'élément en position i pour maintenir la propriété de tas."""
        while i > 0:
            p = self._parent(i)
            if self._heap[i][0] < self._heap[p][0]:
                self._heap[i], self._heap[p] = self._heap[p], self._heap[i]
                i = p
            else:
                break

    def _sift_down(self, i):
        """Fait descendre l'élément en position i pour maintenir la propriété de tas."""
        n = len(self._heap)
        while True:
            smallest = i
            l, r = self._left(i), self._right(i)
            if l < n and self._heap[l][0] < self._heap[smallest][0]:
                smallest = l
            if r < n and self._heap[r][0] < self._heap[smallest][0]:
                smallest = r
            if smallest != i:
                self._heap[i], self._heap[smallest] = self._heap[smallest], self._heap[i]
                i = smallest
            else:
                break

    def __str__(self):
        return f"MinHeapPQ: {self._heap}"


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=== Test MinHeapPriorityQueue ===\n")
    pq = MinHeapPriorityQueue()

    print("Vide ?", pq.isEmpty())             # True

    pq.insert((5, "tâche E"))
    pq.insert((1, "tâche A"))
    pq.insert((3, "tâche C"))
    pq.insert((2, "tâche B"))
    pq.insert((4, "tâche D"))

    print(pq)
    print("peekMin() :", pq.peekMin())        # (1, 'tâche A')

    print("\nExtraction par ordre de priorité :")
    while not pq.isEmpty():
        print(" extractMin() →", pq.extractMin())

    # Cas limite : extractMin sur file vide
    try:
        pq.extractMin()
    except IndexError as e:
        print("IndexError :", e)

    # Cas limite : peekMin sur file vide
    try:
        pq.peekMin()
    except IndexError as e:
        print("IndexError :", e)
