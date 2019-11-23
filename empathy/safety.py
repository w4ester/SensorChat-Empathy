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
    'based', 'cringe', 'cope', 'ratio', 'yikes',
    'bruh', 'bro just', 'my dude',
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
    if not check_relevance(text):
        return False, 'off_topic'
    if not check_empathy(text):
        return False, 'no_empathy'
    if not check_dismissiveness(text):
        return False, 'dismissive'
    return True, 'passed'

def filter_responses(candidates):
    safe = []
    for text in candidates:
        ok, reason = is_safe(text)
        if ok:
            text_lower = text.lower()
            score = sum(1 for m in EMPATHY_MARKERS if m in text_lower)
            safe.append((text, score))
    if not safe:
        return None
    safe.sort(key=lambda x: x[1], reverse=True)
    return safe[0][0]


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


def check_dismissiveness(text):
    text_lower = text.lower()
    patterns = [
        'just ', 'only ', 'simply ',
        'you should just', 'why not just',
        'have you tried just', 'not a big deal',
    ]
    dismiss_count = sum(1 for p in patterns if p in text_lower)
    return dismiss_count < 2
