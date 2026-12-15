# 第三方 Skill 来源

本文件统一记录 `skills/` 中来自外部项目的 skill，包括上游地址、许可证和本地改动。来源信息集中在此处，`SKILL.md` 只保留规范内容；未修改的 skill 与上游原样一致，便于批量检查更新和对比差异。

自主编写的 skill 不在此登记。

## 清单

| Skill | 作者 | 上游仓库 | 上游路径 | 许可证 | 收录版本 | 本地改动 |
| --- | --- | --- | --- | --- | --- | --- |
| [`find-docs`](skills/find-docs/SKILL.md) | Upstash | [upstash/context7](https://github.com/upstash/context7) | [`skills/find-docs`](https://github.com/upstash/context7/tree/master/skills/find-docs) | [MIT](https://github.com/upstash/context7/blob/master/LICENSE) | [`9ff8295`](https://github.com/upstash/context7/commit/9ff8295b8bb4a2be626396ad502943d98c291dad)（2026-12-15） | 无，与上游一致 |
| [`academic-figure`](skills/academic-figure/SKILL.md) | Yuan1z0825 | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | [`skills/nature-figure`](https://github.com/Yuan1z0825/nature-skills/tree/main/skills/nature-figure) | [Apache-2.0](https://github.com/Yuan1z0825/nature-skills/blob/main/LICENSE) | [`0f3ef4c`](https://github.com/Yuan1z0825/nature-skills/commit/0f3ef4c81e813a12114347567689365f09b8bd7a)（2026-12-15，上游 HEAD） | 大量修改：更名，后端限定为 Python，重组路由、QA 和参考文档，调整测试与评估；所需 shared 参考已内置；删除与 SKILL.md 重复的中英文 README |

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
