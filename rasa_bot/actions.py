"""Rasa Custom Actions - Bridge to Empathy Engine"""

from rasa_sdk import Action
from rasa_sdk.events import SlotSet

class ActionStartEmpathy(Action):
    def name(self):
        return "action_start_empathy"

    def run(self, dispatcher, tracker, domain):
        intent = tracker.latest_message.get('intent', {}).get('name', '')
        barrier_map = {
            'report_broken_sidewalk': 'broken_sidewalk',
            'report_blocked_ramp': 'blocked_ramp',
        }
        barrier_type = barrier_map.get(intent, 'broken_sidewalk')
        dispatcher.utter_message(text="I hear you. Tell me more.")
        return [SlotSet("barrier_type", barrier_type)]

class ActionValidateEmotion(Action):
    def name(self):
        return "action_validate_emotion"

    def run(self, dispatcher, tracker, domain):
        intent = tracker.latest_message.get('intent', {}).get('name', '')
        emotion_map = {
            'express_frustration': 'frustrated',
            'express_worry': 'worried',
            'express_anger': 'angry',
        }
        emotion = emotion_map.get(intent, 'neutral')
        validations = {
            'frustrated': "That sounds incredibly frustrating.",
            'worried': "Your concern is completely valid.",
            'angry': "You have every right to be upset.",
            'neutral': "Thank you for reporting this.",
        }
        dispatcher.utter_message(text=validations.get(emotion, validations['neutral']))
        return [SlotSet("emotion", emotion)]
