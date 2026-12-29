# Inspect a single world

Run `python3.15 examples/trace.py second` from the root. Compare the observation hash, the two decision hashes and each score against the stress ledger for seed 60000. Change the selection to `primary` to study the first mechanism.

## Check one intervention decision

The [policy example](policy_decision.py) checks a supplied policy name before any draw. See the [runnable example](../docs/api/index.md#check-a-policy-name-supplied-by-a-caller) for a public history and a separate random stream.
