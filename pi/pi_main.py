"""
SensorChat-Empathy - Pi 4 interactive mode.
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from empathy.engine import EmpathyEngine
from storage.sqlite_store import SQLiteStore

def interactive_mode():
    print()
    print("=" * 50)
    print("  SensorChat-Empathy (Pi Mode)")
    print("=" * 50)
    print()

    engine = EmpathyEngine()
    store = SQLiteStore()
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

    store.save_report(
        barrier_type=engine.barrier_type or "broken_sidewalk",
        location=engine.location or "unknown",
        description=engine.description or "",
        emotion=engine.emotion or "neutral",
    )
    print("  Report saved to SQLite.")
    print("  Total reports: {}".format(store.count_reports()))
    print("=" * 50)

if __name__ == '__main__':
    interactive_mode()
