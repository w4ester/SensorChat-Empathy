"""
The Empathy Engine

Orchestrates the conversation flow between a person
reporting an accessibility barrier and the system
that logs it.

The flow:
  1. Barrier detected (from SensorChat or user text)
  2. Greet the user and ask what happened
  3. Detect emotion in their response
  4. Validate their emotion BEFORE collecting details
  5. Ask for specifics (location, description)
  6. Log the structured report
  7. Confirm and empower

The key insight: validating the emotion before asking
for details changes the entire interaction. Forms ask
for data. This asks "how does this make you feel?" first.

Two modes:
  template  - Reliable template responses (default, works on Pi)
  dialogpt  - DialoGPT generative responses (experimental, needs GPU)
"""

import time
from empathy.emotions import detect_emotion
from empathy.responses import (
    get_template_response,
    get_validation_only,
    get_followup_question,
)
from empathy.report import BarrierReport


# Conversation states
STATE_GREETING = 'greeting'
STATE_LISTENING = 'listening'
STATE_VALIDATING = 'validating'
STATE_DETAILING = 'detailing'
STATE_CONFIRMING = 'confirming'
STATE_COMPLETE = 'complete'


class EmpathyEngine:
    """Manages an empathy conversation about an accessibility barrier."""

    def __init__(self, mode='template', dialogpt=None):
        """Initialize the engine.

        Args:
            mode: 'template' for reliable responses, 'dialogpt' for generated
            dialogpt: DialoGPTWrapper instance (required if mode='dialogpt')
        """
        self.mode = mode
        self.dialogpt = dialogpt
        self.dialogpt_history = None

        # Conversation state
        self.state = STATE_GREETING
        self.barrier_type = None
        self.emotion = None
        self.emotion_confidence = 0.0
        self.location = None
        self.description = None
        self.exchange_count = 0

        # The report being built
        self.report = None

    def start(self, barrier_type=None):
        """Begin a conversation. Optionally pre-set barrier type
        from SensorChat detection."""
        self.barrier_type = barrier_type
        self.state = STATE_LISTENING

        if barrier_type:
            greeting = (
                "I see you have found a {}. "
                "Tell me what is going on."
            ).format(barrier_type.replace('_', ' '))
        else:
            greeting = (
                "Hi there. I am here to help report accessibility "
                "barriers in your community. What did you find?"
            )

        return greeting

    def respond(self, user_input):
        """Process user input and return a response.

        This is the main conversation loop. Call this
        with each user message.
        """
        self.exchange_count += 1

        if self.state == STATE_LISTENING:
            return self._handle_listening(user_input)
        elif self.state == STATE_VALIDATING:
            return self._handle_validating(user_input)
        elif self.state == STATE_DETAILING:
            return self._handle_detailing(user_input)
        elif self.state == STATE_CONFIRMING:
            return self._handle_confirming(user_input)
        else:
            return "The conversation has ended. Thank you for your report."

    def _handle_listening(self, user_input):
        """First real response from user. Detect emotion and barrier type."""
        # Detect emotion
        self.emotion, self.emotion_confidence = detect_emotion(user_input)

        # Try to detect barrier type from text if not pre-set
        if not self.barrier_type:
            self.barrier_type = self._guess_barrier_type(user_input)

        self.description = user_input

        # Validate the emotion first
        self.state = STATE_VALIDATING

        if self.mode == 'dialogpt' and self.dialogpt:
            return self._dialogpt_respond(user_input)

        validation = get_validation_only(self.emotion)
        followup = get_followup_question(
            self.barrier_type or 'broken_sidewalk'
        )

        return "{} {}".format(validation, followup)

    def _handle_validating(self, user_input):
        """User has been validated. Now collect location."""
        self.description = "{} {}".format(
            self.description or '', user_input
        ).strip()

        self.state = STATE_DETAILING
        return "Where exactly is this? A street name or intersection helps."

    def _handle_detailing(self, user_input):
        """Collect location details and build the report."""
        self.location = user_input

        # Build the report
        self.report = BarrierReport(
            barrier_type=self.barrier_type or 'broken_sidewalk',
            location=self.location,
            description=self.description,
            emotion=self.emotion,
        )

        self.state = STATE_CONFIRMING

        barrier_label = (self.barrier_type or 'barrier').replace('_', ' ')
        return (
            "Got it. I am logging a {} report at {}. "
            "Is there anything else you want to add?"
        ).format(barrier_label, self.location)

    def _handle_confirming(self, user_input):
        """Final confirmation. Complete the report."""
        if user_input.lower().strip() in ('no', 'nope', 'that is all', 'done', 'n'):
            pass
        else:
            # Add their additional note
            self.report.add_exchange('user', user_input)

        self.state = STATE_COMPLETE

        return get_template_response(
            self.barrier_type or 'broken_sidewalk',
            self.emotion,
            index=self.exchange_count,
        )

    def _dialogpt_respond(self, user_input):
        """Generate a response using DialoGPT with safety filtering."""
        from empathy.safety import filter_responses

        candidates, self.dialogpt_history = self.dialogpt.generate_candidates(
            user_input,
            self.dialogpt_history,
            n=5
        )

        safe_response = filter_responses(candidates)

        if safe_response:
            followup = get_followup_question(
                self.barrier_type or 'broken_sidewalk'
            )
            return "{} {}".format(safe_response, followup)

        # All candidates filtered -- fall back to template
        validation = get_validation_only(self.emotion)
        followup = get_followup_question(
            self.barrier_type or 'broken_sidewalk'
        )
        return "{} {}".format(validation, followup)

    def _guess_barrier_type(self, text):
        """Guess barrier type from user text."""
        text_lower = text.lower()
        if any(w in text_lower for w in ['ramp', 'blocked', 'obstruct']):
            return 'blocked_ramp'
        elif any(w in text_lower for w in ['sidewalk', 'crack', 'broken', 'hole', 'trip']):
            return 'broken_sidewalk'
        elif any(w in text_lower for w in ['clear', 'fine', 'good', 'accessible']):
            return 'clear_path'
        return None

    def is_complete(self):
        """Check if the conversation is done."""
        return self.state == STATE_COMPLETE

    def get_report(self):
        """Get the final report (only valid after completion)."""
        return self.report
