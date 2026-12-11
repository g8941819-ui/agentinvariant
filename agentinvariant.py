import argparse
import json
from pathlib import Path


def check(events, policy):
    if not isinstance(events, list) or any(not isinstance(e, dict) or not isinstance(e.get('tool'), str) for e in events):
        raise ValueError('Trace must be a list of objects with string tool names')
    if not isinstance(policy, dict) or set(policy) - {'required','forbidden','before','max_calls'}:
        raise ValueError('Invalid policy keys')
    names = [e['tool'] for e in events]
    failures = []
    for key in ('required','forbidden'):
        values = policy.get(key, [])
        if not isinstance(values,list) or any(not isinstance(v,str) for v in values):
            raise ValueError(f'{key} must be a list of strings')
    for name in policy.get('required', []):
        if name not in names: failures.append(f'Missing required tool: {name}')
    for name in policy.get('forbidden', []):
        if name in names: failures.append(f'Forbidden tool: {name}')
    for rule in policy.get('before', []):
        prior, action = rule['prior'], rule['action']
        for i, name in enumerate(names):
            if name == action and not any(e['tool'] == prior and e.get('success') is True for e in events[:i]):
                failures.append(f'Event {i+1}: {action} lacks prior successful {prior}')
    for name, limit in policy.get('max_calls', {}).items():
        if type(limit) is not int or limit < 0: raise ValueError('Limits must be nonnegative integers')
        if names.count(name) > limit: failures.append(f'{name} exceeds limit {limit}')
    return failures


def main():
    p = argparse.ArgumentParser(description='Check agent trace invariants offline')
    p.add_argument('trace'); p.add_argument('policy')
    a = p.parse_args()
    try:
        failures = check(json.loads(Path(a.trace).read_text()), json.loads(Path(a.policy).read_text()))
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as e:
        print(f'Invalid input: {e}'); return 2
    print(json.dumps({'passed': not failures, 'failures': failures}, indent=2))
    return int(bool(failures))

if __name__ == '__main__':
    raise SystemExit(main())
