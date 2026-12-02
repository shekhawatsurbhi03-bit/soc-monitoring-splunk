"""Offline defensive triage of a deliberately synthetic CSV; no network actions."""
from collections import Counter, defaultdict
import csv
from datetime import datetime
from pathlib import Path

path = Path(__file__).parent / 'data' / 'authentication_events.csv'
with path.open(newline='') as stream:
    rows = list(csv.DictReader(stream))
assert rows and all(r['outcome'] in {'success', 'failure'} for r in rows)
assert len({tuple(r.values()) for r in rows}) == len(rows), 'duplicate event'
rows.sort(key=lambda r: r['time_utc'])
def timestamp(r): return datetime.fromisoformat(r['time_utc'].replace('Z', '+00:00'))
by_source = defaultdict(list)
for r in rows: by_source[r['source']].append(r)
print('SYNTHETIC AUTHENTICATION TRIAGE | Offline training exercise')
print('Events:', len(rows))
print('Outcomes:', dict(sorted(Counter(r['outcome'] for r in rows).items())))
print('Unique accounts:', len({r['account'] for r in rows}))
print('Window:', rows[0]['time_utc'], 'to', rows[-1]['time_utc'])
print('\nSource summary (failures / successes / distinct failed accounts)')
for source, events in sorted(by_source.items()):
    failed = [r for r in events if r['outcome'] == 'failure']
    success = [r for r in events if r['outcome'] == 'success']
    accounts = {r['account'] for r in failed}
    print(f'{source}: {len(failed)} / {len(success)} / {len(accounts)}')
    if len(accounts) >= 2:
        print('  Multi-account failure cluster; review chronology and surrounding context.')
        for r in success:
            earlier = [f for f in failed if f['account'] == r['account'] and timestamp(f) < timestamp(r)]
            if earlier:
                delta = int((timestamp(r)-timestamp(earlier[-1])).total_seconds())
                print(f"  Success after prior same-account failure: {r['account']} at {r['time_utc']} ({delta}s after last failure).")
        print('  Events:')
        for r in events:
            print(f"    {r['time_utc']} {r['account']} {r['outcome']}")
