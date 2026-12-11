# AgentInvariant

**Trust the execution, not just the answer.**

An experimental open-source CLI for checking AI agent tool traces against operational rules, offline. Python 3.10+, no dependencies or API keys.

## Quick start

```sh
git clone https://github.com/g8941819-ui/agentinvariant.git
cd agentinvariant
python agentinvariant.py examples/pass.json examples/policy.json
python agentinvariant.py examples/fail.json examples/policy.json
```

Exit codes: 0 = pass, 1 = violations, 2 = invalid input.

## Policy rules

- required: tool names that must occur
- forbidden: tool names that must not occur
- before: successful prerequisite tool calls before specified actions
- max_calls: maximum occurrences per tool

Events use a tool string and optional success boolean. See examples/policy.json for a sample policy.

## Tests

```sh
python -m unittest discover -s tests -v
```

## Limitations

This prototype checks supplied logs only. A prior successful approval applies to all later matching actions; it is not transaction-bound. It does not capture traces, verify external state, authenticate approvals, or prevent live actions. Do not use as a security enforcement boundary. Remove sensitive data from logs before sharing.

## Early testers wanted

Are you building AI agents? Try the examples with your own sanitized traces and tell us which rules or integrations you need. Open an issue with feedback: https://github.com/g8941819-ui/agentinvariant/issues

MIT licensed.
