"""
Response Templates

Keyed by (barrier_type, emotion) tuples.

These are the template responses used when DialoGPT is
unavailable or its output gets filtered. Templates are
not exciting, but they are reliable and appropriate.

Every response has three parts:
  1. Validation - acknowledge the emotion
  2. Information - what happens with the report
  3. Empowerment - why reporting matters

The wording matters. "I understand" is different from
"that must be frustrating." The second one names the
feeling. Naming feelings is the first step in validating
them.
"""


# Validation phrases by emotion
VALIDATION = {
    'frustrated': [
        "That sounds incredibly frustrating.",
        "I hear you -- dealing with this repeatedly is exhausting.",
        "You should not have to put up with this.",
    ],
    'angry': [
        "You have every right to be upset about this.",
        "This is unacceptable and your anger makes sense.",
        "Nobody should have to deal with this kind of negligence.",
    ],
    'worried': [
        "Your concern for safety is completely valid.",
        "It makes sense to worry about this -- it is a real hazard.",
        "You are right to be concerned. This needs attention.",
    ],
    'defeated': [
        "I know it feels like nothing will change, but reporting matters.",
        "Your voice matters, even when it feels like nobody is listening.",
        "Every report creates a record. Records create accountability.",
    ],
    'neutral': [
        "Thank you for taking the time to report this.",
        "Got it. Let me log this so it gets addressed.",
        "Thanks for flagging this -- every report helps.",
    ],
}

# Information phrases by barrier type
INFORMATION = {
    'broken_sidewalk': [
        "I have logged the sidewalk damage at your location.",
        "This sidewalk issue has been recorded with GPS coordinates.",
    ],
    'blocked_ramp': [
        "The blocked wheelchair ramp has been logged for review.",
        "I have recorded this ramp obstruction with your location.",
    ],
    'clear_path': [
        "Good to know this area is accessible. Logged as clear.",
        "Noted -- this path is in good condition.",
    ],
}

# Empowerment phrases (universal)
EMPOWERMENT = [
    "When enough reports come from the same location, it moves up the priority list.",
    "Your report joins others to build a case for repair.",
    "Communities that document problems get them fixed faster.",
    "This report becomes part of the public record.",
]


def get_template_response(barrier_type, emotion, index=0):
    """Build a complete template response.

    Combines validation + information + empowerment
    into a natural-sounding response.
    """
    validation = VALIDATION.get(emotion, VALIDATION['neutral'])
    information = INFORMATION.get(barrier_type, INFORMATION['broken_sidewalk'])
    empowerment = EMPOWERMENT

    # Pick phrases using index to cycle through options
    v = validation[index % len(validation)]
    i = information[index % len(information)]
    e = empowerment[index % len(empowerment)]

    return "{} {} {}".format(v, i, e)


def get_validation_only(emotion, index=0):
    """Get just the validation phrase (for mid-conversation use)."""
    phrases = VALIDATION.get(emotion, VALIDATION['neutral'])
    return phrases[index % len(phrases)]


def get_followup_question(barrier_type):
    """Ask for more detail about the specific barrier."""
    questions = {
        'broken_sidewalk': "Can you describe the damage? Cracks, heaving, or missing sections?",
        'blocked_ramp': "What is blocking the ramp? A vehicle, debris, or something else?",
        'clear_path': "Great -- is this a route you use regularly?",
    }
    return questions.get(barrier_type, "Can you tell me more about what you see?")
