# CLAUDE.md

本仓库的 Agent 规则统一写在 [AGENTS.md](AGENTS.md)，下面这行会把它导入 Claude Code 的上下文：

@AGENTS.md

## Claude Code 补充说明

- 只改 `AGENTS.md`，不要把规则重复写进本文件，避免两份内容不同步。
- 运行环境是 Windows + PowerShell。路径用正斜杠或加引号的反斜杠；串联命令时，PowerShell 5 不支持 `&&`，用 `;` 加 `$LASTEXITCODE` 判断。
- 出人物图时先读 `.agents/skills/character-portrait/SKILL.md`。
