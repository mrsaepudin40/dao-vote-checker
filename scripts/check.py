#!/usr/bin/env python3
"""Score a DAO governance proposal before voting. Stdlib only, no network."""
import json, sys

def score(s):
    blockers=[]; notes=[]
    spend=float(s.get("treasury_spend_usd") or 0)
    treasury=float(s.get("treasury_total_usd") or 0)
    share=(spend/treasury*100) if treasury>0 else (100.0 if spend>0 else 0.0)
    binding=bool(s.get("onchain_binding"))
    ptype=s.get("proposal_type","signalling")
    # Process 25
    process=0
    if s.get("proposer_known"): process+=8
    else: notes.append("Proposer is not a known, accountable contributor.")
    d=float(s.get("discussion_days") or 0)
    process+= 9 if d>=7 else 6 if d>=3 else 3 if d>=1 else 0
    if d<3: notes.append(f"Only {d:g} day(s) of discussion before the vote.")
    left=float(s.get("voting_days_left") or 0)
    process+= 8 if left>=2 else 5 if left>=1 else 2 if left>0 else 0
    if left<=0: blockers.append("Voting has already ended.")
    # Treasury exposure 25
    if spend<=0: exposure=25
    elif share<=1: exposure=25
    elif share<=5: exposure=18
    elif share<=10: exposure=10
    elif share<=25: exposure=4
    else: exposure=0
    if spend>0: notes.append(f"Treasury spend is {share:.2f}% of the treasury (${spend:,.0f} of ${treasury:,.0f}).")
    # Execution safety 25
    matches=s.get("executable_calldata_matches_text")
    if not binding: calldata=12
    elif matches is True: calldata=12
    elif matches is None: calldata=4; notes.append("Executable calldata was not compared with the proposal text.")
    else: calldata=0; blockers.append("Executable calldata does NOT match the proposal text.")
    tl=s.get("timelock_hours")
    if not binding: timelock=13
    elif tl is None or float(tl)<=0:
        timelock=0; notes.append("No timelock between passing and execution.")
        if ptype in ("treasury_grant","protocol_upgrade","parameter_change"):
            blockers.append(f"Binding {ptype} with no timelock.")
    else:
        tl=float(tl); timelock=13 if tl>=48 else 10 if tl>=24 else 5
    execution=calldata+timelock
    # Legitimacy 25
    quorum=float(s.get("quorum_threshold_pct") or 0)
    turnout=float(s.get("turnout_so_far_pct") or 0)
    ratio=(turnout/quorum) if quorum>0 else 1.0
    legitimacy= 15 if ratio>=1 else 11 if ratio>=0.7 else 7 if ratio>=0.4 else 3
    if ratio<0.4: notes.append(f"Turnout so far is only {ratio*100:.0f}% of quorum.")
    coi=s.get("conflict_of_interest_disclosed")
    if coi is False:
        notes.append("A conflict of interest exists but was not disclosed.")
    else:
        legitimacy+=10
    if spend>0 and s.get("recipient_known") is not True:
        blockers.append("Treasury recipient is unknown or unverified.")
    if share>25:
        blockers.append(f"Single proposal spends {share:.1f}% of the treasury (>25%).")
    if spend>0 and share>5 and not s.get("proposer_known"):
        blockers.append("Unknown proposer asking for >5% of the treasury.")
    total=process+exposure+execution+legitimacy
    if blockers: total=min(total,20)
    verdict="VOTE" if total>=75 and not blockers else "VOTE WITH CARE" if total>=45 and not blockers else "DO NOT SUPPORT"
    return {
        "proposal_name": s.get("proposal_name","unnamed"),
        "proposal_type": ptype,
        "score": total,
        "verdict": verdict,
        "treasury_share_pct": round(share,2),
        "suggested_max_spend_usd": round(treasury*0.05,2) if treasury>0 else None,
        "components": {"process":process,"treasury_exposure":exposure,"execution_safety":execution,"legitimacy":legitimacy},
        "hard_blockers": blockers,
        "notes": notes,
    }

def main():
    if len(sys.argv)!=2:
        print("usage: python3 scripts/check.py <snapshot.json>"); return 2
    with open(sys.argv[1]) as f: snap=json.load(f)
    print(json.dumps(score(snap),indent=2)); return 0

if __name__=="__main__":
    raise SystemExit(main())
