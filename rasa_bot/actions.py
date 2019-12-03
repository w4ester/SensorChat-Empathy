"""
Rasa Custom Actions

These are the actions that bridge Rasa intent routing
with the Empathy Engine. Rasa handles the intent
classification. The Empathy Engine handles the emotional
response. This file connects the two.
"""

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet


class ActionStartEmpathy(Action):
    """Start an empathy conversation when a barrier is reported."""

    def name(self):
        return "action_start_empathy"

    def run(self, dispatcher, tracker, domain):
        intent = tracker.latest_message.get('intent', {}).get('name', '')

        # Map Rasa intent to barrier type
        barrier_map = {
            'report_broken_sidewalk': 'broken_sidewalk',
            'report_blocked_ramp': 'blocked_ramp',
            'report_clear_path': 'clear_path',
        }
        barrier_type = barrier_map.get(intent, 'broken_sidewalk')

        # The empathy validation happens before we ask for details
        # This is the core insight: acknowledge first, collect second
        dispatcher.utter_message(
            text="I hear you. Tell me more about what you are experiencing."
        )

        return [SlotSet("barrier_type", barrier_type)]


class ActionValidateEmotion(Action):
    """Validate the user's emotional state before proceeding."""

    def name(self):
        return "action_validate_emotion"

    def run(self, dispatcher, tracker, domain):
        intent = tracker.latest_message.get('intent', {}).get('name', '')

        # Map intent to emotion for slot
        emotion_map = {
            'express_frustration': 'frustrated',
            'express_worry': 'worried',
            'express_anger': 'angry',
        }
        emotion = emotion_map.get(intent, 'neutral')

        # Validation responses
        validations = {
            'frustrated': "That sounds incredibly frustrating. You should not have to deal with this repeatedly.",
            'worried': "Your concern for safety is completely valid. This is a real hazard.",
            'angry': "You have every right to be upset. This kind of negligence is unacceptable.",
            'neutral': "Thank you for taking the time to report this.",
        }

        dispatcher.utter_message(text=validations.get(emotion, validations['neutral']))

        return [SlotSet("emotion", emotion)]


class ActionLogReport(Action):
    """Log the barrier report to storage."""

    def name(self):
        return "action_log_report"

    def run(self, dispatcher, tracker, domain):
        barrier_type = tracker.get_slot("barrier_type") or "broken_sidewalk"
        location = tracker.get_slot("location") or "location not provided"
        emotion = tracker.get_slot("emotion") or "neutral"

        # Get the last user message as the description
        description = tracker.latest_message.get('text', '')

        # Log to storage (imported at runtime to avoid circular deps)
        try:
            from storage.sqlite_store import SQLiteStore
            store = SQLiteStore()
            store.save_report(
                barrier_type=barrier_type,
                location=location,
                description=description,
                emotion=emotion,
            )
        except Exception as e:
            print("Warning: could not save report: {}".format(e))

        return []
