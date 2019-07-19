# Firebase Pain Log

## June 2019: Cold Starts
Connection establishment takes 2-4 seconds from cold.
In an empathy conversation, a 3-second pause after
"Let me save your report..." kills the moment.


## June 2019: Auth Rules
Got a security warning email from Google.
My rules were wide open (read/write = true).
Spent 4 hours writing proper auth rules.
Rules broke all my queries. Rewrote rules.
Broke different queries. Set rules back to open.
Got another email.

## June 2019: Offline Issues
Firebase needs internet. Testing on the Pi at a coffee
shop with spotty wifi means the database hangs.
Added try/except with JSON file fallback.
Now maintaining two storage backends for 12 records.

## July 2019: Billing Alert
Got a billing alert email.
Checked dashboard: hit the free tier connection limit.
Total data stored: 12 test reports.
Total data size: approximately 3 KB.
The billing alert was for 12 records.

## July 2019: The Emulator
Tried Firebase Local Emulator Suite.
Requires Java (another dependency).
Took 2 hours to set up.
Does not support all Realtime DB features.
Gave up after one day.

## July 2019: The SQLite Moment
Wrote sqlite_store.py in 20 minutes.
It is 40 lines. firebase_store.py is 60 (and growing).
SQLite requires no credentials, no internet, no auth rules,
no billing, no cold starts, no emulator, no Java.
Tests run in milliseconds. Works on the Pi.
Works offline. Works everywhere.

## Lesson
Firebase is great for real-time multi-user applications.
This is a single-user local tool. SQLite was always the right tool.
Boring is good. Boring works.
