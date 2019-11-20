"""
The Empathy Engine - Orchestrates conversation flow.

Flow: greet -> listen -> validate -> detail -> confirm -> complete
"""

from empathy.emotions import detect_emotion
from empathy.responses import get_validation, get_followup_question
from empathy.report import BarrierReport

# Validation timeout in seconds
VALIDATION_TIMEOUT = 10

STATE_LISTENING = 'listening'
STATE_VALIDATING = 'validating'
STATE_DETAILING = 'detailing'
STATE_CONFIRMING = 'confirming'
STATE_COMPLETE = 'complete'

class EmpathyEngine:
    def __init__(self, mode='template', dialogpt=None):
        self.mode = mode
        self.dialogpt = dialogpt
        self.dialogpt_history = None
        self.state = STATE_LISTENING
        self.barrier_type = None
        self.emotion = None
        self.location = None
        self.description = None
        self.report = None

    def start(self, barrier_type=None):
        self.barrier_type = barrier_type
        if barrier_type:
            return 'I see you found a {}. Tell me what is going on.'.format(
                barrier_type.replace('_', ' ')
            )
        return 'Hi there. I am here to help report accessibility barriers. What did you find?'

    def respond(self, user_input):
        if self.state == STATE_LISTENING:
            self.emotion, _ = detect_emotion(user_input)
            self.description = user_input
            self.state = STATE_VALIDATING
            validation = get_validation(self.emotion)
            followup = get_followup_question(self.barrier_type or 'broken_sidewalk')
            return '{} {}'.format(validation, followup)
        elif self.state == STATE_VALIDATING:
            self.description = '{} {}'.format(self.description or '', user_input).strip()
            self.state = STATE_DETAILING
            return 'Where exactly is this? A street name or intersection helps.'
        elif self.state == STATE_DETAILING:
            self.location = user_input
            self.report = BarrierReport(
                barrier_type=self.barrier_type or 'broken_sidewalk',
                location=self.location,
                description=self.description,
                emotion=self.emotion,
            )
            self.state = STATE_CONFIRMING
            return 'Got it. I am logging this report. Anything else to add?'
        elif self.state == STATE_CONFIRMING:
            self.state = STATE_COMPLETE
            return 'Your report has been logged. Communities that document problems get them fixed faster.'
        return 'Conversation complete.'

    def is_complete(self):
        return self.state == STATE_COMPLETE

    def get_report(self):
        return self.report
