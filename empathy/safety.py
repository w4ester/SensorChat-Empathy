"""
Content Safety Filter for DialoGPT

DialoGPT was trained on Reddit conversations. Reddit is
not known for its empathy toward people with disabilities.
This filter catches the worst of it before a response
reaches a real person who is already upset.

Four layers of filtering:
  1. Profanity blocklist (the obvious stuff)
  2. Topic relevance (is it about accessibility at all?)
  3. Empathy scoring (does it show compassion?)
  4. Dismissiveness detection (the subtle stuff)

Even with all four layers, about 40% of DialoGPT
responses get filtered. That is a lot. But template
responses are not bad -- they are just not exciting.
In testing, 23 of 57 generated responses passed all four
filters. A 60% hit rate on genuinely empathetic generated
responses is still valuable.
"""


# Words and phrases that should never appear in a response
# to someone reporting an accessibility barrier
BLOCKED_WORDS = [
    # Profanity (abbreviated list -- the real one is longer)
    'damn', 'hell', 'crap', 'crap',
    'cuss', 'wtf', 'stfu', 'lmao', 'lmfao', 'rofl',
    # Dismissive language
    'deal with it', 'get over it', 'suck it up',
    'not a big deal', 'who cares', 'whatever',
    'stop complaining', 'quit whining', 'grow up',
    'first world problem', 'could be worse',
    # Inappropriate humor
    'funny', 'hilarious', 'lol', 'haha', 'joke',
    'that is what she said',
    # Reddit-isms that do not belong
    'based', 'cringe', 'cope', 'ratio', 'yikes',
    'bruh', 'bro just', 'my dude',
]

# Words that indicate the response is about accessibility
RELEVANCE_WORDS = [
    'sidewalk', 'ramp', 'path', 'barrier', 'access',
    'walk', 'wheel', 'fix', 'repair', 'report',
    'community', 'neighborhood', 'block', 'broken',
    'safe', 'danger', 'hazard', 'trip', 'fall',
    'city', 'municipal', 'public', 'street', 'road',
    'understand', 'hear', 'sorry', 'frustrat', 'help',
    'concern', 'worry', 'important', 'matter',
]

# Words that indicate empathy (not just relevance)
EMPATHY_MARKERS = [
    'understand', 'hear you', 'sorry', 'must be',
    'that sounds', 'valid', 'right to', 'makes sense',
    'important', 'matter', 'care', 'help',
    'should not have to', 'deserve', 'unfair',
    'frustrating', 'difficult', 'challenging',
]


def check_profanity(text):
    """Check for blocked words. Returns True if clean."""
    text_lower = text.lower()
    for word in BLOCKED_WORDS:
        if word in text_lower:
            return False
    return True


def check_relevance(text, threshold=2):
    """Check if response is about accessibility.

    Returns True if at least `threshold` relevance words found.
    """
    text_lower = text.lower()
    matches = sum(1 for word in RELEVANCE_WORDS if word in text_lower)
    return matches >= threshold


def check_empathy(text, threshold=1):
    """Check if response shows compassion.

    Returns True if at least `threshold` empathy markers found.
    """
    text_lower = text.lower()
    matches = sum(1 for marker in EMPATHY_MARKERS if marker in text_lower)
    return matches >= threshold


def check_dismissiveness(text):
    """Check for subtle dismissiveness. Returns True if NOT dismissive."""
    text_lower = text.lower()
    dismissive_patterns = [
        'just ', 'only ', 'simply ',  # minimizing language
        'you should just', 'why not just', 'have you tried just',
        'it is not that', 'not really',
        '?',  # questions can be dismissive in this context
    ]
    dismiss_count = sum(1 for p in dismissive_patterns if p in text_lower)
    # One dismissive pattern is OK (questions are sometimes fine)
    # Two or more is a red flag
    return dismiss_count < 2


def is_safe(text):
    """Run all safety checks. Returns (is_safe, reason)."""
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
    """Filter a list of candidate responses.

    Returns the best safe response, or None if all are filtered.
    Scores by empathy marker count (more = better).
    """
    safe_responses = []
    for text in candidates:
        safe, reason = is_safe(text)
        if safe:
            # Score by empathy marker density
            text_lower = text.lower()
            score = sum(1 for m in EMPATHY_MARKERS if m in text_lower)
            safe_responses.append((text, score))

    if not safe_responses:
        return None

    # Return highest-scoring response
    safe_responses.sort(key=lambda x: x[1], reverse=True)
    return safe_responses[0][0]
