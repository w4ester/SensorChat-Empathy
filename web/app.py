"""
SensorChat-Empathy Web Interface

Flask server providing:
  - REST API for barrier reports
  - Chat interface for empathy conversations
  - Report dashboard

Usage:
    python web/app.py
    python web/app.py --port 5000
    python web/app.py --mode dialogpt --port 5000
"""

import os
import sys
import json
import argparse

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, request, jsonify
from empathy.engine import EmpathyEngine
from storage.sqlite_store import SQLiteStore


app = Flask(__name__)
store = SQLiteStore()

# Active conversations (in-memory, keyed by session ID)
conversations = {}


@app.route('/')
def index():
    """Chat interface."""
    return render_template('chat.html')


@app.route('/reports')
def reports():
    """Report dashboard."""
    all_reports = store.get_reports(limit=100)
    return render_template('reports.html', reports=all_reports)


@app.route('/api/chat', methods=['POST'])
def chat():
    """Chat API endpoint.

    Expects JSON: {"message": "user text", "session_id": "abc123"}
    Returns JSON: {"response": "bot text", "complete": false}
    """
    data = request.get_json()
    message = data.get('message', '')
    session_id = data.get('session_id', 'default')

    # Get or create conversation
    if session_id not in conversations:
        engine = EmpathyEngine(mode='template')
        greeting = engine.start()
        conversations[session_id] = engine
        return jsonify({
            'response': greeting,
            'complete': False,
        })

    engine = conversations[session_id]
    response = engine.respond(message)

    result = {
        'response': response,
        'complete': engine.is_complete(),
    }

    # If conversation is complete, save the report
    if engine.is_complete() and engine.get_report():
        report = engine.get_report()
        store.save_report(
            barrier_type=report.barrier_type,
            location=report.location,
            description=report.description,
            emotion=report.emotion,
        )
        # Clean up the conversation
        del conversations[session_id]

    return jsonify(result)


@app.route('/api/reports', methods=['GET'])
def api_reports():
    """Get reports as JSON."""
    limit = request.args.get('limit', 50, type=int)
    reports = store.get_reports(limit=limit)
    return jsonify(reports)


@app.route('/api/stats', methods=['GET'])
def api_stats():
    """Get report statistics."""
    all_reports = store.get_reports(limit=10000)
    stats = {
        'total': len(all_reports),
        'by_type': {},
        'by_emotion': {},
    }
    for r in all_reports:
        bt = r.get('barrier_type', 'unknown')
        em = r.get('emotion', 'unknown')
        stats['by_type'][bt] = stats['by_type'].get(bt, 0) + 1
        stats['by_emotion'][em] = stats['by_emotion'].get(em, 0) + 1
    return jsonify(stats)


def main():
    parser = argparse.ArgumentParser(
        description='SensorChat-Empathy Web Server')
    parser.add_argument('--port', type=int, default=5000)
    parser.add_argument('--mode', default='template',
                        choices=['template', 'dialogpt'],
                        help='Response mode (default: template)')
    parser.add_argument('--debug', action='store_true')

    args = parser.parse_args()

    print()
    print("=" * 50)
    print("  SensorChat-Empathy")
    print("=" * 50)
    print()
    print("  Mode: {}".format(args.mode))
    print("  Port: {}".format(args.port))
    print("  Reports in DB: {}".format(store.count_reports()))
    print()
    print("  Chat:    http://localhost:{}/".format(args.port))
    print("  Reports: http://localhost:{}/reports".format(args.port))
    print()
    print("=" * 50)

    app.run(host='0.0.0.0', port=args.port, debug=args.debug)


if __name__ == '__main__':
    main()
