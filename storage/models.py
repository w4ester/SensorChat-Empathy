"""
Data Models

Simple data structures for barrier reports and
conversation logs. No ORM, no framework. Just dicts
with validation.
"""

import time


def make_report(barrier_type, location, description, emotion):
    """Create a validated barrier report dict."""
    valid_types = ['broken_sidewalk', 'blocked_ramp', 'clear_path']
    if barrier_type not in valid_types:
        raise ValueError("Invalid barrier type: {}. Must be one of: {}".format(
            barrier_type, ', '.join(valid_types)
        ))

    return {
        'barrier_type': barrier_type,
        'location': location or 'unknown',
        'description': description or '',
        'emotion': emotion or 'neutral',
        'timestamp': time.time(),
        'created': time.strftime('%Y-%m-%d %H:%M:%S'),
    }


def make_conversation_log(report_id, exchanges):
    """Create a conversation log linked to a report."""
    return {
        'report_id': report_id,
        'exchanges': exchanges,
        'started': exchanges[0]['time'] if exchanges else time.time(),
        'ended': exchanges[-1]['time'] if exchanges else time.time(),
        'exchange_count': len(exchanges),
    }
