# Skillbox

Skillbox 是一个个人维护的 Agent Skills 仓库，`skills/` 下的每个目录对应一个 skill，既有自主编写的，也有开源收录和二次修改的。所有 skill 遵循 [Agent Skills 开放规范](https://agentskills.io/specification)，可由 Claude Code、OpenCode 等兼容 agent 加载。

## 目录结构

```text
skillbox/
├── AGENTS.md
├── LICENSE
├── README.md
├── SOURCES.md                 # 第三方 skill 来源与更新记录
├── .gitignore
├── examples/
│   └── shared-agents/         # 多 agent 共享的 AGENTS.md 开头
│       ├── AGENTS.example.md
│       └── README.md
└── skills/
    ├── academic-figure/       # 生成、审查和导出学术图件
    │   ├── SKILL.md
    │   ├── LICENSE            # Apache-2.0
    │   ├── references/
    │   ├── scripts/
    │   └── tests/
    ├── skill-check/           # 校验 skill 是否符合规范
    │   ├── SKILL.md
    │   └── scripts/validate.py
    ├── find-docs/             # 检索库和框架的最新文档
    │   └── SKILL.md
    ├── code-doc-humanizer/    # 改写技术文档和代码注释
    │   ├── SKILL.md
    │   ├── evals/             # 行为评估用例
    │   └── references/        # 按需加载的详细模式与示例
    ├── humanizer/             # 改写英文散文，去除 AI 写作腔调
    │   ├── SKILL.md
    │   └── references/        # 26 条模式与示例
    ├── grilling/              # 用户显式触发，用提问轮次打磨方案并沉淀术语/ADR
    │   ├── SKILL.md
    │   └── references/        # 词汇表与 ADR 格式
    ├── python-tooling/        # Python 环境、依赖、lint、格式化与类型检查
    │   ├── SKILL.md           # 按任务和项目配置选择工具
    │   ├── LICENSE            # MIT
    │   └── references/        # uv、Ruff 和 ty 的操作指南
    └── <skill-name>/
        ├── SKILL.md           # 必需：frontmatter 与指令
        ├── scripts/           # 可选：可执行代码
        ├── references/        # 可选：按需加载的文档
        └── assets/            # 可选：模板、图片等资源
```

## 来源与署名

skill 按来源分为三类：

- 自主编写：针对个人工作流编写和维护。
- 开源收录：来自其他开发者或项目，按上游许可证使用。
- 二次修改：基于上游版本调整，保留来源信息并注明改动范围。

第三方 skill 的上游仓库、作者、许可证、收录版本和本地改动统一记录在 [`SOURCES.md`](SOURCES.md)。`SKILL.md` 只保留 skill 内容。

## 添加 skill

自主编写时，先创建目录：

```sh
mkdir -p skills/my-skill
```

`SKILL.md` 采用以下最小结构，并填写实际的 `description` 和正文：

```markdown
---
name: my-skill
description: What this skill does and when to use it. Include the keywords and phrases that should trigger it.
---

# My Skill

## When to use

Describe the task this skill handles and the inputs it expects.
```

对于第三方 skill，将完整目录复制到 `skills/<skill-name>/`，包括 `SKILL.md`、脚本和参考资料，并在 [`SOURCES.md`](SOURCES.md) 中登记作者、上游地址、路径、许可证、收录版本和本地改动。

目录名与 `name` 必须一致，只能包含小写字母、数字和单个连字符，长度 1–64。`description` 说明 skill 的用途和适用场景，最多 1024 个字符。

## 校验

新增或修改 skill 后运行：

```sh
python3 skills/skill-check/scripts/validate.py skills/my-skill
```

校验器接受单个 skill 目录、`SKILL.md` 文件，或包含多个 skill 的父目录（例如 `skills/`）。`--strict` 将警告视为失败，`--json` 输出 JSON 结果。运行环境为 Python 3.9+，无第三方依赖。

输出使用 `ERROR`、`WARN` 和 `NOTE` 三种级别：`ERROR` 必须修复，`WARN` 指出可移植性或质量问题，`NOTE` 是改进建议。校验规则和修复方法见 [`skills/skill-check/SKILL.md`](skills/skill-check/SKILL.md)。仓库内的 agent 按 [`AGENTS.md`](AGENTS.md) 的约定执行校验。

## Frontmatter 字段

```yaml
---
name: my-skill
description: What this skill does and when to use it. Include the keywords and phrases that should trigger it.
license: MIT                    # 可选
compatibility: Requires python3 # 可选，最多 500 字符
allowed-tools: Read Grep        # 可选，实验性字段
---
```

| 字段 | 必需 | 说明 |
| --- | --- | --- |
| `name` | 是 | 1–64 字符，小写字母、数字和单个连字符；必须与目录名一致 |
| `description` | 是 | 1–1024 字符；说明用途和适用场景 |
| `license` | 否 | 许可证名称或许可证文件路径 |
| `compatibility` | 否 | 环境要求，最多 500 字符 |
| `metadata` | 否 | 规范允许的字符串键值对；来源信息记录在 [`SOURCES.md`](SOURCES.md) |
| `allowed-tools` | 否 | 以空格分隔的预授权工具列表，支持情况因 agent 而异 |

不同 agent 可能额外支持专属字段，例如 `disable-model-invocation`；跨 agent 使用时，以上表字段为准。

## 在不同 agent 中使用

skill 的存放位置与发现方式由各 agent 决定。常见方式是将单个 skill 软链接到对应 agent 的技能目录，或在 agent 配置中指向本仓库的 `skills/`。

Claude Code：

```sh
ln -s /Volumes/Work/ToolSpace/skillbox/skills/my-skill ~/.claude/skills/my-skill
```

OpenCode 通过配置加载整个 `skills/` 目录。在 `~/.config/opencode/opencode.json` 的 `skills` 数组中添加：

```json
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["/Volumes/Work/ToolSpace/skillbox/skills"]
}
```

其他兼容 agent 各有发现目录或配置项，按对应文档接入。新增 skill 后通常会自动加载；未生效时，重启会话或执行对应 agent 的 reload 命令。

## 写法约定

- skill 目录内不嵌套其他 skill。
- 按渐进式披露组织内容：`description` 用于发现，`SKILL.md` 正文在激活时加载；长内容放到 `references/`，按需读取，保持 `SKILL.md` 简洁。
- 脚本、参考资料和资源文件放在 skill 目录下的 `scripts/`、`references/`、`assets/` 中，正文使用相对路径引用。
- 第三方来源信息记录在 [`SOURCES.md`](SOURCES.md)；未修改的 skill 与上游文件保持一致。
- 避免与本机已有的 skill 重名；不同 agent 对重名的处理方式不同。

## 共享 AGENTS.md 开头

[`examples/shared-agents/`](examples/shared-agents/README.md) 提供可复制到其他仓库的 `AGENTS.md` 开头和多 agent 接入说明，文件名为 `AGENTS.example.md`。

将该文件的内容放到目标仓库 `AGENTS.md` 的开头，再补充项目专属内容。不同 agent 的原生文件名不同，优先通过配置或导入指向 `AGENTS.md`，正文只维护一份。

## 参考

- [Agent Skills 规范](https://agentskills.io/specification)
- [Agent Skills 介绍](https://agentskills.io/what-are-skills)
- [支持 Agent Skills 的客户端](https://agentskills.io/clients)
- [skills-ref 校验工具](https://github.com/agentskills/agentskills/tree/main/skills-ref)
- [AGENTS.md 开放格式](https://agents.md/)

## License

本仓库采用 [MIT License](LICENSE)。

第三方 skill 保留其上游许可证，具体信息见 [`SOURCES.md`](SOURCES.md)。
