"""
Firebase Realtime Database Storage

STATUS: DEPRECATED. Replaced by sqlite_store.py in August 2019.
Keeping this file for reference only.

What went wrong with Firebase for this project:
  1. Cold starts: 2-4 seconds to establish connection. In a
     conversation where someone just found a broken sidewalk,
     a 3-second pause to "save to database" kills the empathy.
  2. Auth rules: Written in their own JSON language. For a
     project only I use, I either leave rules wide open
     (security emails from Google) or spend hours writing
     rules that break my queries.
  3. Billing: Hit the free tier connection limit with automated
     tests. Got a billing alert. For 12 test reports.
  4. Offline: Firebase needs internet. Testing on the bus,
     in a coffee shop with bad wifi, or on a Pi with spotty
     connectivity means the database layer fails or hangs.
  5. Emulator: Firebase Local Emulator exists but requires
     Java, is a separate install, and does not perfectly
     replicate production behavior. Tried it, wasted a day.
  6. Code size: This file is 180 lines. sqlite_store.py is 40.
     For the same functionality.

The lesson: Firebase is great for real-time multi-user apps.
This is not a real-time multi-user app. This is a local tool
that logs reports. SQLite is the right tool for this job.
"""

import json
import time

# import firebase_admin
# from firebase_admin import credentials, db
#
# NOTE: Uncomment above and install firebase-admin to use this.
# But you should use sqlite_store.py instead.


FIREBASE_URL = 'https://sensorchat-empathy.firebaseio.com'
CRED_PATH = 'firebase_credentials.json'


class FirebaseStore:
    """Firebase Realtime Database storage for barrier reports.

    DEPRECATED: Use SQLiteStore instead.
    """

    def __init__(self, cred_path=CRED_PATH, db_url=FIREBASE_URL):
        """Initialize Firebase connection.

        This takes 2-4 seconds on cold start. That delay
        is why we switched to SQLite.
        """
        # Commented out because firebase-admin is no longer
        # in requirements.txt
        #
        # cred = credentials.Certificate(cred_path)
        # firebase_admin.initialize_app(cred, {
        #     'databaseURL': db_url
        # })
        # self.ref = db.reference('reports')
        raise NotImplementedError(
            "Firebase store is deprecated. Use SQLiteStore instead."
        )

    def save_report(self, barrier_type, location, description, emotion):
        """Save a barrier report to Firebase."""
        report = {
            'barrier_type': barrier_type,
            'location': location,
            'description': description,
            'emotion': emotion,
            'timestamp': time.time(),
            'created': time.strftime('%Y-%m-%d %H:%M:%S'),
        }
        # self.ref.push(report)
        return report

    def get_reports(self, limit=50):
        """Get recent reports from Firebase."""
        # results = self.ref.order_by_child('timestamp').limit_to_last(limit).get()
        # if results:
        #     return list(results.values())
        return []

    def get_reports_by_type(self, barrier_type):
        """Get reports filtered by barrier type."""
        # results = self.ref.order_by_child('barrier_type').equal_to(barrier_type).get()
        # if results:
        #     return list(results.values())
        return []

    def get_reports_by_location(self, location_query):
        """Search reports by location text.

        This is where Firebase really hurts. Full-text search
        is not supported. You have to pull all records and
        filter client-side. For 12 records that is fine.
        For 12,000 it would be a disaster.
        """
        all_reports = self.get_reports(limit=1000)
        query_lower = location_query.lower()
        return [
            r for r in all_reports
            if query_lower in r.get('location', '').lower()
        ]

    def count_reports(self):
        """Count total reports."""
        # results = self.ref.get()
        # return len(results) if results else 0
        return 0

    def delete_report(self, report_id):
        """Delete a single report.

        Firebase auth rules made this surprisingly complicated.
        You would think deleting your own data would be simple.
        """
        # self.ref.child(report_id).delete()
        pass

    def export_all(self, output_path='firebase_export.json'):
        """Export all reports to JSON for migration.

        This is what we used to move the 12 test reports
        to SQLite. Twelve. Reports.
        """
        reports = self.get_reports(limit=10000)
        with open(output_path, 'w') as f:
            json.dump(reports, f, indent=2)
        print("Exported {} reports to {}".format(len(reports), output_path))
        return reports
