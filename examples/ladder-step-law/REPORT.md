# Ladder step law
**Status: PROVEN** (round 1; checker PASS; checker's Python checks re-run, all True).

Script: 0 failures for 2 <= k < 200000. At k = 1 the law fails (d(2) = 1 vs d(1) = 0; d(3) = 2 vs 4u(1) = 4) because u(3) is a seed value, so it starts at k = 2.

Proof: for k >= 2 the recursion applies at 2k, 2k+1, 2k+2 (all >= 4).
- d(2k) = 4u(k) - (2u(k) + u(k+1)) = 2u(k) - u(k+1) = d(k).
- d(2k+1) = 2(2u(k) + u(k+1)) - 2u(k+1) = 4u(k).

Checker: PASS, no gap. Checks run: base-case arithmetic, first values u(4..8), direct test k = 2..4999.
Cost: prover 50,706 tokens, checker 57,463 tokens, script about 1 s.
