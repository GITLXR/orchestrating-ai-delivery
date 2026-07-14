# Orchestrating AI Delivery

A Codex skill for deploying a token-aware virtual AI delivery team. It selects a lean, standard, or strict topology, creates role threads only with explicit authorization, routes work through project artifacts, detects stalled dispatches, and collapses roles when coordination costs outweigh independence.

适用于希望用多个 Codex 任务承担业务、产品、技术、开发、测试和验收职责，同时控制 Token 与交接成本的项目。

## Install with Codex

After publishing this folder to GitHub, ask Codex:

```text
Use $skill-installer to install https://github.com/OWNER/REPO/tree/main/skills/orchestrating-ai-delivery
```

Replace `OWNER/REPO` with the published repository. Start a new Codex task after installation.

## Manual installation

Copy `skills/orchestrating-ai-delivery` to:

```text
~/.codex/skills/orchestrating-ai-delivery
```

On Windows PowerShell:

```powershell
Copy-Item -Recurse .\skills\orchestrating-ai-delivery "$HOME\.codex\skills\"
```

On macOS or Linux:

```bash
mkdir -p ~/.codex/skills
cp -R skills/orchestrating-ai-delivery ~/.codex/skills/
```

## Use

```text
Use $orchestrating-ai-delivery to deploy a token-efficient AI delivery team for this project. I authorize creating the required Codex tasks.
```

中文示例：

```text
使用 $orchestrating-ai-delivery 为当前项目部署 AI 虚拟团队。优先控制 Token 消耗；我授权你创建必要的独立任务。
```

The skill defaults to a lean topology. If Codex thread-management tools are unavailable, it produces role prompts and a manual handoff sequence instead.

## Repository layout

```text
skills/orchestrating-ai-delivery/
  SKILL.md
  agents/openai.yaml
  scripts/init_team.py
  references/operating-modes.md
  assets/templates/*.md.tpl
```

`SKILL.md` contains the compact orchestration workflow. Detailed mode selection is loaded on demand. The initializer creates lightweight `.ai-team` project state without overwriting existing state.

## Requirements

- A Codex environment with skill support
- Python 3 for deterministic project-state initialization
- Thread-management tools for automatic task creation and routing; otherwise use the built-in manual fallback

## Publishing

Create a GitHub repository and upload the contents of this directory to its root. Add an open-source license before public distribution; MIT is a common permissive choice.
