# Vote rules — snapshot format and scoring

Build one JSON object per proposal. Read every field off the
actual proposal, forum thread, and executable payload — never
off the proposer's summary alone. When a field cannot be
verified, use the unsafe value (`false` / `null`), not a guess
in the proposal's favour. In particular, only set
`executable_calldata_matches_text` to `true` after someone has
actually decoded or simulated the payload and compared every
target, value, and call with the text.

## Fields

| Field | Meaning |
|---|---|
| `proposal_name` | Short label for the report |
| `proposal_type` | `treasury_grant`, `parameter_change`, `protocol_upgrade`, `signalling`, or `emergency` |
| `onchain_binding` | Passing executes on-chain (vs signalling only) |
| `proposer_known` | Proposer is a known, accountable contributor |
| `discussion_days` | Days of public discussion before the vote |
| `voting_days_left` | Days until voting closes (0 or less = ended) |
| `quorum_threshold_pct` | Quorum as % of voting supply |
| `turnout_so_far_pct` | Turnout so far, same % basis |
| `treasury_spend_usd` | Total treasury value the proposal spends, USD |
| `treasury_total_usd` | Whole treasury value, USD |
| `recipient_known` | Recipient verified; `null` if no recipient |
| `timelock_hours` | Hours between passing and execution; `null` if none |
| `executable_calldata_matches_text` | Payload decoded/simulated and matches the text; `null` if not compared |
| `conflict_of_interest_disclosed` | `true` disclosed, `false` exists but hidden, `null` none |

## Hard blockers (any one forces DO NOT SUPPORT, score capped at 20)

- Executable calldata does not match the proposal text.
- A single proposal spends over 25% of the treasury.
- Treasury recipient is unknown or unverified.
- Binding treasury grant, protocol upgrade, or parameter
  change with no timelock.
- Unknown proposer asking for over 5% of the treasury.
- Voting has already ended.

## Scoring (0-100)

- **Process (25):** known proposer 8; discussion 7d+ 9, 3d+ 6,
  1d+ 3; voting time left 2d+ 8, 1d+ 5, still open 2.
- **Treasury exposure (25):** no spend or <=1% of treasury 25,
  <=5% 18, <=10% 10, <=25% 4, over 25% 0.
- **Execution safety (25):** calldata matches text 12 (not
  compared 4, mismatch 0 + blocker; non-binding proposals get
  the points); timelock 48h+ 13, 24h+ 10, any timelock 5,
  none 0 (non-binding gets the points).
- **Legitimacy (25):** turnout vs quorum: reached 15, 70%+ of
  quorum 11, 40%+ 7, below 3; conflict disclosed or none 10,
  hidden conflict 0.

## Verdicts

- **VOTE** (score >= 75, no blockers): support as proposed,
  still re-read the executable payload.
- **VOTE WITH CARE** (score >= 45, no blockers): push to cap
  the spend at the suggested maximum (5% of the treasury),
  extend discussion, or add a timelock first.
- **DO NOT SUPPORT** (score < 45 or any blocker): vote no or
  abstain and say why in the forum; a legitimate proposal can
  survive a timelock and a decoded payload.

## Notes

- This checker scores a snapshot; it does not decode calldata,
  simulate execution, or prove an address is genuine. Verify
  recipient and payload on the explorer / simulator first.
- Emergency proposals are scored like any other: urgency is
  exactly when a mismatched payload slips through. If a real
  emergency cannot wait for a timelock, that is a deliberate
  human override, not a passing score.
- Turnout and quorum must use the same basis (both % of
  voting supply, or both % of delegated supply).
