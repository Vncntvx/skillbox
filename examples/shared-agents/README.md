# 共享 AGENTS.md 开头

本目录提供一份供其他仓库复用的 `AGENTS.md` 开头，包含文档查询、工程原则和提交信息三节。文件名为 `AGENTS.example.md`，供复制到其他仓库使用。

## 使用方式

1. 将 `AGENTS.example.md` 的内容置于目标仓库 `AGENTS.md` 的开头。
2. 根据目标仓库调整：
   - 若没有 `find-docs` skill，替换 `Documentation Lookup` 一节或删除该节。
   - `Engineering Principles` 和 `Commit Messages` 可直接沿用；根据团队习惯调整 scope 示例和提交语言。
3. 在后续内容中补充项目背景、安装与测试命令、目录结构、约定、验证步骤和边界。

## 内容

- `Documentation Lookup`：涉及库、框架、CLI 或迁移问题时，先通过 `find-docs` skill 查询当前文档，再回答或实现。
- `Engineering Principles`：按 YAGNI、现有代码、标准库、平台能力、已安装依赖、单行实现的顺序选择最小方案，同时保留验证、错误处理、安全、无障碍、数据保护和真实边界。
- `Commit Messages`：采用 Conventional Commits 衍生格式，emoji 位于 type/scope 之后，正文用项目符号记录变更、测试和决策。

## 让多个 agent 共用

`AGENTS.md` 是共享入口。不同 agent 的原生文件名不同，优先通过配置或导入指向它，避免维护多份正文。

| Agent | 接入方式 |
| --- | --- |
| Codex、OpenCode、Cursor | 直接读取仓库根目录的 `AGENTS.md` |
| GitHub Copilot | 云端 agent、CLI、VS Code Chat 和代码审查读取 `AGENTS.md`；GitHub.com 的 Copilot Chat 仍使用 `.github/copilot-instructions.md` |
| Claude Code | v2.1.277+ 在没有 `CLAUDE.md` 或 `CLAUDE.local.md` 时读取 `AGENTS.md`；旧版本或需要 Claude 专属说明时，用只含 `@AGENTS.md` 的 `CLAUDE.md` 引入 |
| Gemini CLI | 默认读 `GEMINI.md`；在 `.gemini/settings.json` 的 `context.fileName` 中加入 `AGENTS.md` |
| Aider | 在 `.aider.conf.yml` 中设置 `read: AGENTS.md` |

具体行为以各 agent 当前版本文档为准。

### 适配文件示例

Claude Code 的 `CLAUDE.md`：

```markdown
@AGENTS.md
```

Gemini CLI 的 `.gemini/settings.json`：

```json
{
  "context": {
    "fileName": ["AGENTS.md", "GEMINI.md"]
  }
}
```

Aider 的 `.aider.conf.yml`：

```yaml
read: AGENTS.md
```

## 维护

- 目标仓库的安装命令、测试命令、目录结构或关键约定变化时，更新 `AGENTS.md` 中对应的项目内容。
- 这三节通用规则在多个仓库间尽量保持一致，项目差异写入各自 `AGENTS.md` 的后续章节。
- 根 `AGENTS.md` 与示例中的 `Commit Messages` 规则保持同步。
- 定期删除过时规则，避免文件演变为规则堆。

## 参考

- [AGENTS.md 开放格式](https://agents.md/)
- [Claude Code memory 文档](https://code.claude.com/docs/en/memory)
- [Gemini CLI context 配置](https://geminicli.com/docs/cli/gemini-md/)
- [GitHub Copilot 自定义指令](https://docs.github.com/en/copilot/how-tos/custom-instructions/adding-repository-custom-instructions-for-github-copilot)
- [Aider YAML 配置](https://aider.chat/docs/config/aider_conf.html)
