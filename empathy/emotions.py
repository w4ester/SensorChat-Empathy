"""
Emotion Detection - Keyword matching for user emotional state.
"""

EMOTION_KEYWORDS = {
    'frustrated': ['again', 'always', 'tired of', 'fed up', 'ridiculous'],
    'angry': ['unacceptable', 'furious', 'demand', 'negligent'],
    'worried': ['scared', 'unsafe', 'concerned', 'dangerous'],
}

def detect_emotion(text):
    text_lower = text.lower()
    for emotion, keywords in EMOTION_KEYWORDS.items():
        for kw in keywords:
            if kw in text_lower:
                return emotion, 0.7
    return 'neutral', 1.0
