"""
SensorChat-Empathy - Raspberry Pi 4 Main Loop

Full pipeline on the Pi:
  1. Camera captures image of sidewalk/ramp
  2. SensorChat model classifies the barrier
  3. Empathy Engine validates the person's experience
  4. Report saved to local SQLite

IMPORTANT: DialoGPT is too large for the Pi 4 (even 4GB).
This runs in template mode only. For DialoGPT mode, use
the web interface on a laptop or server.

The Pi 4 runs the full pipeline in about 3 seconds.
Thanks to PowerStep, I know exactly how many millijoules
that costs.

Usage:
    python pi/pi_main.py
    python pi/pi_main.py --interactive
"""

import os
import sys
import time
import argparse

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from empathy.engine import EmpathyEngine
from storage.sqlite_store import SQLiteStore


def interactive_mode():
    """Run an interactive empathy conversation on the Pi.

    The user types their report. The engine responds with
    empathy and logs the structured report.
    """
    print()
    print("=" * 50)
    print("  SensorChat-Empathy (Pi Mode)")
    print("=" * 50)
    print()
    print("  Mode: Template (DialoGPT too large for Pi)")
    print("  Storage: SQLite (local)")
    print()

    store = SQLiteStore()
    engine = EmpathyEngine(mode='template')

    greeting = engine.start()
    print("  Bot: {}".format(greeting))
    print()

    while not engine.is_complete():
        try:
            user_input = input("  You: ")
        except (EOFError, KeyboardInterrupt):
            print()
            print("  Conversation ended.")
            break

        if not user_input.strip():
            continue

        response = engine.respond(user_input)
        print("  Bot: {}".format(response))
        print()

    # Save report if conversation completed
    report = engine.get_report()
    if report:
        store.save_report(
            barrier_type=report.barrier_type,
            location=report.location,
            description=report.description,
            emotion=report.emotion,
        )
        print()
        print("  Report saved to SQLite.")
        print("  Total reports: {}".format(store.count_reports()))
    else:
        print("  No report generated.")

    print()
    print("=" * 50)


def main():
    parser = argparse.ArgumentParser(
        description='SensorChat-Empathy on Raspberry Pi 4')
    parser.add_argument('--interactive', action='store_true',
                        help='Run interactive conversation mode')

    args = parser.parse_args()

    if args.interactive:
        interactive_mode()
    else:
        print("Usage: python pi/pi_main.py --interactive")
        print()
        print("Pi deployment notes:")
        print("  - Template mode only (DialoGPT needs GPU)")
        print("  - SQLite storage (works offline)")
        print("  - Full pipeline: ~3 seconds per report")


if __name__ == '__main__':
    main()
