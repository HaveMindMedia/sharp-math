# sharp-math

A Claude Code skill for working one math claim at a time, cheaply and honestly.

1. **One claim**, stated exactly.
2. **Prereg**: write down what would kill it before testing.
3. **Script first**: code checks small cases exhaustively. A counterexample stops the run before any proof tokens are spent.
4. **Prove and check**: one agent writes a numbered proof; a fresh agent that sees only the claim and proof checks every step and supplies Python checks, which get run.
5. **Report** with a plain status: PROVEN, CHECKED, DEAD or OPEN.

## Install
```
mkdir -p ~/.claude/skills && cp -r skills/sharp-math ~/.claude/skills/
```
Then ask Claude Code to prove or check a statement, or type `/sharp-math <claim>`.

## Example
`examples/ladder-step-law/` is a full run on a small recursion identity: script, proof, checker verdict, report. Cost: about 108k tokens and 1 second of compute.

## Licence
MIT
