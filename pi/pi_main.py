"""
SensorChat-Empathy - Pi 4 interactive mode.
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from empathy.engine import EmpathyEngine

def interactive_mode():
    print()
    print("=" * 50)
    print("  SensorChat-Empathy (Pi Mode)")
    print("=" * 50)
    print()

    engine = EmpathyEngine()
    greeting = engine.start()
    print("  Bot: {}".format(greeting))
    print()

    while not engine.is_complete():
        user_input = input("  You: ")
        if not user_input.strip():
            continue
        response = engine.respond(user_input)
        print("  Bot: {}".format(response))
        print()

    print("  Conversation complete.")
    print("=" * 50)

if __name__ == '__main__':
    interactive_mode()
