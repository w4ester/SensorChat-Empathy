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


RELEVANCE_WORDS = [
    'sidewalk', 'ramp', 'path', 'barrier', 'access',
    'walk', 'wheel', 'fix', 'repair', 'report',
    'community', 'neighborhood', 'broken', 'block',
    'safe', 'danger', 'hazard', 'trip', 'fall',
    'understand', 'hear', 'sorry', 'frustrat', 'help',
]

def check_relevance(text, threshold=2):
    text_lower = text.lower()
    matches = sum(1 for word in RELEVANCE_WORDS if word in text_lower)
    return matches >= threshold


EMPATHY_MARKERS = [
    'understand', 'hear you', 'sorry', 'must be',
    'that sounds', 'valid', 'right to', 'makes sense',
    'important', 'matter', 'care', 'help',
    'frustrating', 'difficult',
]

def check_empathy(text, threshold=1):
    text_lower = text.lower()
    matches = sum(1 for m in EMPATHY_MARKERS if m in text_lower)
    return matches >= threshold
