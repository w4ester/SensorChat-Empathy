"""
Content Safety Filter for DialoGPT

DialoGPT was trained on Reddit. This filter catches
the worst of it.
"""

BLOCKED_WORDS = [
    'lol', 'lmao', 'rofl', 'haha',
    'deal with it', 'suck it up', 'get over it',
    'who cares', 'whatever', 'stop complaining',
    'funny', 'hilarious', 'joke',
]

def check_profanity(text):
    text_lower = text.lower()
    for word in BLOCKED_WORDS:
        if word in text_lower:
            return False
    return True

def is_safe(text):
    if not check_profanity(text):
        return False, 'profanity'
    return True, 'passed'
