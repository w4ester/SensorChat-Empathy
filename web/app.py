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

if __name__ == '__main__':
    app.run(port=5000, debug=True)
