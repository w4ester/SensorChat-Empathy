"""
SensorChat-Empathy Web Interface - Flask server
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, request, jsonify
from empathy.engine import EmpathyEngine
from storage.sqlite_store import SQLiteStore

app = Flask(__name__)
conversations = {}
store = SQLiteStore()

@app.route('/')
def index():
    return render_template('chat.html')

@app.route('/reports')
def reports():
    all_reports = store.get_reports(limit=100)
    return render_template('reports.html', reports=all_reports)

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    message = data.get('message', '')
    session_id = data.get('session_id', 'default')

    if session_id not in conversations:
        engine = EmpathyEngine()
        greeting = engine.start()
        conversations[session_id] = engine
        return jsonify({'response': greeting, 'complete': False})

    engine = conversations[session_id]
    response = engine.respond(message)
    result = {'response': response, 'complete': engine.is_complete()}
    if engine.is_complete():
        del conversations[session_id]
    return jsonify(result)

import argparse

def main():
    parser = argparse.ArgumentParser(description='SensorChat-Empathy Web Server')
    parser.add_argument('--port', type=int, default=5000)
    parser.add_argument('--mode', default='template', choices=['template', 'dialogpt'], help='Response mode')
    parser.add_argument('--debug', action='store_true')
    args = parser.parse_args()

    print()
    print('=' * 50)
    print('  SensorChat-Empathy')
    print('=' * 50)
    print()
    print('  Mode: {}'.format(args.mode))
    print('  Port: {}'.format(args.port))
    print('  Reports in DB: {}'.format(store.count_reports()))
    print()
    print('=' * 50)

    app.run(host='0.0.0.0', port=args.port, debug=args.debug)

if __name__ == '__main__':
    main()
