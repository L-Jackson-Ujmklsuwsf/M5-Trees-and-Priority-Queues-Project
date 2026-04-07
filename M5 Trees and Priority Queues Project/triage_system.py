import heapq

class TriageSystem:
    """
    Triage System using a priority queue (heapq).

    Patients are prioritized by:
    1. Higher severity first
    2. Earlier arrival first (FIFO for ties)
    """

    # Class-level arrival counter (shared across all instances)
    _arrival_counter = 0

    def __init__(self):
        """Create an empty triage system"""
        self._queue = []  # private priority queue

    # Static Method
    @staticmethod
    def NextArrivalOrder():
        """
        Returns the next arrival order and increments the counter
        """
        order = TriageSystem._arrival_counter
        TriageSystem._arrival_counter += 1
        return order

    # Core Operations
    def AddPatient(self, name, severity):
        """
        Add a patient to the triage system

        :param name: patient name (string)
        :param severity: integer from 1 to 5
        """
        if not name or not isinstance(name, str):
            raise ValueError("Invalid name: must be a non-empty string")

        if not isinstance(severity, int) or not (1 <= severity <= 5):
            raise ValueError("Invalid severity: must be an integer between 1 and 5")

        arrival = TriageSystem.NextArrivalOrder()

        # Use negative severity because heapq is a min-heap
        heapq.heappush(self._queue, (-severity, arrival, name))

    def ProcessNext(self):
        """
        Remove and return highest priority patient
        :return: (name, severity) or None
        """
        if self.IsEmpty():
            return None

        severity, arrival, name = heapq.heappop(self._queue)
        return (name, -severity)

    def PeekNext(self):
        """
        Return next patient without removing
        :return: (name, severity) or None
        """
        if self.IsEmpty():
            return None

        severity, arrival, name = self._queue[0]
        return (name, -severity)

    def IsEmpty(self):
        """Return True if no patients"""
        return len(self._queue) == 0

    def Size(self):
        """Return number of patients"""
        return len(self._queue)

    def Clear(self):
        """Remove all patients"""
        self._queue.clear()


        from triage_system import TriageSystem
