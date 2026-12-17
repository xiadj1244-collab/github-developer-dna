# GitHub Developer DNA · 0.1.0

[简体中文](README.zh-CN.md) · [Example output](examples/expected-draft.md) · [Evaluation](references/evaluation.md)

Turn one documented engineering decision into a testable, reviewable skill draft. Not a clone of a developer. The agent reads public sources and authors a manifest; the Python compiler does not autonomously crawl accounts or generate claims.

**Example:** two [early](https://github.com/karpathy/micrograd/commit/ff25789ed7117ae26cda1b7954c7c9256778b75d) [changes](https://github.com/karpathy/micrograd/commit/315a2cb3e2cf04837c5133008e8afdedc9db5a04) attributed to @karpathy in micrograd compare results and gradients with PyTorch. Our proposed transfer: check secondary outputs against an independent reference where contracts align. Not a universal tolerance rule. The original repository's [MIT license](https://github.com/karpathy/micrograd/blob/315a2cb3e2cf04837c5133008e8afdedc9db5a04/LICENSE.md) governs upstream materials. No source code is reproduced.

## Try it
Open this folder in Codex and ask: “Read SKILL.md. Use examples/micrograd.json to build an offline draft in a fresh directory. Explain when the proposed rule fails.” Alternatively, install the folder as github-developer-dna under your project's .agents/skills/ and invoke $github-developer-dna. See [skill documentation](https://learn.chatgpt.com/docs/build-skills).

Python 3.9+, standard library. In the repository root:
```sh
python3 scripts/compile.py examples/micrograd.json --out drafts
python3 scripts/compile.py examples/micrograd.json --verify --out checked
python3 -B -m unittest discover -s tests -v
```
The second command is optional and contacts only public GitHub metadata endpoints. Use a new output directory for each run. Review the resulting compare-numeric-oracles/SKILL.md; nothing is installed or published automatically. Only use trusted, reviewed manifests. Read [limitations](references/contract.md).

[Repo-to-skill](https://github.com/AbinashBalaraman/repo-to-skill) converts a repository into a portable skill. This project instead asks what a specific change supports about one practice and how to test its transfer. No performance gains are claimed.

Metadata links a commit to a GitHub account, not necessarily a sole human author. Read the diff and interpret the evidence manually.

## License

Project code and documentation are available under the [MIT License](LICENSE). Upstream materials retain their own licenses.
