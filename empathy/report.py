"""
Report Extraction - Structured barrier report from conversation.
"""

import time
import json

class BarrierReport:
    def __init__(self, barrier_type, location, description, emotion):
        self.barrier_type = barrier_type
        self.location = location
        self.description = description
        self.emotion = emotion
        self.timestamp = time.time()

    def to_dict(self):
        return {
            'barrier_type': self.barrier_type,
            'location': self.location,
            'description': self.description,
            'emotion': self.emotion,
            'timestamp': self.timestamp,
        }

    def summary(self):
        return "[{}] {} at {}".format(
            self.barrier_type, self.description[:50], self.location
        )
