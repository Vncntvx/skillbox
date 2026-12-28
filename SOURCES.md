# 第三方 Skill 来源

本文件统一记录 `skills/` 中来自外部项目的 skill，包括上游地址、许可证和本地改动。来源信息集中在此处，`SKILL.md` 只保留规范内容；未修改的 skill 与上游原样一致，便于批量检查更新和对比差异。

自主编写的 skill 不在此登记。

## 清单

| Skill | 作者 | 上游仓库 | 上游路径 | 许可证 | 收录版本 | 本地改动 |
| --- | --- | --- | --- | --- | --- | --- |
| [`find-docs`](skills/find-docs/SKILL.md) | Upstash | [upstash/context7](https://github.com/upstash/context7) | [`skills/find-docs`](https://github.com/upstash/context7/tree/master/skills/find-docs) | [MIT](https://github.com/upstash/context7/blob/master/LICENSE) | [`9ff8295`](https://github.com/upstash/context7/commit/9ff8295b8bb4a2be626396ad502943d98c291dad)（2026-12-15） | 先用 `command -v ctx7` 探测，全局存在时调用 `ctx7`，否则回退到 `npx --yes ctx7@latest`；查询时不自动执行 `npm install -g ctx7@latest`，全局安装仅作为手动的一次性设置 |
| [`academic-figure`](skills/academic-figure/SKILL.md) | Yuan1z0825 | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | [`skills/nature-figure`](https://github.com/Yuan1z0825/nature-skills/tree/main/skills/nature-figure) | [Apache-2.0](https://github.com/Yuan1z0825/nature-skills/blob/main/LICENSE) | [`0f3ef4c`](https://github.com/Yuan1z0825/nature-skills/commit/0f3ef4c81e813a12114347567689365f09b8bd7a)（2026-12-15，上游 HEAD） | 大量修改：更名，后端限定为 Python，重组路由、QA 和参考文档，调整测试与评估；所需 shared 参考已内置；删除与 SKILL.md 重复的中英文 README |
| [`grilling`](skills/grilling/SKILL.md) | Matt Pocock | [mattpocock/skills](https://github.com/mattpocock/skills) | [`skills/productivity/grilling`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling)、[`skills/productivity/grill-me`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me)、[`skills/engineering/grill-with-docs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs)、[`skills/engineering/domain-modeling`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) | [MIT](https://github.com/mattpocock/skills/blob/main/LICENSE) | 本地库快照（2026-12-15；上游 1.2.x，未跟进 1.3.0 的 `CONTEXT.md` → `GLOSSARY.md` 更名） | 合并四个上游 skill：`grill-me` 与 `grill-with-docs` 收为同一 skill 的普通模式和 docs 模式；`domain-modeling` 全文移入 `references/domain-modeling.md`，术语表与 ADR 格式一并迁入；设为仅用户显式触发，使用 `disable-model-invocation: true` 和 `agents/openai.yaml` 的 `allow_implicit_invocation: false`；补充「回答 yes 即接受推荐答案」的提问要求，并让事实检索兼容无子 agent 的环境 |
| [`humanizer`](skills/humanizer/SKILL.md) | Siqi Chen (blader) | [blader/humanizer](https://github.com/blader/humanizer) | [`skills/humanizer`](https://github.com/blader/humanizer/tree/main/skills/humanizer) | [MIT](https://github.com/blader/humanizer/blob/main/LICENSE) | [`a7d8ee0`](https://github.com/blader/humanizer/commit/a7d8ee075f06e624024beac0d4485b179a5e16ab)（2026-12-15，上游 HEAD，v5.0.0） | 将 A–F 六组共 26 条模式拆到 `references/patterns.md`，`SKILL.md` 保留阅读、保护、改写和返回流程并新增模式索引；正文措辞未改，仅将两处指向「下文」的表述改为指向模式目录 |
| [`python-tooling`](skills/python-tooling/SKILL.md) | Astral | [astral-sh/agent-plugins](https://github.com/astral-sh/agent-plugins) | [`plugins/astral/skills/uv`](https://github.com/astral-sh/agent-plugins/tree/5909ea5a409ca1c5cd089c5129fcd0c3467cf67f/plugins/astral/skills/uv)、[`plugins/astral/skills/ruff`](https://github.com/astral-sh/agent-plugins/tree/5909ea5a409ca1c5cd089c5129fcd0c3467cf67f/plugins/astral/skills/ruff)、[`plugins/astral/skills/ty`](https://github.com/astral-sh/agent-plugins/tree/5909ea5a409ca1c5cd089c5129fcd0c3467cf67f/plugins/astral/skills/ty) | [MIT](skills/python-tooling/LICENSE)（上游也提供 Apache-2.0） | [`5909ea5`](https://github.com/astral-sh/agent-plugins/commit/5909ea5a409ca1c5cd089c5129fcd0c3467cf67f)（2026-12-03） | 合并三个技能，按用户任务和项目配置分流。各工具的命令、配置与迁移指南移入同名参考文件，更新调用示例并保留一份上游许可证。 |

二次修改的 skill 需在「本地改动」列注明改动范围；没有改动的 skill 应保持与上游文件一致。

`academic-figure` 的 `references/shared/` 存放原仓库 `nature-shared` 中该 skill 引用的文档；集成时已同步调整路径。

## 检查更新

1. 从清单中取出上游仓库，查询最新提交：

   ```sh
   git ls-remote https://github.com/<owner>/<repo> HEAD
   ```

2. 用「上游路径」和该提交对比本地文件：

   ```sh
   curl -fsSL https://raw.githubusercontent.com/<owner>/<repo>/<ref>/<upstream-path>/SKILL.md | diff -u - skills/<skill-name>/SKILL.md
   ```

   例如：

   ```sh
   curl -fsSL https://raw.githubusercontent.com/upstash/context7/9ff8295b8bb4a2be626396ad502943d98c291dad/skills/find-docs/SKILL.md | diff -u - skills/find-docs/SKILL.md
   ```

3. 有更新时先查看上游差异，再将改动合入本地，并更新「收录版本」和「本地改动」两列。

多文件 skill 需要对比整个上游目录，而不是只对比 `SKILL.md`。

## 新增第三方 skill

1. 将完整目录复制到 `skills/<skill-name>/`，保留上游的 `SKILL.md`、脚本和参考资料。
2. 在「清单」中增加一行，填写作者、上游仓库、路径、许可证、收录版本和本地改动。
3. 运行 `python3 skills/skill-check/scripts/validate.py skills/<skill-name>`。
