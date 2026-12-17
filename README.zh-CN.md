# GitHub Developer DNA · 0.1.0

[English](README.md) · [查看成品示例](examples/expected-draft.md) · [对照评测](references/evaluation.md)

把一条公开、可查证的工程做法转化成可测试的 Skill 草稿。它不复制某个人，也不推测心理。智能体负责查阅并整理公开提交，Python 工具负责核对元数据和生成文件，不会自动抓取整个账号。

**样例**：micrograd 的[第一条提交](https://github.com/karpathy/micrograd/commit/ff25789ed7117ae26cda1b7954c7c9256778b75d)和[后续提交](https://github.com/karpathy/micrograd/commit/315a2cb3e2cf04837c5133008e8afdedc9db5a04)均关联 @karpathy。两次都对照 PyTorch 验证结果与梯度。由此提出一个可测试的推断：当两套实现遵循相同定义时，除了主结果，也要比对次要输出。不要照搬误差阈值。上游资料受[原项目 MIT 许可证](https://github.com/karpathy/micrograd/blob/315a2cb3e2cf04837c5133008e8afdedc9db5a04/LICENSE.md)约束。本示例不复制源码。

## 不写代码也能试
用 Codex 打开此目录，输入：“读取 SKILL.md，用 examples/micrograd.json 离线生成一份新草稿。用中文告诉我证据在哪、哪一条是推断、什么情况下不该用。”也可将整个目录作为 github-developer-dna 放进目标项目的 .agents/skills/，按[官方说明](https://learn.chatgpt.com/docs/build-skills)调用 $github-developer-dna。

## 复现
在项目根目录运行，需 Python 3.9 以上，无第三方依赖：
```sh
python3 scripts/compile.py examples/micrograd.json --out drafts
python3 scripts/compile.py examples/micrograd.json --verify --out checked
python3 -B -m unittest discover -s tests -v
```
第二条可选，联网核对 GitHub 公开元数据。生成位置为输出目录下的 compare-numeric-oracles/SKILL.md。重复运行请更换输出目录，不会覆盖已有成果。核验提交作者与文件名不代表推断正确。只处理经人工审读的清单；生成后不会自动安装或发布。[证据规范与局限](references/contract.md)

与将整个仓库转为技能的 [Repo-to-skill](https://github.com/AbinashBalaraman/repo-to-skill) 不同，这里只提炼一条能被验证或推翻的做法。尚未跑模型对照实验，不声称性能提升。

元数据只能确认提交关联的 GitHub 账号，不能证明由本人独立完成；须人工阅读差异并判断证据能说明什么。

## 许可证

本项目代码和文档采用 [MIT 许可证](LICENSE)。上游资料仍适用各自的许可证。
