# Firebase Pain Log

A running log of everything that went wrong with Firebase
for this project. Keeping this as a reminder to myself.

## May 2019: Setup
- Created Firebase project in the console
- Downloaded service account key JSON
- Added firebase-admin to requirements
- First write to Realtime DB worked
- Thought: "This was easy!"

## June 2019: Cold Starts
- Connection establishment takes 2-4 seconds from cold
- In an empathy conversation, a 3-second pause after
  "Let me save your report..." kills the moment
- Tried connection pooling. Marginal improvement.
- The real problem: Firebase SDK initializes on import

## June 2019: Auth Rules
- Got a security warning email from Google
- My rules were wide open (read/write = true)
- Spent 4 hours writing proper auth rules
- Rules broke all my queries
- Rewrote rules. Broke different queries.
- Set rules back to open. Got another email.

## July 2019: Billing Alert
- Got a billing alert email
- Thought I had been hacked
- Checked dashboard: hit the free tier connection limit
- Total data stored: 12 test reports
- Total data size: approximately 3 KB
- The billing alert was for 12 records

## July 2019: Offline
- Tried running on the Pi at a coffee shop
- WiFi was spotty
- Firebase SDK hangs when connection drops mid-write
- Added try/except with JSON file fallback
- Now maintaining two storage backends for 12 records

## July 2019: The Emulator
- Tried Firebase Local Emulator Suite
- Requires Java (another dependency)
- Took 2 hours to set up
- Does not support all Realtime DB features
- Gave up after one day

## August 2019: The SQLite Moment
- Wrote sqlite_store.py in 20 minutes
- It is 40 lines of code
- firebase_store.py is 180 lines
- SQLite requires:
  - No credentials
  - No internet
  - No auth rules
  - No billing
  - No cold starts
  - No emulator
  - No Java
- Tests run in milliseconds
- Works on the Pi
- Works offline
- Works everywhere

## August 2019: Migration
- Wrote migrate_firebase_to_sqlite.py
- It migrated 12 records
- Removed firebase-admin from requirements
- Left firebase_store.py in the repo as a monument

## Lesson
Firebase is great for real-time multi-user applications
with web and mobile clients that need live sync.

This is a single-user local tool that logs accessibility
reports. SQLite is the right tool. It was always the
right tool. I just did not see it because Firebase is
trendy and SQLite is boring.

Boring is good. Boring works.
