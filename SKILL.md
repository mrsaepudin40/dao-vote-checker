---
name: dao-vote-checker
description: Score a DAO governance proposal before voting — proposer accountability, discussion time, voting time left, treasury spend as a share of the treasury, recipient identity, executable calldata vs proposal text, timelock, turnout vs quorum, and conflict-of-interest disclosure — with a VOTE, VOTE WITH CARE, or DO NOT SUPPORT verdict. No network, no API key.
summary: Check what a DAO proposal actually executes, and what share of the treasury it spends, before you vote.
version: 1.0.0
tags: [dao, governance, voting, treasury, timelock, quorum, calldata, proposal]
keywords: [dao proposal risk, treasury drain proposal, calldata mismatch, no timelock governance, quorum check]
use_cases:
  - Decide whether a DAO proposal deserves a yes vote
  - Catch executable calldata that differs from the proposal text
  - Cap a treasury grant at a sane share of the treasury
  - Reject rushed, no-timelock upgrades from unknown proposers
docs_url: https://github.com/mrsaepudin40/dao-vote-checker
---

# DAO Vote Checker

Score a DAO governance proposal **before** voting: proposer
accountability, discussion time, voting time left, treasury
spend as a share of the whole treasury, recipient identity,
executable calldata vs the proposal text, timelock, turnout
against quorum, and conflict-of-interest disclosure — scored
0 to 100, verdict **VOTE**, **VOTE WITH CARE**, or **DO NOT
SUPPORT**.

Use on every binding proposal, especially treasury grants and
protocol upgrades. Do NOT use it as a calldata decoder: it
scores a snapshot you supply, it does not decode the
executable payload or prove the recipient address is genuine.

## What this skill does NOT do

It never connects a wallet, votes, or calls an RPC. The agent
reads the proposal, the forum discussion, and the executable
payload first (ideally simulating it) and compares calldata
with the text; the checker only scores that snapshot. Any hard
blocker means DO NOT SUPPORT, whatever the proposal promises.

## Requirements

Python 3, terminal, read/write access. No network, no API
key, nothing to install. `scripts/check.py` is standard
library only.

## Workflow

### 1. Read the proposal and build the snapshot
From the proposal page, forum thread, and governance contract,
build one JSON object per `reference/vote-rules.md`:
`proposal_name`, `proposal_type`, `onchain_binding`,
`proposer_known`, `discussion_days`, `voting_days_left`,
`quorum_threshold_pct`, `turnout_so_far_pct`,
`treasury_spend_usd`, `treasury_total_usd`, `recipient_known`
(null if no recipient), `timelock_hours` (null if none),
`executable_calldata_matches_text` (null if not compared),
and `conflict_of_interest_disclosed` (null if none exists).

### 2. Run the checker
`python3 scripts/check.py examples/sample-vote.json`

### 3. Act on the verdict
VOTE: vote as proposed, still re-read the executable payload.
VOTE WITH CARE: push to shrink the spend to the suggested
maximum (5% of the treasury), extend discussion, or add a
timelock before supporting. DO NOT SUPPORT: vote no or
abstain; any hard blocker means DO NOT SUPPORT regardless of
score.

## Examples
`examples/sample-vote.json`, `sample-careful.json`, and
`sample-skip.json`, each with its verified
`sample-report-*.json` output.
