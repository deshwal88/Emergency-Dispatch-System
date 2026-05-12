import time
import random

# --- 1. Incident Class ---

class Incident:
    """
    Represents an emergency incident with attributes and a calculated priority score.
    
    Priority: (Severity * 100) - Distance
    Severity: 1 (low) to 10 (high)
    Distance: Integer (miles)
    Incident ID: Unique Identification Number
    
    """
    def __init__(self, incident_id, severity, distance):
        self.id = incident_id
        self.severity = severity
        self.distance = distance
        self.priority_score = self._calculate_priority()

    def _calculate_priority(self):
        return (self.severity * 100) - self.distance

    def update_conditions(self, new_severity=None, new_distance=None):
        if new_severity is not None:
            self.severity = new_severity
        if new_distance is not None:
            self.distance = new_distance
        self.priority_score = self._calculate_priority()

    def __lt__(self, other):
        return self.priority_score < other.priority_score

    def __repr__(self):
        return (f"Incident(ID={self.id}, Score={self.priority_score:.2f}, "
                f"Severity={self.severity}, Distance={self.distance:.1f}miles)")