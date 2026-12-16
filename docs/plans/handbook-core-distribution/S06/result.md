# S06 存量项目升级与回退

## 交付

[多工具验收](../../../../tests/test_source_acceptance.py)复用[旧版本基线](../../../../tests/upgrade_baseline.py)与[项目样本](../../../../tests/runtime/upgrade_case.py)。样本由 `vcli-0.7.0` 和 `v0.9.0` 建立。旧版与候选 Skill 分别安装在两个独立的用户目录，切换时不保留另一版的文件。

1. 先升级 Skill，再升级 CLI。依次回退 Skill 和 CLI。
2. 先升级 CLI，再升级 Skill。依次回退 CLI 和 Skill。

8 步均通过。每步都对照目录、正文、重复引用、短名歧义、装配预览、登记校验和在途任务。旧项目文件逐项保持一致。随后用新 CLI 完成 T01，仅变更在途 Plan 的 `plan.json`。旧 CLI 可读到 `done`。

## 自验

Windows、Python 3.13.4。使用 `.tmp/venv-313/Scripts/python.exe`。

| 检查 | 结果 |
| --- | --- |
| `python tasks.py check` 与源码定向测试 | 源码、协议与 mypy 通过。3 项业务测试、2 项回执测试通过。 |
| 主仓 `python tasks.py build` | sdist 含 172 个文件，两种 wheel 各含 163 个文件。源码与三份归档均有 66 个核心资产逐字节匹配 `f9d5f65570ea`。55 个 core ID 不变。 |
| `python tasks.py verify-package` | 隔离安装、入口与 pwsh 检查、9 项业务验收通过。197 次候选 CLI 调用来自隔离的 `bin/`。原文来自安装包的 `site-packages`，进程退出后参考资料及隐藏模板可读。无 Skill、仅项目安装与已有全局安装均通过。 |

Windows 拒绝写入系统临时目录。本次在 `.tmp/s06-final/` 使用当前工作区的独立源码副本，外部工作目录位于并列的 `.tmp/s06-final-temp/`。已复核三份发行文件和验收入口与主仓一致。运行时搜索路径不含两处源码。验收回执位于 `.tmp/s06-verified/package-check.json` 和 `.tmp/s06-verified/business.json`。本机未运行 Linux 验收。

从仓库根复用本次隔离副本时，在独立 PowerShell 进程运行以下命令。Git 变量仅用于从现有对象库导出旧版本。

```powershell
$env:TEMP = (Resolve-Path '.tmp/s06-final-temp').Path
$env:TMP = $env:TEMP
$env:TMPDIR = $env:TEMP
$env:GIT_DIR = git rev-parse --absolute-git-dir
$env:GIT_WORK_TREE = (Resolve-Path '.tmp/s06-final').Path
.tmp/venv-313/Scripts/python.exe .tmp/s06-final/tasks.py verify-package --output ../s06-recheck
```

## 发布与回退

先发布带 core 的 CLI，再发布保留兼容材料的 Skill。回退到旧 CLI 时应保留或恢复全局 Skill 及其附件，详见[存量项目升级与回退](../../../getting-started.md#存量项目升级与回退)。本次未改版本号或线上发布。
