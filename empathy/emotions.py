"""
Emotion Detection Module

Combines keyword matching with VADER sentiment analysis
to classify the emotional state of a user reporting
an accessibility barrier.

We detect emotions because the response needs to match
the feeling, not just the fact. Someone who is frustrated
needs validation. Someone who is scared needs reassurance.
Someone who is matter-of-fact just needs efficiency.

The five states map to different empathy response strategies:
  frustrated -> validate the difficulty, acknowledge repeated failure
  angry      -> acknowledge injustice, channel toward action
  worried    -> reassure, provide information about what happens next
  defeated   -> lift up, emphasize that reporting matters
  neutral    -> be efficient, skip heavy emotional labor
"""

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


# Keyword patterns for each emotional state
# These are things people actually say when reporting barriers
EMOTION_KEYWORDS = {
    'frustrated': [
        'again', 'always', 'every time', 'still', 'keeps happening',
        'how many times', 'nothing changes', 'nobody cares',
        'tired of', 'sick of', 'fed up', 'ridiculous',
    ],
    'angry': [
        'unacceptable', 'dangerous', 'lawsuit', 'sue', 'illegal',
        'furious', 'outraged', 'demand', 'negligent', 'criminal',
        'someone could get hurt', 'going to get sued',
    ],
    'worried': [
        'scared', 'afraid', 'worry', 'concerned', 'nervous',
        'unsafe', 'my kid', 'my mother', 'elderly', 'wheelchair',
        'what if', 'could fall', 'might trip',
    ],
    'defeated': [
        'give up', 'no point', 'why bother', 'hopeless',
        'nobody listens', 'waste of time', 'forget it',
        'does anyone care', 'nothing will change',
    ],
}

# VADER compound score thresholds
NEGATIVE_THRESHOLD = -0.3
STRONG_NEGATIVE_THRESHOLD = -0.6


analyzer = SentimentIntensityAnalyzer()


def detect_emotion(text):
    """Classify the emotional state of user input.

    Returns (emotion_label, confidence) tuple.
    Confidence is rough -- this is keyword matching + sentiment,
    not a trained classifier. Good enough for choosing a
    response strategy.
    """
    text_lower = text.lower()

    # Check keyword patterns first (more specific)
    keyword_scores = {}
    for emotion, keywords in EMOTION_KEYWORDS.items():
        matches = sum(1 for kw in keywords if kw in text_lower)
        if matches > 0:
            keyword_scores[emotion] = matches

    # VADER sentiment as backup signal
    sentiment = analyzer.polarity_scores(text)
    compound = sentiment['compound']

    # If keywords matched, use the strongest match
    if keyword_scores:
        best_emotion = max(keyword_scores, key=keyword_scores.get)
        confidence = min(keyword_scores[best_emotion] / 3.0, 1.0)
        return best_emotion, confidence

    # Fall back to VADER compound score
    if compound <= STRONG_NEGATIVE_THRESHOLD:
        return 'angry', abs(compound)
    elif compound <= NEGATIVE_THRESHOLD:
        return 'frustrated', abs(compound)
    else:
        return 'neutral', 1.0 - abs(compound)


def get_sentiment_scores(text):
    """Get raw VADER sentiment scores for debugging."""
    return analyzer.polarity_scores(text)
