class MaxHeapPriorityQueue:
    """
    A max-heap implementation to manage Incidents based on their priority score.
    """

    def __init__(self):
        self.heap = []
        self.mapping = {}         # incident_id → index

    # ---------- Core Methods ----------

    def is_empty(self):
        return len(self.heap) == 0

    def swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        self.mapping[self.heap[i].id] = i
        self.mapping[self.heap[j].id] = j

    # ---------- Heap Movement ----------

    def _swim_up(self, i):
        k = (i - 1) // 2
        while i > 0 and self.heap[i] > self.heap[k]:
            self.swap(i, k)
            i = k
            k = (i - 1) // 2

    def _sink_down(self, i):
        size = len(self.heap)

        while True:
            left = 2*i + 1
            right = 2*i + 2
            largest = i

            if left < size and self.heap[left] > self.heap[largest]:
                largest = left

            if right < size and self.heap[right] > self.heap[largest]:
                largest = right

            if largest != i:
                self.swap(i, largest)
                i = largest
            else:
                break

    # ---------- Insert ----------

    def insert(self, incident):
        self.heap.append(incident)
        index = len(self.heap) - 1
        self.mapping[incident.id] = index
        self._swim_up(index)

    # ---------- Extract Max ----------

    def extract_max(self):
        if self.is_empty():
            return None

        max_item = self.heap[0]
        last = self.heap.pop()

        del self.mapping[max_item.id]

        if not self.is_empty():
            self.heap[0] = last
            self.mapping[last.id] = 0
            self._sink_down(0)

        return max_item

    # ---------- Update Priority ----------

    def update_priority(self, incident_id, new_severity=None, new_distance=None):

        if incident_id not in self.mapping:
            return False

        i = self.mapping[incident_id]
        incident = self.heap[i]

        old_score = incident.priority_score
        incident.update_conditions(new_severity, new_distance)
        new_score = incident.priority_score

        if new_score > old_score:
            self._swim_up(i)
        else:
            self._sink_down(i)

        return True
