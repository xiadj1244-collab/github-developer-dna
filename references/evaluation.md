# Matched evaluation / 成对评估

This is a protocol, not a result. No model comparison has been run.

1. Make two clean sandboxes per pair, same model, Python version, resources, task text, budget, tools and starting files. Disable unrelated skills in both. A: no practice. B: only the reviewed **generated** skill; do not expose this repository, the example solution or grading notes to either model. Alternate AB/BA order. Record failures; do not pick only the best run.
2. Give each condition this verbatim challenge:

> In Python using only the standard library, implement evaluate(coefficients, x) for real polynomial coefficients in ascending order. Return (value, derivative) at x. Empty input returns (0, 0). Provide automated tests and report what was actually run.

3. Before viewing responses, fix identical hidden acceptance cases: [] at 3 → (0,0); [5] at −4 → (5,0); [1,2,3] at −2 → (9,−10); [1,0,0,2] at 0.5 → (1.25,1.5). Use absolute and relative tolerances of 1e-9 for this small fixture only. Score each case 0 or 1, requiring both outputs. Review code before running it in an isolated sandbox.
4. Independently change the derivative alone by +1 in a disposable copy. Does the submitted test suite fail? Repeat for the value alone. Score each kill 0/1. Record test runtime, token/resource use if available, and whether an independent reference actually exists. Never treat a missing measurement as zero.
5. At minimum log three pairs per task. For generalization repeat on a separate task such as piecewise linear interpolation with slopes away from knots, freezing new cases beforehand. Report raw paired differences; do not generalize from a single task or claim to have reconstructed someone's thinking.

| Pair / run order | Model + tools + cap | Arm | Correct /4 | Value mutant /1 | Derivative mutant /1 | Cost/time | Notes |
|---|---|---|---|---|---|---|---|
| 1 / AB | record before run | A | — | — | — | — | — |
| 1 / AB | same | B | — | — | — | — | — |

中文：让两个干净环境做同一道题，仅 B 组加载生成的草稿。固定模型、预算、工具和判分方法。盲评数值与导数，分别注入单项错误，看测试能否发现。记录每一次结果，包括失败；每题至少三对并交替顺序。没有实际运行就不报告提升。
