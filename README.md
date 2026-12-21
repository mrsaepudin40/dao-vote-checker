# DAO Vote Checker

[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![Python 3](https://img.shields.io/badge/python-3-blue)](scripts/check.py) [![API key: not required](https://img.shields.io/badge/API%20key-not%20required-brightgreen)](reference/vote-rules.md)

Score a DAO governance proposal **before** you vote — proposer
accountability, discussion time, time left to vote, treasury
spend as a share of the whole treasury, recipient identity,
whether the executable calldata actually matches the proposal
text, timelock before execution, turnout against quorum, and
conflict-of-interest disclosure — with a **VOTE / VOTE WITH
CARE / DO NOT SUPPORT** verdict.

The dangerous proposal reads like a small grant and executes
like a treasury drain: calldata nobody compared with the text,
no timelock, an unknown recipient, and a rushed vote. This
checker catches that shape before your voting power signs it.

## Quick start

```bash
python3 scripts/check.py examples/sample-vote.json
python3 scripts/check.py examples/sample-careful.json
python3 scripts/check.py examples/sample-skip.json
```

Python 3 standard library only. No network, no API key, nothing to install.

## How it scores (0-100)

| Component | Points |
|---|---|
| Process (known proposer 8, discussion 7d+ 9, 2d+ left to vote 8) | 25 |
| Treasury exposure (spend <=1% of treasury = full, >25% = 0) | 25 |
| Execution safety (calldata matches text 12, timelock 48h+ 13) | 25 |
| Legitimacy (turnout vs quorum 15, conflict disclosed/none 10) | 25 |

**Hard blockers** force DO NOT SUPPORT (score capped at 20):
calldata that does not match the text, a single spend over 25%
of the treasury, an unknown treasury recipient, a binding
treasury/upgrade/parameter proposal with no timelock, an
unknown proposer asking for over 5% of the treasury, or a vote
that has already ended.

Verdicts: **VOTE** >= 75, **VOTE WITH CARE** >= 45 (suggested
spend capped at 5% of the treasury), otherwise **DO NOT
SUPPORT**.

See `reference/vote-rules.md` for the snapshot format and
`SKILL.md` for the agent workflow. Example snapshots and their
verified outputs live in `examples/`.

## License

MIT — see [LICENSE](LICENSE).
