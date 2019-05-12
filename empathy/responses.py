"""
Response Templates - Keyed by emotion.
"""

VALIDATION = {
    'frustrated': "That sounds incredibly frustrating.",
    'angry': "You have every right to be upset.",
    'worried': "Your concern is completely valid.",
    'neutral': "Thank you for reporting this.",
}

def get_validation(emotion):
    return VALIDATION.get(emotion, VALIDATION['neutral'])
