---
name: sharp-math
description: Work one sharp math claim efficiently - state it exactly, let a script test it first, then a prove-and-check loop where a separate agent checks every step, ending in a saved report with a plain status. Use when asked to prove, check, test or "find out if" a specific math statement holds.
---

# sharp-math

Three rules make this cheap: **one claim per run, code does the arithmetic, a separate checker catches dead ends early.**

## 0. Run folder
`./math-runs/<slug>/` unless the user names another place. All files below go there.

## 1. Claim (CLAIM.md)
- One statement, exact, with every symbol defined. No "and also": a second idea is a second run.
- Note where the claim came from (a paper, a conjecture, an earlier run).
- Use the user's own terms and label things for what they are.

## 2. Prereg (PREREG.txt), written before any run
- What the script will check, on what range.
- What result kills the claim, and what result only weakens it.

## 3. Compute first (check.py)
- A short Python script that tests the claim exhaustively on small cases and prints exact values (integers / fractions.Fraction, never rounded floats).
- Run it at low priority (`nice -n 20 python3 check.py`) with a time limit. Save its output to OUTPUT.txt.
- Counterexample found: stop and report it. A dead claim is a result. Go to step 5.
- If the claim survives, also print the small cases a proof will need (base cases, where the pattern starts).

## 4. Prove-and-check loop (at most 3 rounds)
Each round, two agents, launched one after the other:
1. **Prover**: gets CLAIM.md, OUTPUT.txt and (from round 2) the checker's last verdict. It replies with the proof, every step numbered and tagged [computation] (a script can check it) or [argument].
2. **Checker**: a fresh agent that gets ONLY the claim and the proof text, never the prover's reasoning or your own opinion. It replies `PASS` or `GAP at step k: <what fails>`, plus a one-line Python check for each computation step.
- Run the checker's Python checks yourself. A failed check counts as a GAP.
- PASS with all checks true: PROVEN. GAP: next round, focused on that gap. After 3 rounds: CHECKED (script-verified only), with the gap stated.

## 5. Report (REPORT.md)
- Status, stated plainly: PROVEN / CHECKED (range) / DEAD (counterexample) / OPEN.
- The claim, the script result, the proof (if any), the checker's verdict, token cost, file list.

## Don'ts
- Don't stop to ask questions mid-run.
- Don't reason through arithmetic in chat: put it in the script.
- Don't add a new idea to a running agent: new idea, new run.
