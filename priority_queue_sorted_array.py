import bisect

class SortedArrayPriorityQueue:
    """File de priorité basée sur un tableau trié.

    Chaque élément est un tuple (priorité, valeur).
    Le tableau est maintenu trié par priorité croissante.
    L'élément avec la priorité la plus faible (index 0) est extrait en premier.
    """

    def __init__(self):
        self._data = []          # liste triée par priorité (croissant)
        self._keys = []          # liste des priorités (pour bisect)

    def insert(self, element):
        """Insère un élément (priorité, valeur) en maintenant le tableau trié."""
        priority = element[0]
        index = bisect.bisect_left(self._keys, priority)
        self._keys.insert(index, priority)
        self._data.insert(index, element)

    def extractMin(self):
        """Supprime et retourne l'élément de priorité minimale (index 0)."""
        if self.isEmpty():
            raise IndexError("File prioritaire vide : impossible d'extraire.")
        self._keys.pop(0)
        return self._data.pop(0)

    def peekMin(self):
        """Retourne l'élément de priorité minimale sans le supprimer."""
        if self.isEmpty():
            raise IndexError("File prioritaire vide : aucun élément à consulter.")
        return self._data[0]

    def isEmpty(self):
        """Retourne True si la file est vide."""
        return len(self._data) == 0

    def __str__(self):
        return f"SortedArrayPQ: {self._data}"


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=== Test SortedArrayPriorityQueue ===\n")
    pq = SortedArrayPriorityQueue()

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
