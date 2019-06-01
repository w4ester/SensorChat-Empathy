"""
Emotion Detection - Keyword matching + VADER sentiment.
"""

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

EMOTION_KEYWORDS = {
    'frustrated': ['again', 'always', 'every time', 'still', 'tired of', 'fed up', 'ridiculous', 'nothing changes'],
    'angry': ['unacceptable', 'furious', 'demand', 'negligent', 'dangerous', 'outraged'],
    'worried': ['scared', 'unsafe', 'concerned', 'nervous', 'worried', 'what if', 'could fall'],
    'defeated': ['give up', 'no point', 'hopeless', 'nobody listens', 'waste of time'],
}

analyzer = SentimentIntensityAnalyzer()

def detect_emotion(text):
    text_lower = text.lower()
    keyword_scores = {}
    for emotion, keywords in EMOTION_KEYWORDS.items():
        matches = sum(1 for kw in keywords if kw in text_lower)
        if matches > 0:
            keyword_scores[emotion] = matches

    if keyword_scores:
        best = max(keyword_scores, key=keyword_scores.get)
        return best, min(keyword_scores[best] / 3.0, 1.0)

    sentiment = analyzer.polarity_scores(text)
    compound = sentiment['compound']
    if compound <= -0.6:
        return 'angry', abs(compound)
    elif compound <= -0.3:
        return 'frustrated', abs(compound)
    return 'neutral', 1.0 - abs(compound)
