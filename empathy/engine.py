"""
The Empathy Engine - Orchestrates empathy conversations.

The flow:
  1. Barrier detected
  2. Greet user
  3. Detect emotion
  4. Validate emotion BEFORE collecting details
  5. Collect location and description
  6. Log report
"""

from empathy.emotions import detect_emotion
from empathy.responses import get_validation

STATE_LISTENING = 'listening'
STATE_VALIDATING = 'validating'
STATE_DETAILING = 'detailing'
STATE_COMPLETE = 'complete'

class EmpathyEngine:
    def __init__(self):
        self.state = STATE_LISTENING
        self.barrier_type = None
        self.emotion = None
        self.location = None
        self.description = None

    def start(self, barrier_type=None):
        self.barrier_type = barrier_type
        if barrier_type:
            return "I see you found a {}. Tell me what is going on.".format(
                barrier_type.replace('_', ' ')
            )
        return "Hi there. What accessibility issue did you find?"

    def respond(self, user_input):
        if self.state == STATE_LISTENING:
            self.emotion, _ = detect_emotion(user_input)
            self.description = user_input
            self.state = STATE_VALIDATING
            return "{} Where exactly is this?".format(get_validation(self.emotion))
        elif self.state == STATE_VALIDATING:
            self.location = user_input
            self.state = STATE_COMPLETE
            return "Got it. Report logged. Thank you."
        return "Conversation complete."

    def is_complete(self):
        return self.state == STATE_COMPLETE
