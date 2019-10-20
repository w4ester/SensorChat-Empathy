# SensorChat-Empathy

Conversational layer for accessibility barrier detection. SensorChat identifies the barrier. SensorChat-Empathy validates the human experience of encountering it.

## How It Works

1. Barrier detected (from SensorChat)
2. Empathy Engine greets user
3. Emotion detected (VADER + keywords)
4. Emotion validated BEFORE collecting details
5. Location and description collected
6. Report logged to SQLite
7. Confirmation and empowerment

## Quick Start

```bash
pip install -r requirements.txt
python web/app.py
```

## Dependencies

- Rasa 1.4
- Flask
- VADER Sentiment
- SQLite (no Firebase -- long story)
