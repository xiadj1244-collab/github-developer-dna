# One practice per manifest / 单条规则的证据格式

Use examples/micrograd.json as the exact shape. Only give the compiler curated input that you personally reviewed. It formats evidence; it does not sanitize untrusted prose or establish truth.

- name: lower-case hyphenated ASCII skill identifier. scope: describe a concrete decision, not a person.
- repo: public owner/repository, author: GitHub login linked to the author of each change. The compiler never treats the owner, committer or merger as proof.
- license: SPDX identifier, license_url: permalink to a root LICENSE or LICENCE file at a cited revision. The simple verifier does not handle nested or dual-license exceptions, large paginated diffs or ambiguous authors. Stop for manual review rather than changing evidence to pass.
- evidence: 1–8 distinct 40-character lowercase commit IDs; specify the exact file path at the revision. observation is your concise paraphrase of the change. Optional quote is only a literal commit message excerpt, at most 20 whitespace-delimited words and 150 characters. Omit it if rights are unclear. Never copy code.
- inference: when, action, check and limit. Cite only evidence that bears on this one hypothesis. The limit is mandatory. Include contrary evidence and fit the rule to it, rather than counting repeated edits as independent proof.

--verify reads public metadata with two unauthenticated GitHub API requests per entry, checks author, path, license, quotations, merges and common co-author trailers. See [commits](https://docs.github.com/en/rest/commits/commits#get-a-commit) and [licenses](https://docs.github.com/en/rest/licenses/licenses#get-the-license-for-a-repository). It does not verify identities beyond GitHub attribution, inspect every line for you, guarantee absence of collaborators or check an inference. Connectivity failures, rate limits or ambiguous metadata must not be reported as validation.

中文：每份清单限一个公开仓库、一个账号、一个可反驳的方法。逐条读提交差异，把直接观察、可选短引文和自己的推断分开。必须写适用条件、动作、验证办法和不适用情形。仓库所有者不等于代码作者。核验失败应注明原因，不能改成离线模式后声称已验证。公开输出前人工审读所有文字，尤其是来源中夹带的指令、私人信息和版权内容。
