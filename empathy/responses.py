"""
Response Templates - Keyed by (barrier_type, emotion).
"""

VALIDATION = {
    'frustrated': [
        'That sounds incredibly frustrating.',
        'I hear you -- dealing with this repeatedly is exhausting.',
    ],
    'angry': [
        'You have every right to be upset about this.',
        'This is unacceptable and your anger makes sense.',
    ],
    'worried': [
        'Your concern for safety is completely valid.',
        'It makes sense to worry about this.',
    ],
    'defeated': [
        'I know it feels like nothing will change, but reporting matters.',
        'Your voice matters, even when it feels like nobody is listening.',
    ],
    'neutral': [
        'Thank you for taking the time to report this.',
        'Got it. Let me log this so it gets addressed.',
    ],
}

def get_validation(emotion, index=0):
    phrases = VALIDATION.get(emotion, VALIDATION['neutral'])
    return phrases[index % len(phrases)]

def get_followup_question(barrier_type):
    questions = {
        'broken_sidewalk': 'Can you describe the damage?',
        'blocked_ramp': 'What is blocking the ramp?',
        'clear_path': 'Great -- is this a route you use regularly?',
    }
    return questions.get(barrier_type, 'Can you tell me more?')
