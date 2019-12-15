# SensorChat-Empathy

The conversational layer for accessibility barrier detection. SensorChat identifies the barrier. SensorChat-Empathy validates the human experience of encountering it.

## Why This Exists

SensorChat could detect a broken sidewalk. But what happens after detection? A dot on a map? A form to fill out? Nobody wants to fill out a form when they are frustrated about a sidewalk they have been tripping on for six months.

What if detecting a barrier started a conversation -- one that acknowledges how the person feels before logging the civic report?

That is the Empathy Engine. It asks "how does this make you feel?" before it asks "what is the exact location?"

## How It Works

### The Flow

1. **Barrier Detected** -- SensorChat (phone camera + TF.js) identifies a broken sidewalk, blocked ramp, or clear path
2. **Conversation Starts** -- The Empathy Engine greets the user and asks what happened
3. **Emotion Detected** -- VADER sentiment analysis + keyword matching classifies the user's emotional state (frustrated, angry, worried, defeated, neutral)
4. **Emotion Validated** -- Before collecting report details, the system acknowledges the emotion. "That sounds incredibly frustrating. You should not have to deal with this repeatedly."
5. **Details Collected** -- Location, description, additional context
6. **Report Logged** -- Structured barrier report saved to SQLite
7. **Confirmation** -- "Your report joins others to build a case for repair."

### Two Response Modes

**Template Mode** (default, works everywhere including Pi 4):
Reliable pre-written responses keyed by (barrier_type, emotion). Not exciting, but always appropriate and always empathetic.

**DialoGPT Mode** (experimental, needs GPU):
Microsoft's DialoGPT-medium generates conversational responses. Trained on 147 million Reddit conversations. The upside: remarkably human-sounding. The downside: sometimes sounds like Reddit. A multi-layer safety filter catches profanity, off-topic drift, dismissiveness, and lack of empathy. About 40% of generated responses get filtered and fall back to templates. The other 60% are genuinely good.

### The Rasa Layer

Rasa handles intent classification: is the user reporting a broken sidewalk, expressing frustration, or providing a location? The Empathy Engine handles what to do with that intent. Rasa is the ears. The Engine is the heart.

### The Firebase-to-SQLite Arc

Started with Firebase for report storage. Learned to hate Firebase. Switched to SQLite. The full story is in `experiments/firebase_notes.md` but the summary is: firebase_store.py was 180 lines. sqlite_store.py is 40 lines. For a local tool that logs reports, SQLite was always the right answer.

## Project Structure

```
empathy/
  engine.py           Conversation orchestrator
  emotions.py         VADER + keyword emotion detection
  responses.py        Template responses by barrier type + emotion
  dialogpt_wrapper.py DialoGPT loading and generation
  safety.py           Multi-layer content filter for DialoGPT
  report.py           Structured barrier report extraction

rasa_bot/
  config.yml          Rasa pipeline configuration
  domain.yml          Intents, entities, slots, actions
  data/nlu.md         NLU training examples
  data/stories.md     Conversation flow stories
  actions.py          Custom actions bridging Rasa to Empathy Engine

storage/
  sqlite_store.py     SQLite report storage (40 lines, works everywhere)
  firebase_store.py   DEPRECATED Firebase storage (180 lines, works nowhere)
  models.py           Data model validation

web/
  app.py              Flask server with chat UI and report dashboard
  templates/          Chat and report HTML templates
  static/             Dark theme CSS matching SensorChat

pi/
  pi_main.py          Raspberry Pi 4 interactive mode

experiments/
  dialogpt_toxicity_log.md   What happens when Reddit talks to upset people
  firebase_notes.md          Why I stopped using Firebase
  rasa_migration.md          Rasa NLU/Core split to unified 1.0
```

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# Train Rasa model
cd rasa_bot && rasa train && cd ..

# Run the web interface
python web/app.py

# Or run on Pi in interactive mode
python pi/pi_main.py --interactive
```

## The Eliza Effect

When we demonstrated this to community members, some started treating the bot like a real social worker. They opened up about how accessibility barriers affected their daily lives, their mental health, their sense of belonging in the neighborhood.

The bot does not feel bad for them. It is calculating that the word "frustrating" statistically follows "broken sidewalk." The `temperature=0.7` parameter controls how "creative" the response is. There is no consciousness behind it.

We showed them the code. We showed them the temperature variable. We explained that the AI does not understand their pain -- it calculates which words typically follow their words.

The lesson: AI can provide utility and frictionless interfaces, but it cannot replace actual human care and municipal action. A bot that validates your frustration about a broken sidewalk is useful. A city that fixes the sidewalk is necessary.

## Hardware

- **Development**: Any laptop with Python 3.6+
- **DialoGPT mode**: Needs GPU or 16GB+ RAM (model is ~1.5 GB)
- **Pi deployment**: Raspberry Pi 4 (4GB), template mode only
  - Increase swap to 1GB for Rasa training
  - Run `bash setup_pi.sh` for automated setup
  - Full pipeline: ~3 seconds per barrier report

## What I Learned

1. Validating emotions before collecting data changes the entire interaction. Forms ask for data. This asks "how do you feel?" first.
2. DialoGPT is impressive and dangerous. Reddit-trained models will tell upset wheelchair users to "deal with it."
3. Content filtering is harder than content generation. Building the safety filter took longer than integrating DialoGPT.
4. Firebase is the wrong tool for local single-user applications. SQLite is boring and perfect.
5. Template responses are not a failure mode. They are a reliability feature.
6. The Eliza Effect is real. People attribute consciousness to machines that mimic empathy. Teaching them how the code works is as important as writing the code.
7. A Raspberry Pi 4 can run a full NLP pipeline. Not fast, but it works. Edge deployment matters for communities without reliable internet.

## Connections

- **SensorChat** (2018) detects the barrier. **SensorChat-Empathy** validates the human experience of encountering it. Detection without empathy is just data collection.
- **wf-chat** (2017) was my first attempt at conversational AI. Pattern-matching with ChatterBot. Two years later, the technology improved but the core insight was the same: conversation is a better interface than forms.
- **Share-Your-Light** (2018) had a hardcoded `MESSAGES` array. SensorChat-Empathy generates messages dynamically based on what someone is actually experiencing.
- **Smart Pillbox** (2017) reminded you to take medication. SensorChat-Empathy reminds the city to fix your sidewalk. Both are about systems that care.
- **PowerStep** (2017) measured energy with `E = 0.5 * C * V^2`. Running the full pipeline on a Pi 4 takes about 3 seconds. I know exactly how many millijoules that costs.

## Dependencies

- Python 3.6+
- Rasa 1.5.1
- Flask 1.1.1
- VADER Sentiment 3.2.1
- PyTorch 1.3.1 (optional, for DialoGPT)
- Transformers 2.2.2 (optional, for DialoGPT)
