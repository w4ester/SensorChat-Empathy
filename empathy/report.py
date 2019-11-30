"""
Report Extraction

After an empathy conversation is complete, extract
the structured civic report data:
  - barrier_type (broken_sidewalk, blocked_ramp, clear_path)
  - location (text description or GPS coordinates)
  - description (what the user said about the barrier)
  - emotion (how the user felt about it)
  - timestamp

The conversation validates the person's experience.
The report turns that experience into actionable data
for the city to work with.
"""

import time
import json


class BarrierReport:
    """Structured report extracted from a conversation."""

    def __init__(self, barrier_type, location, description, emotion):
        self.barrier_type = barrier_type
        self.location = location
        self.description = description
        self.emotion = emotion
        self.timestamp = time.time()
        self.conversation_log = []

    def add_exchange(self, speaker, text):
        """Log a conversation exchange."""
        self.conversation_log.append({
            'speaker': speaker,
            'text': text,
            'time': time.time(),
        })

    def to_dict(self):
        """Convert to dictionary for storage."""
        return {
            'barrier_type': self.barrier_type,
            'location': self.location,
            'description': self.description,
            'emotion': self.emotion,
            'timestamp': self.timestamp,
            'conversation_log': self.conversation_log,
        }

    def to_json(self):
        """Convert to JSON string."""
        return json.dumps(self.to_dict(), indent=2)

    def summary(self):
        """One-line summary for dashboards."""
        return "[{}] {} at {} ({})".format(
            self.barrier_type,
            self.description[:50],
            self.location,
            self.emotion
        )

    def __repr__(self):
        return "BarrierReport({}, {})".format(
            self.barrier_type, self.location
        )
