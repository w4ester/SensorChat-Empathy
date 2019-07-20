"""
Firebase Realtime Database Storage

STATUS: DEPRECATED. Replaced by sqlite_store.py.
Keeping this file for reference only.
"""

import json
import time

class FirebaseStore:
    def __init__(self, cred_path='firebase_credentials.json', db_url='https://sensorchat-empathy.firebaseio.com'):
        # cred = credentials.Certificate(cred_path)
        # firebase_admin.initialize_app(cred, {'databaseURL': db_url})
        # self.ref = db.reference('reports')
        pass

    def save_report(self, barrier_type, location, description, emotion):
        report = {
            'barrier_type': barrier_type,
            'location': location,
            'description': description,
            'emotion': emotion,
            'timestamp': time.time(),
            'created': time.strftime('%Y-%m-%d %H:%M:%S'),
        }
        try:
            # self.ref.push(report)
            pass
        except Exception as e:
            # Offline fallback
            self._save_offline(report)
        return report

    def _save_offline(self, report):
        try:
            with open('offline_reports.json', 'a') as f:
                f.write(json.dumps(report) + '
')
        except Exception:
            pass

    def get_reports(self, limit=50):
        return []

    def get_reports_by_type(self, barrier_type):
        return []

    def get_reports_by_location(self, location_query):
        all_reports = self.get_reports(limit=1000)
        query_lower = location_query.lower()
        return [r for r in all_reports if query_lower in r.get('location', '').lower()]

    def count_reports(self):
        return 0

    def export_all(self, output_path='firebase_export.json'):
        reports = self.get_reports(limit=10000)
        with open(output_path, 'w') as f:
            json.dump(reports, f, indent=2)
        return reports
