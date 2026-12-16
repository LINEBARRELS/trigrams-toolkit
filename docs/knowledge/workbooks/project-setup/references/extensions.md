# 扩展管理

根据用户要求安装、同步或移除指定扩展。先读已有 `.agents/harness.json`，确认宿主和已启用扩展。首次接入可与扩展合并装配，只补齐目标扩展实际依赖的资料和配置。

## 确定来源和目标集合

- Vercel skills 管理项目 Skill 及 `skills-lock.json`。Codex 和 Pi 从 `.agents/skills/` 读取，Claude Code 从 `.claude/skills/` 读取。按宿主路径直接查阅 `extension-setup-<extension>/SKILL.md`，核对同名来源是否一致。
- `harness-install` 的 `extensions` 是最终保留的完整集合。省略沿用当前选择，`[]` 停用全部扩展。开发调试或原来源缺失时，可用 `packages` 指定来源根的绝对路径。
- `handbook` 和 `project-state` 读取项目快照 `.agents/extensions/<extension>/`。更新上游 Skill 后，显式同步才会更新快照。

## 安装与同步

1. 安装官方扩展时，在项目根运行 `npx skills add LINEBARRELS/trigrams-toolkit/extensions/<extension>/skills --skill '*'`。Claude Code 附加 `-a claude-code`。第三方扩展使用对应来源。同步已有扩展时，先核对项目 Skill 是否已更新到目标版本。
2. 将新增项并入已有扩展集合。仅同步时沿用现有集合。按[装配预览与应用](core-config.md#装配预览与应用)核对并写入快照及扩展声明的受管文件。
3. 按扩展接入说明的前三节核对资源与依赖，随实际产出建立专属目录，合并相关文档。涉及 `AGENTS.md` 时按[项目文档与目录](project-docs.md)更新导航和「项目术语」中的查阅位置。仅在用户要求[存量迁移与归档](migration.md)时读取第 4 节。

## 移除

先查阅该扩展接入说明第 3 节的清理项。从完整集合中去掉目标扩展，按[装配预览与应用](core-config.md#装配预览与应用)卸载受管快照和安装声明。

清理仅属已停用扩展的导航和术语引用，保留「项目术语」章节、项目自有定义、文稿、Plan 和本地修改。若用户同时要求卸载项目 Skill，通过 Vercel skills 单独处理。核对剩余扩展与预期一致。
