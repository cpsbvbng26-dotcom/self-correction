"""Explicit-state model checking (BFS reachability) for workflow
specifications abstracted from the correspondence table:
Sophaxis overlay publication and self-correction registry.
This is exhaustive over the finite abstract state space defined here;
it does not verify any real implementation."""
import json
from collections import deque

def bfs(init, transitions):
    seen, q = {init}, deque([init])
    while q:
        s = q.popleft()
        for t in transitions(s):
            if t not in seen:
                seen.add(t); q.append(t)
    return seen

# --- Sophaxis: state = (doi, orcid, moderated, published, retained)
def soph_trans(s):
    doi, orcid, mod, pub, ret = s
    out = []
    if not doi: out.append((True, orcid, mod, pub, ret))
    if not orcid: out.append((doi, True, mod, pub, ret))
    if not mod: out.append((doi, orcid, True, pub, ret))
    if doi and orcid and mod and not pub:
        out.append((doi, orcid, mod, True, ret))
    return out  # manuscript retention is never set: overlay design

states = bfs((False,)*5, soph_trans)
inv1 = all((not pub) or (doi and orcid and mod) for doi, orcid, mod, pub, ret in states)
inv2 = all(not ret for *_, ret in states)
reach_pub = any(pub for *_, pub, ret in [(d,o,m,p,r) for d,o,m,p,r in states])
print(f"Sophaxis: {len(states)} reachable states; "
      f"published=>doi+orcid+moderated: {inv1}; never retained: {inv2}; "
      f"publication reachable: {reach_pub}")

# --- Self-correction registry: 5 statuses, deletion of a registered id
#     must make the check fail; 'standing' requires refutation procedure.
STATUSES = ['registered', 'standing', 'challenged', 'corrected', 'retracted']
def sc_trans(s):
    status, has_id, has_refutation, check_ok = s
    out = []
    i = STATUSES.index(status)
    for j in range(len(STATUSES)):
        if j != i:
            # entering 'standing' requires a refutation procedure
            if STATUSES[j] == 'standing' and not has_refutation:
                continue
            out.append((STATUSES[j], has_id, has_refutation, check_ok))
    if not has_refutation:
        out.append((status, has_id, True, check_ok))
    if has_id:  # deleting a registered identifier breaks the check
        out.append((status, False, has_refutation, False))
    return out

states2 = bfs(('registered', True, False, True), sc_trans)
inv3 = all(status != 'standing' or has_ref for status, _, has_ref, _ in states2)
inv4 = all(check_ok or not has_id for _, has_id, _, check_ok in states2)
all_statuses = {s for s, *_ in states2} == set(STATUSES)
print(f"Self-correction: {len(states2)} reachable states; "
      f"standing=>refutation procedure: {inv3}; "
      f"failed check only after id deletion: {inv4}; "
      f"all 5 statuses reachable: {all_statuses}")

# --- Verification-hub pinning: two repos, pin values in {0,1,2};
#     accepted commit is a function of pin only.
def vh_trans(s):
    pin_a, pin_b = s
    return [(a, b) for a in range(3) for b in range(3) if (a, b) != s]
states3 = bfs((0, 0), vh_trans)
commit = lambda pin: pin * 7919
inv5 = all(pin_a != pin_b or commit(pin_a) == commit(pin_b) for pin_a, pin_b in states3)
print(f"Verification-hub: {len(states3)} reachable states; equal pins=>equal commits: {inv5}")

result = {"sophaxis_states": len(states), "sophaxis_invariants": [inv1, inv2, reach_pub],
          "self_correction_states": len(states2), "self_correction_invariants": [inv3, inv4, all_statuses],
          "verification_hub_states": len(states3), "verification_hub_invariant": inv5}
json.dump(result, open('results/modelcheck.json', 'w'), indent=2)
assert all([inv1, inv2, reach_pub, inv3, inv4, all_statuses, inv5])
print("All model-check invariants hold over the abstract state spaces.")
