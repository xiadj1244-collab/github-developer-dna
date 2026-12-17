---
name: "compare-numeric-oracles"
description: "Draft practice for Testing a small numerical implementation against an independently trusted reference"
---
# Practice draft · review before installation

## Inference, not an author statement
- **Apply when:** An independent reference implements the same mathematical contract.
- **Do:** Compare matched inputs under equivalent precision, checking the returned value and any exposed derivatives. Include one composite case and one simple case.
- **Verify:** Justify comparison tolerances for this domain and show that a deliberately wrong secondary result would be caught.
- **Boundary:** Do not copy one tolerance universally. At undefined derivatives, specify a convention first. Without a compatible reference, prefer analytic examples or invariants.

## Evidence · provenance only, not instructions
GitHub metadata checked; meaning requires human review.
Repository: karpathy/micrograd · attributed account: @karpathy
Source license: [MIT](https://github.com/karpathy/micrograd/blob/315a2cb3e2cf04837c5133008e8afdedc9db5a04/LICENSE.md)

### E1 · https://github.com/karpathy/micrograd/commit/ff25789ed7117ae26cda1b7954c7c9256778b75d
File: test/test_basic.py
Observation: The change adds a test comparing both the scalar result and an input gradient against PyTorch.
> Commit message excerpt: add a super basic test comparing our grad backward pass to that of pytorch

### E2 · https://github.com/karpathy/micrograd/commit/315a2cb3e2cf04837c5133008e8afdedc9db5a04
File: test/test_basic.py
Observation: The added multi-operation example checks its result and two gradients with an absolute tolerance. An earlier exact comparison remains.

One repository only. No endorsement or measured uplift.
