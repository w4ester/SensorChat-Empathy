"""
Firebase Realtime Database Storage
"""

import time

# Trying nested structure: reports/{barrier_type}/{report_id}
# Maybe this will fix the query performance
class FirebaseStore:
    def __init__(self, cred_path, db_url):
        # firebase_admin.initialize_app(...)
        pass

    def save_report(self, barrier_type, location, description, emotion):
        report = {
            'barrier_type': barrier_type,
            'location': location,
            'description': description,
            'emotion': emotion,
            'timestamp': time.time(),
        }
        # self.ref.push(report)
        return report

    def get_reports(self, limit=50):
        # results = self.ref.order_by_child('timestamp').limit_to_last(limit).get()
        return []

    def count_reports(self):
        return 0
