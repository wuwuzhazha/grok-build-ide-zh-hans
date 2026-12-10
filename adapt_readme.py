note="""## Fork 说明 — Grok Build IDE 中文（简体）适配版

本仓库 fork 自 `microsoft/vscode-loc`（MIT License），在上游官方简体中文语言包基础上做了面向 **Grok Build IDE（Cursor 内核）** 的适配：

### 改动内容
- 术语统一：`agent=智能体`、`chat=对话`、`repository=仓库`、`badge=徽章`（替换微软原译“锁屏提醒”）、`tab=标签页`、`workspace=工作区`、`worker=工作进程`、`credits=额度`
- Cursor 专名保留英文（Cursor / Cursor Automation / Cursor Tab 等不再误译为“光标”）；仅编辑器光标译“光标”
- 修正机翻低级错译：`客服人员`→`智能体`、`水合`→`填充`、`药丸`→`胶囊`、`工作人员`→`工作进程` 等
- 合并 Grok Build 3.33.x 专有 UI 词条（在 `install` 流程中通过脚本合并，保证与安装版本对齐）

### 使用方式
方式一（推荐）：从 Open VSX 安装扩展 `wuwuzhazha.vscode-language-pack-zh-hans`（用于核心界面语言包），再配合 `grok-build-ide-zh-toolkit` 仓库的一键脚本完成 IDE 特有文案与设置页汉化。

方式二（本仓库手动）：克隆本仓库，参考 `tools/` 下脚本。

> 注意：`main.i18n.json` 上游部分遵循 MIT License，Copyright (c) Microsoft Corporation。本 fork 的适配改动以相同 MIT License 发布。

上游原文见 `i18n/vscode-language-pack-zh-hans/README.md`。

---
"""
root=open("README.md",encoding="utf-8").read()
open("README.md","w",encoding="utf-8").write(note+root)
print("README updated")
